#!/usr/bin/env python3
from __future__ import annotations

import argparse
import contextlib
import json
import math
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path
from typing import Any, Callable, Iterator, TypeVar

ROOT = Path(__file__).resolve().parents[1]
LEASE = "lease.json"
HOURS = 2.0
MAX_HOURS = 24.0
IDLE_MIN = 30
NEVER = ("/tmp/dotfiles-nixos-vm", "/private/tmp/dotfiles-nixos-vm")
NAME = re.compile(r"[A-Za-z0-9_-]{1,40}")
Result = TypeVar("Result")


def temp_home() -> Path:
    path = Path(tempfile.gettempdir()).resolve()
    home = Path.home().resolve()
    if path == home or path in home.parents or home in path.parents:
        return Path("/tmp").resolve()
    return path


def inside_temp(name: str) -> Path | None:
    if not name:
        return None
    path = Path(name).resolve()
    home = temp_home()
    if path == home or home not in path.parents:
        raise SystemExit(f"scratch: {name} is not inside the temporary folder {home}; refusing")
    return path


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
    for name, depth in (("/private/tmp", 7), ("/tmp", 7), (str(temp_home()), 4)):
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


def users() -> tuple[list[str], bool]:
    seen: list[str] = []
    complete = True
    try:
        out = subprocess.run(["lsof", "-a", "-d", "cwd", "-Fn"], capture_output=True, text=True).stdout
        cwds = [line[1:] for line in out.splitlines() if line.startswith("n")]
        complete = bool(cwds)
        seen += cwds
    except OSError:
        complete = False
    try:
        out = subprocess.run(["ps", "-axo", "command"], capture_output=True, text=True)
        seen += out.stdout.splitlines()
        complete = complete and out.returncode == 0
    except OSError:
        complete = False
    return seen, complete


def busy(path: Path, seen: list[str]) -> bool:
    pattern = re.compile("|".join(re.escape(form) + r"(?![A-Za-z0-9._-])" for form in sorted(aliases(str(path)))))
    return any(pattern.search(line) for line in seen)


def lease_of(folder: Path) -> dict[str, Any]:
    try:
        data = json.loads((folder / LEASE).read_text())
    except (OSError, ValueError):
        return {}
    if not isinstance(data, dict) or isinstance(data.get("expires"), bool):
        return {}
    expires = data.get("expires")
    try:
        ok = isinstance(expires, (int, float)) and math.isfinite(float(expires))
    except OverflowError:
        ok = False
    return data if ok else {}


def touched(path: Path) -> float:
    newest = path.lstat().st_mtime
    for name in (".git/index", ".git/HEAD", ".git/logs/HEAD", ".git/FETCH_HEAD", ".git/packed-refs", ".git/refs/heads"):
        try:
            newest = max(newest, (path / name).lstat().st_mtime)
        except OSError:
            pass
    return newest


def newest_change(folder: Path) -> float:
    newest = touched(folder / "repo") if (folder / "repo").is_dir() else folder.lstat().st_mtime
    stack = [folder, folder / "repo" / ".git" / "refs"]
    while stack:
        try:
            entries = list(os.scandir(stack.pop()))
        except OSError:
            continue
        for entry in entries:
            try:
                newest = max(newest, entry.stat(follow_symlinks=False).st_mtime)
            except OSError:
                continue
            if entry.is_dir(follow_symlinks=False) and entry.name != ".git":
                stack.append(Path(entry.path))
    return newest


def judge(folder: Path, seen: list[str], complete: bool, now: float) -> dict[str, Any] | None:
    try:
        return assess(folder, seen, complete, now)
    except FileNotFoundError:
        return None


def assess(folder: Path, seen: list[str], complete: bool, now: float) -> dict[str, Any]:
    info = lease_of(folder)
    row = {"path": str(folder / "repo"), "folder": str(folder), "owner": info.get("owner", "damaged lease"),
           "valid": bool(info), "busy": busy(folder, seen), "deletable": False, "expires": info.get("expires")}
    if not info:
        row["leftover"] = (now - folder.lstat().st_mtime) / 60 >= IDLE_MIN
        return row
    expired = now > info["expires"] or info["expires"] > now + MAX_HOURS * 3600
    row["leftover"] = expired and not row["busy"]
    if row["leftover"] and complete:
        row["deletable"] = (now - newest_change(folder)) / 60 >= IDLE_MIN
    return row


