#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
LEASE = "lease.json"
HOURS = 2.0
IDLE_MIN = 30
NEVER = ("/tmp/dotfiles-nixos-vm", "/private/tmp/dotfiles-nixos-vm")


def temp_home() -> Path:
    return Path(tempfile.gettempdir()).resolve()


def inside_temp(name: str) -> Path | None:
    if not name:
        return None
    path = Path(name).resolve()
    home = temp_home()
    return path if path != home and home in path.parents else None


def base() -> Path:
    override = inside_temp(os.environ.get("DOTFILES_SCRATCH_BASE", ""))
    path = override or temp_home() / "dotfiles-scratch"
    if path.is_symlink():
        raise SystemExit(f"scratch: {path} is a symbolic link; refusing")
    return path


def roots() -> list[tuple[Path, int]]:
    override = [inside_temp(n) for n in os.environ.get("DOTFILES_SCRATCH_ROOTS", "").split(os.pathsep)]
    if any(override):
        return [(p, 7) for p in override if p]
    found: list[tuple[Path, int]] = []
    for name, depth in (("/private/tmp", 7), (str(temp_home()), 4)):
        path = Path(name).resolve()
        if path.is_dir() and path not in [p for p, _ in found]:
            found.append((path, depth))
    return found


def identity(repo: Path) -> str:
    out = subprocess.run(["git", "-C", str(repo), "rev-list", "--max-parents=0", "HEAD"], capture_output=True, text=True)
    return out.stdout.split()[0] if out.returncode == 0 and out.stdout.split() else ""


def aliases(text: str) -> set[str]:
    forms = {text}
    for long, short in (("/private/tmp/", "/tmp/"), ("/private/var/", "/var/")):
        forms |= {f.replace(long, short, 1) for f in forms} | {f.replace(short, long, 1) for f in forms if f.startswith(short)}
    return forms


def users() -> list[str]:
    seen: list[str] = []
    try:
        out = subprocess.run(["lsof", "-a", "-d", "cwd", "-Fn"], capture_output=True, text=True).stdout
        seen += [line[1:] for line in out.splitlines() if line.startswith("n")]
    except OSError:
        pass
    try:
        seen += subprocess.run(["ps", "-axo", "command"], capture_output=True, text=True).stdout.splitlines()
    except OSError:
        pass
    return seen


def busy(path: Path, seen: list[str]) -> bool:
    return any(form in line for form in aliases(str(path)) for line in seen)


def lease_of(folder: Path) -> dict[str, Any]:
    try:
        data = json.loads((folder / LEASE).read_text())
    except (OSError, ValueError):
        return {}
    return data if isinstance(data, dict) and isinstance(data.get("expires"), (int, float)) else {}


def touched(path: Path) -> float:
    newest = path.stat().st_mtime
    for name in (".git/index", ".git/HEAD", ".git/logs/HEAD", ".git/FETCH_HEAD"):
        try:
            newest = max(newest, (path / name).stat().st_mtime)
        except OSError:
            pass
    return newest


def leased(seen: list[str] | None = None) -> list[dict[str, Any]]:
    home, rows, now = base(), [], time.time()
    if not home.is_dir():
        return rows
    seen = users() if seen is None else seen
    for entry in os.scandir(home):
        if not entry.is_dir(follow_symlinks=False):
            continue
        folder = Path(entry.path)
        info = lease_of(folder)
        if not info:
            continue
        expired = now > info["expires"]
        rows.append({"path": str(folder / "repo"), "folder": str(folder), "owner": info.get("owner", "?"),
                     "purpose": info.get("purpose", ""), "expired": expired, "busy": busy(folder, seen),
                     "leftover": expired and not busy(folder, seen)})
    return rows


def unleased(idle_min: float = IDLE_MIN, seen: list[str] | None = None) -> list[dict[str, Any]]:
    mine, home, rows, now = identity(ROOT), base(), [], time.time()
    seen = users() if seen is None else seen
    for start, depth in roots():
        stack = [(start, 0)]
        while stack:
            here, level = stack.pop()
            if here == home or str(here) in NEVER:
                continue
            try:
                entries = list(os.scandir(here))
            except OSError:
                continue
            names = {e.name for e in entries}
            if "library" in names and any(e.name == ".git" and e.is_dir(follow_symlinks=False) for e in entries):
                if mine and identity(here) == mine:
                    idle = (now - touched(here)) / 60
                    rows.append({"path": str(here), "owner": "unleased", "idle_min": round(idle, 1),
                                 "busy": busy(here, seen), "leftover": idle >= idle_min and not busy(here, seen)})
                continue
            if level < depth:
                stack += [(Path(e.path), level + 1) for e in entries
                          if e.is_dir(follow_symlinks=False) and e.name not in (".git", "node_modules")]
    return sorted(rows, key=lambda r: r["path"])


