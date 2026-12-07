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
LEASE = ".dotfiles-scratch.json"
GRACE_MIN = 30
DEPTH = 5
NEVER = ("/tmp/dotfiles-nixos-vm", "/private/tmp/dotfiles-nixos-vm")


def roots() -> list[Path]:
    env = os.environ.get("DOTFILES_SCRATCH_ROOTS")
    names = env.split(os.pathsep) if env is not None else ["/tmp", "/private/tmp", tempfile.gettempdir()]
    if env is None:
        try:
            names.append(subprocess.run(["getconf", "DARWIN_USER_TEMP_DIR"], capture_output=True, text=True).stdout.strip())
        except OSError:
            pass
    found: list[Path] = []
    for name in names:
        if name and Path(name).is_dir():
            real = Path(name).resolve()
            if real not in found:
                found.append(real)
    return found


def identity(repo: Path) -> str:
    out = subprocess.run(["git", "-C", str(repo), "rev-list", "--max-parents=0", "HEAD"], capture_output=True, text=True)
    return out.stdout.split()[0] if out.returncode == 0 and out.stdout.split() else ""


def looks_like_clone(path: Path) -> bool:
    return (path / ".git").exists() and (path / "tools" / "coord.py").is_file() and (path / "library").is_dir()


def candidates(base: Path, depth: int = DEPTH, prefixes: tuple[str, ...] = ()) -> list[Path]:
    found, stack = [], [(base, 0)]
    while stack:
        here, level = stack.pop()
        if str(here) in NEVER or str(here).startswith(NEVER):
            continue
        if (here / LEASE).is_file() or (here != base and looks_like_clone(here)):
            found.append(here)
            continue
        if level >= depth:
            continue
        try:
            entries = list(os.scandir(here))
        except OSError:
            continue
        for entry in entries:
            if level == 0 and prefixes and not entry.name.startswith(prefixes):
                continue
            if entry.is_dir(follow_symlinks=False) and entry.name not in (".git", "node_modules"):
                stack.append((Path(entry.path), level + 1))
    return found


def users() -> list[str]:
    out = subprocess.run(["lsof", "-a", "-d", "cwd", "-Fn"], capture_output=True, text=True).stdout
    paths = [line[1:] for line in out.splitlines() if line.startswith("n")]
    commands = subprocess.run(["ps", "-axo", "command"], capture_output=True, text=True).stdout.splitlines()
    return paths + commands


def lease(path: Path) -> dict[str, Any]:
    try:
        data = json.loads((path / LEASE).read_text())
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def alive(pid: Any) -> bool:
    if not isinstance(pid, int) or pid <= 0:
        return False
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


def touched(path: Path) -> float:
    newest = path.stat().st_mtime
    for name in (LEASE, ".git/index", ".git/HEAD", ".git/logs/HEAD"):
        try:
            newest = max(newest, (path / name).stat().st_mtime)
        except OSError:
            pass
    return newest


def size(path: Path) -> int:
    total = 0
    for top, dirs, files in os.walk(path):
        for name in files:
            try:
                total += os.lstat(os.path.join(top, name)).st_size
            except OSError:
                pass
    return total


def survey(grace_min: float = GRACE_MIN, owner: str | None = None) -> list[dict[str, Any]]:
    mine = identity(ROOT)
    seen = users()
    now = time.time()
    rows = []
    for base in roots():
        shared = "DOTFILES_SCRATCH_ROOTS" in os.environ or str(base) in ("/tmp", "/private/tmp")
        for path in candidates(base, DEPTH if shared else 3, () if shared else ("dotfiles", "tmp")):
            info = lease(path)
            if not info and mine and identity(path) not in ("", mine):
                continue
            text = str(path)
            busy = alive(info.get("pid")) or any(s == text or s.startswith(text + "/") or text in s for s in seen)
            idle = (now - touched(path)) / 60
            rows.append({"path": text, "owner": info.get("owner", "unleased"), "purpose": info.get("purpose", ""),
                         "busy": busy, "idle_min": round(idle, 1),
                         "leftover": not busy and idle >= grace_min and (owner is None or info.get("owner", owner) == owner)})
    return sorted(rows, key=lambda r: r["path"])


def leftovers(grace_min: float = GRACE_MIN) -> list[dict[str, Any]]:
    return [r for r in survey(grace_min) if r["leftover"]]


def clone(owner: str, purpose: str, rev: str | None) -> Path:
    base = Path(tempfile.gettempdir()) / "dotfiles-scratch"
    base.mkdir(parents=True, exist_ok=True)
    target = Path(tempfile.mkdtemp(prefix=f"{owner}-{purpose}-", dir=base)) / "repo"
    subprocess.run(["git", "clone", "-q", "--shared", str(ROOT), str(target)], check=True)
    if rev:
        subprocess.run(["git", "-C", str(target), "checkout", "-q", rev], check=True)
    (target / LEASE).write_text(json.dumps({"owner": owner, "purpose": purpose, "created": time.time(), "pid": os.getppid()}))
    with open(target / ".git" / "info" / "exclude", "a") as handle:
        handle.write(f"\n{LEASE}\n")
    return target


def remove(path: Path) -> None:
    text = str(path.resolve())
    if not any(text.startswith(str(r) + "/") for r in roots()) or text.startswith(NEVER):
        raise SystemExit(f"scratch: refusing to remove {text}: not inside a scratch root")
    target = path.parent if path.name == "repo" and path.parent.parent.name == "dotfiles-scratch" else path
    shutil.rmtree(target, ignore_errors=True)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Create, find and remove agent scratch clones (Decision 0025).")
    sub = parser.add_subparsers(dest="cmd", required=True)
    p_clone = sub.add_parser("clone")
    p_clone.add_argument("--owner", required=True)
    p_clone.add_argument("--purpose", required=True)
    p_clone.add_argument("--rev")
    p_release = sub.add_parser("release")
    p_release.add_argument("path", type=Path)
    for name in ("scan", "check", "clean"):
        p = sub.add_parser(name)
        p.add_argument("--grace", type=float, default=GRACE_MIN)
        p.add_argument("--owner")
        p.add_argument("--quiet", action="store_true")
    args = parser.parse_args(argv)
    if args.cmd == "clone":
        print(clone(args.owner, args.purpose, args.rev))
        return 0
    if args.cmd == "release":
        remove(args.path)
        return 0
    rows = survey(args.grace, args.owner)
    if args.cmd == "scan":
        for r in rows:
            print(f"{'LEFTOVER' if r['leftover'] else 'busy' if r['busy'] else 'recent'}\t{r['idle_min']}m\t{r['owner']}\t{r['path']}")
        return 0
    stale = [r for r in rows if r["leftover"]]
    if args.cmd == "clean":
        for r in stale:
            freed = size(Path(r["path"]))
            remove(Path(r["path"]))
            if not args.quiet:
                print(f"scratch: removed {r['path']} ({freed >> 20} MiB)")
        return 0
    for r in stale:
        print(f"scratch: leftover {r['path']} (owner {r['owner']}, idle {r['idle_min']} min)", file=sys.stderr)
    print(f"scratch: ok={not stale} leftovers={len(stale)} (Decision 0025)")
    return 1 if stale else 0


if __name__ == "__main__":
    sys.exit(main())