def leased(seen: list[str] | None = None, complete: bool = True) -> list[dict[str, Any]]:
    home, rows, now = base(), [], time.time()
    if not home.is_dir():
        return rows
    if seen is None:
        seen, complete = users()
    try:
        entries = list(os.scandir(home))
    except FileNotFoundError:
        return rows
    for entry in entries:
        if entry.is_dir(follow_symlinks=False):
            row = judge(Path(entry.path), seen, complete, now)
            if row:
                rows.append(row)
    return rows


def is_clone(entries: list[os.DirEntry[str]]) -> bool:
    names = {e.name for e in entries}
    if "library" in names and ".git" in names:
        return True
    return {"HEAD", "objects", "refs", "config"} <= names and "library" not in names


def unleased(idle_min: float = IDLE_MIN, seen: list[str] | None = None) -> list[dict[str, Any]]:
    mine, home, rows, now = identity(ROOT), base(), [], time.time()
    seen = users()[0] if seen is None else seen
    visited: set[Path] = set()
    for start, depth in roots():
        stack = [(start, 0)]
        while stack:
            here, level = stack.pop()
            if here == home or str(here) in NEVER or here in visited:
                continue
            visited.add(here)
            try:
                entries = list(os.scandir(here))
            except OSError:
                continue
            if is_clone(entries):
                info = lease_of(here.parent) if here.name == "repo" and here.parent.parent.name == "dotfiles-scratch" else {}
                if info and (here.parent.parent == home.resolve() or info["expires"] > now):
                    continue
                if mine and identity(here) == mine:
                    try:
                        idle = (now - touched(here)) / 60
                    except FileNotFoundError:
                        continue
                    rows.append({"path": str(here), "owner": "unleased", "idle_min": round(idle, 1),
                                 "busy": busy(here, seen), "leftover": idle >= idle_min and not busy(here, seen)})
                continue
            if level < depth:
                stack += [(Path(e.path), level + 1) for e in entries
                          if e.is_dir(follow_symlinks=False) and e.name not in (".git", "node_modules")]
    return sorted(rows, key=lambda r: r["path"])


def leftovers(idle_min: float = IDLE_MIN) -> list[dict[str, Any]]:
    seen, complete = users()
    return [r for r in leased(seen, complete) + unleased(idle_min, seen) if r["leftover"]]


def hours_ok(hours: float) -> float:
    if not (math.isfinite(hours) and 0 < hours <= MAX_HOURS):
        raise SystemExit(f"scratch: --hours must be more than 0 and at most {MAX_HOURS:g}")
    return hours


@contextlib.contextmanager
def validation_runner() -> Iterator[Callable[..., subprocess.CompletedProcess[str]]]:
    env = {**os.environ, "PYTHONWARNINGS": "error::DeprecationWarning", "NODE_OPTIONS": "--throw-deprecation"}
    cancelled: int | None = None
    process: subprocess.Popen[str] | None = None

    def stop() -> None:
        if process is not None and process.returncode is None:
            with contextlib.suppress(ProcessLookupError):
                os.killpg(process.pid, signal.SIGKILL)

    def cancel(signum: int, _frame: Any) -> None:
        nonlocal cancelled
        if cancelled is None:
            cancelled = signum
            stop()

    def check_cancellation() -> None:
        if cancelled is not None:
            raise SystemExit(128 + cancelled)

    def run(
        args: list[str], *, cwd: Path | None = None, capture: bool = False,
    ) -> subprocess.CompletedProcess[str]:
        nonlocal process
        check_cancellation()
        output = subprocess.PIPE if capture else None
        with subprocess.Popen(args, cwd=cwd, env=env, stdout=output, stderr=output,
                              text=True, start_new_session=True) as child:
            process = child
            try:
                if cancelled is not None:
                    stop()
                stdout, stderr = child.communicate()
            except BaseException:
                stop()
                child.wait()
                raise
            finally:
                process = None
        check_cancellation()
        return subprocess.CompletedProcess(args, child.returncode, stdout, stderr)

    previous = {}
    if threading.current_thread() is threading.main_thread():
        previous = {signum: signal.signal(signum, cancel) for signum in (signal.SIGINT, signal.SIGTERM)}
    try:
        yield run
    finally:
        for signum, handler in previous.items():
            signal.signal(signum, handler)
        check_cancellation()