def leftovers(idle_min: float = IDLE_MIN) -> list[dict[str, Any]]:
    seen = users()
    return [r for r in leased(seen) + unleased(idle_min, seen) if r["leftover"]]


def clone(owner: str, purpose: str, hours: float, rev: str | None) -> Path:
    home = base()
    home.mkdir(parents=True, exist_ok=True)
    folder = Path(tempfile.mkdtemp(prefix=f"{owner}-{purpose}-", dir=home))
    now = time.time()
    (folder / LEASE).write_text(json.dumps({"owner": owner, "purpose": purpose, "created": now,
                                            "expires": now + hours * 3600}))
    subprocess.run(["git", "clone", "-q", "--shared", str(ROOT), str(folder / "repo")], check=True)
    if rev:
        subprocess.run(["git", "-C", str(folder / "repo"), "checkout", "-q", rev], check=True)
    return folder / "repo"


def owned_folder(path: str, owner: str) -> Path:
    if not path:
        raise SystemExit("scratch: an empty path is not a scratch clone")
    real = Path(path).resolve()
    folder = real.parent if real.name == "repo" else real
    if folder.parent != base().resolve() or Path(path).absolute().parent.is_symlink():
        raise SystemExit(f"scratch: {path} is not a clone made by tools/scratch.py clone")
    info = lease_of(folder)
    if not info:
        raise SystemExit(f"scratch: {path} has no lease")
    if info.get("owner") != owner:
        raise SystemExit(f"scratch: {path} belongs to {info.get('owner')}, not {owner}")
    return folder


def delete(folder: Path) -> None:
    errors: list[str] = []
    if folder.is_symlink():
        raise SystemExit(f"scratch: {folder} is a symbolic link; refusing")
    shutil.rmtree(folder, onexc=lambda func, name, exc: errors.append(f"{name}: {exc}"))
    if errors or folder.exists():
        raise SystemExit(f"scratch: could not fully remove {folder}: {'; '.join(errors[:3])}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Leased scratch clones for agents (Decision 0025).")
    sub = parser.add_subparsers(dest="cmd", required=True)
    p_clone = sub.add_parser("clone")
    p_clone.add_argument("--owner", required=True)
    p_clone.add_argument("--purpose", required=True)
    p_clone.add_argument("--hours", type=float, default=HOURS)
    p_clone.add_argument("--rev")
    for name in ("release", "renew"):
        p = sub.add_parser(name)
        p.add_argument("path")
        p.add_argument("--owner", required=True)
        p.add_argument("--hours", type=float, default=HOURS)
    for name in ("scan", "check", "clean"):
        p = sub.add_parser(name)
        p.add_argument("--quiet", action="store_true")
    args = parser.parse_args(argv)
    if args.cmd == "clone":
        print(clone(args.owner, args.purpose, args.hours, args.rev))
        return 0
    if args.cmd == "release":
        delete(owned_folder(args.path, args.owner))
        return 0
    if args.cmd == "renew":
        folder = owned_folder(args.path, args.owner)
        info = lease_of(folder)
        info["expires"] = time.time() + args.hours * 3600
        (folder / LEASE).write_text(json.dumps(info))
        return 0
    if args.cmd == "clean":
        for row in leased():
            if row["leftover"]:
                delete(Path(row["folder"]))
                if not args.quiet:
                    print(f"scratch: removed expired clone {row['path']} (owner {row['owner']})")
        return 0
    seen = users()
    rows = leased(seen) + unleased(IDLE_MIN, seen)
    if args.cmd == "scan":
        for r in rows:
            state = "LEFTOVER" if r["leftover"] else "busy" if r["busy"] else "active"
            print(f"{state}\t{r['owner']}\t{r['path']}")
        return 0
    stale = [r for r in rows if r["leftover"]]
    for r in stale:
        print(f"scratch: leftover {r['path']} (owner {r['owner']})", file=sys.stderr)
    if not args.quiet:
        print(f"scratch: ok={not stale} leftovers={len(stale)} (Decision 0025)")
    return 1 if stale else 0


if __name__ == "__main__":
    sys.exit(main())
