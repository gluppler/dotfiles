from __future__ import annotations

import hashlib
import os
import re
import subprocess
import tempfile
from pathlib import Path
from typing import Any

if __package__:
    from . import coord
else:
    import coord

REPO = Path(__file__).resolve().parents[1]


def _same(a: Any, b: Any) -> bool:
    return str(a or "").strip().casefold() == str(b or "").strip().casefold()


def _in_main(sha: str, repo: Path) -> bool:
    if not re.fullmatch(r"[0-9a-f]{40}", sha):
        return False
    def git(*args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, timeout=30)

    try:
        done = git("cherry", "main", sha)
        if done.returncode == 0 and all(line.startswith("-") for line in done.stdout.splitlines()):
            return True
        objects = git("rev-parse", "--path-format=absolute", "--git-path", "objects")
        if objects.returncode:
            return False
        with tempfile.TemporaryDirectory(prefix="review-gate-objects-") as scratch:
            store = objects.stdout.strip().replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")
            inherited = os.environ.get("GIT_ALTERNATE_OBJECT_DIRECTORIES")
            alternates = os.pathsep.join([f'"{store}"', *([inherited] if inherited else [])])
            env = {**os.environ, "GIT_OBJECT_DIRECTORY": scratch, "GIT_ALTERNATE_OBJECT_DIRECTORIES": alternates}
            merged = subprocess.run(["git", "-C", str(repo), "merge-tree", "--write-tree", "main", sha],
                                    capture_output=True, text=True, timeout=30, env=env)
        tree = git("rev-parse", "main^{tree}")
    except (OSError, subprocess.SubprocessError):
        return False
    return merged.returncode == 0 == tree.returncode and merged.stdout.split("\n", 1)[0] == tree.stdout.strip()


def _git(repo: Path, *args: str, stdin: str | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(["git", "-C", str(repo), *args], input=stdin, capture_output=True, text=True, timeout=30)


def change_id(sha: Any, repo: Path) -> str | None:
    if not isinstance(sha, str) or not re.fullmatch(r"[0-9a-f]{40}", sha):
        return None
    try:
        parents = _git(repo, "rev-list", "--parents", "-n", "1", sha)
        stat = _git(repo, "diff", "--numstat", "--no-renames", f"{sha}^", sha)
        if parents.returncode or len(parents.stdout.split()) != 2 or stat.returncode or not stat.stdout.strip():
            return None
        if any(line.startswith("-\t-\t") for line in stat.stdout.splitlines()):
            return None
        tree = _git(repo, "diff-tree", "-r", "--no-renames", "--no-abbrev", f"{sha}^", sha)
    except (OSError, subprocess.SubprocessError):
        return None
    if tree.returncode or not tree.stdout.strip():
        return None
    return hashlib.sha256(tree.stdout.encode("utf-8")).hexdigest()


def carried(approved: Any, candidate: str, repo: Path) -> str | None:
    if approved == candidate:
        return None
    found = change_id(approved, repo)
    return found if found and found == change_id(candidate, repo) else None


def require_stack(tasks: dict[str, Any], task_id: str, candidate: str, ancestors: set[str], repo: Path) -> None:
    registered: dict[str, set[str]] = {}
    for key, task in tasks.items():
        for field in ("candidate_sha", "reviewed_sha", "unreported_block_sha", "review_approved_sha"):
            sha = task.get(field)
            if not isinstance(sha, str):
                continue
            if key != task_id and sha in ancestors:
                raise RuntimeError(f"Integrate task {key} first ({sha})")
            registered.setdefault(sha, set()).add(key)

    tips = {candidate, tasks[task_id]["review_approved_sha"]}
    pending = list(tips)
    checked: set[str] = set()
    while pending:
        tip = pending.pop()
        for key in registered.get(tip, ()):
            if key in checked:
                continue
            checked.add(key)
            task = tasks[key]
            approved = task.get("review_approved_sha")
            for sha in (task.get("candidate_sha"), approved):
                if isinstance(sha, str) and sha not in tips and carried(sha, candidate, repo):
                    tips.add(sha)
                    pending.append(sha)
            if key == task_id:
                continue
            if (task.get("review_verdict") != "approved" or not isinstance(approved, str)
                    or approved not in tips or (approved != candidate and ancestors)):
                raise RuntimeError(f"Review task {key} before integrating the shared candidate")
            coord._require_review_report(task, approved)


def _report_names(path: Any, sha: str) -> bool:
    try:
        return bool(path) and sha.encode("ascii") in Path(path).read_bytes()
    except (OSError, UnicodeError):
        return False


def owed(task: dict[str, Any]) -> bool:
    sha = task.get("candidate_sha")
    if not sha or task.get("status") == "integrated":
        return False
    if sha in {task.get("review_approved_sha"), task.get("withdrawn_sha")}:
        return False
    if task.get("review_verdict") != "blocked":
        return True
    if "reviewed_sha" in task:
        return task["reviewed_sha"] != sha
    return not _report_names(task.get("review_report_path"), sha)


def waiting(state: dict[str, Any], claimer: str, repo: Path = REPO) -> list[dict[str, str]]:
    rows = []
    for task_id, task in sorted(state["tasks"].items()):
        if _same(task.get("owner"), claimer) or not owed(task) or _in_main(task["candidate_sha"], repo):
            continue
        rows.append({"task": task_id, "owner": str(task.get("owner")), "candidate": task["candidate_sha"]})
    return rows


def queue(state_dir: Path, claimer: str, repo: Path = REPO) -> list[dict[str, str]]:
    with coord._state_lock(state_dir):
        state = coord._load_state(state_dir)
    return waiting(state, claimer, repo)


def require_known_peer(state_dir: Path, owner: str) -> None:
    with coord._state_lock(state_dir):
        routes = coord._load_state(state_dir)["routes"]
    if not any(_same(route.get("peer"), owner) for route in routes.values()):
        raise LookupError(f"{owner!r} names no agent with a route")


def withdraw(state_dir: Path, task_id: str, owner: str, reason: str) -> dict[str, Any]:
    if not reason.strip():
        raise ValueError("A reason is required to withdraw a candidate")
    with coord._state_lock(state_dir):
        state = coord._load_state(state_dir)
        task = state["tasks"].get(task_id)
        if task is None:
            raise KeyError(f"Unknown task: {task_id}")
        if not _same(task.get("owner"), owner):
            raise RuntimeError(f"Only the owner {task.get('owner')} can withdraw the candidate of {task_id}")
        if not task.get("candidate_sha"):
            raise ValueError(f"Task {task_id} has no candidate to withdraw")
        task["withdrawn_sha"] = task["candidate_sha"]
        task["withdraw_reason"] = reason.strip()
        task["updated_at"] = coord._now_iso()
        coord._save_state(state_dir, state)
        return task