def clone(
    owner: str, purpose: str, hours: float, rev: str | None, *, repo: Path = ROOT,
    run_git: Callable[[list[str]], subprocess.CompletedProcess] = subprocess.run,
    use: Callable[[Path], Result] | None = None,
) -> Path | Result:
    if not (NAME.fullmatch(owner) and NAME.fullmatch(purpose)):
        raise SystemExit("scratch: --owner and --purpose may use only letters, digits, '-' and '_'")
    hours = hours_ok(hours)
    home = base()
    home.mkdir(parents=True, exist_ok=True)
    git = ["git", "-c", "core.hooksPath=/dev/null"]
    command = [*git, "clone", "-q", "--shared", "--branch", "main"]
    if rev:
        command.append("--no-checkout")
    folder = None
    keep = False
    try:
        previous_mask = signal.pthread_sigmask(signal.SIG_BLOCK, {signal.SIGINT, signal.SIGTERM})
        try:
            folder = Path(tempfile.mkdtemp(prefix=f"{owner}-{purpose}-", dir=home))
            now = time.time()
            (folder / LEASE).write_text(json.dumps({"owner": owner, "purpose": purpose, "created": now,
                                                    "expires": now + hours * 3600}))
        finally:
            signal.pthread_sigmask(signal.SIG_SETMASK, previous_mask)
        checkout = folder / "repo"
        run_git([*command, str(repo), str(checkout)]).check_returncode()
        if rev:
            run_git([*git, "-C", str(checkout), "checkout", "-q", rev]).check_returncode()
        for name in ("AGENTS.md", "CLAUDE.md", "GEMINI.md"):
            entry = checkout / name
            template = Path("dev/agents") / name
            if (checkout / template).is_file() and not entry.exists() and not entry.is_symlink():
                entry.symlink_to(template)
        if use is not None:
            return use(checkout)
        keep = True
        return checkout
    finally:
        if folder is not None and not keep:
            shutil.rmtree(folder)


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


def claim(folder: Path) -> Path | None:
    held = folder / f".{LEASE}.claim.{os.getpid()}"
    try:
        os.rename(folder / LEASE, held)
    except FileNotFoundError:
        return None
    return held


def delete(folder: Path, expires: float | None = None) -> str | None:
    if folder.is_symlink():
        return f"{folder} is a symbolic link; refusing"
    held = claim(folder)
    if held is None:
        return None
    if expires is not None:
        try:
            current = json.loads(held.read_text()).get("expires")
        except (OSError, ValueError, AttributeError):
            current = None
        if current != expires:
            os.rename(held, folder / LEASE)
            return None
    errors: list[str] = []

    def note(func: Any, name: str, exc: Any) -> None:
        exc = exc[1] if isinstance(exc, tuple) else exc
        if not isinstance(exc, FileNotFoundError):
            errors.append(f"{name}: {exc}")

    if sys.version_info >= (3, 12):
        shutil.rmtree(folder, onexc=note)
    else:
        shutil.rmtree(folder, onerror=note)
    if errors or folder.exists():
        return f"could not fully remove {folder}: {'; '.join(errors[:3]) or 'it still exists'}"
    return ""


def release(path: str, owner: str) -> None:
    problem = delete(owned_folder(path, owner))
    if problem:
        raise SystemExit(f"scratch: {problem}")


def clean(quiet: bool) -> int:
    seen, complete = users()
    if not complete:
        print("scratch: cannot tell which clones are in use (lsof or ps unavailable); deleting nothing", file=sys.stderr)
        return 1
    failures = 0
    for row in leased(seen, complete):
        if not row["deletable"]:
            continue
        again = judge(Path(row["folder"]), *users(), time.time())
        if not again or not again["deletable"]:
            continue
        problem = delete(Path(row["folder"]), again["expires"])
        if problem:
            failures += 1
            print(f"scratch: {problem}", file=sys.stderr)
        elif problem == "" and not quiet:
            print(f"scratch: removed expired clone {row['path']} (owner {row['owner']})")
    return 1 if failures else 0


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
        release(args.path, args.owner)
        return 0
    if args.cmd == "renew":
        hours = hours_ok(args.hours)
        folder = owned_folder(args.path, args.owner)
        held = claim(folder)
        if held is None:
            raise SystemExit(f"scratch: {args.path} is being removed or renewed by another process")
        try:
            info = json.loads(held.read_text())
            info["expires"] = max(info["expires"], time.time() + hours * 3600)
            held.write_text(json.dumps(info))
        finally:
            os.rename(held, folder / LEASE)
        if not (folder / "repo").is_dir():
            raise SystemExit(f"scratch: {args.path} has no repo folder")
        return 0
    if args.cmd == "clean":
        return clean(args.quiet)
    seen, complete = users()
    rows = leased(seen, complete) + unleased(IDLE_MIN, seen)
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
