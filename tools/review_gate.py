from __future__ import annotations

import re
import subprocess
from pathlib import Path
from typing import Any

import coord

REPO = Path(__file__).resolve().parents[1]


def _same(a: Any, b: Any) -> bool:
    return str(a or "").strip().casefold() == str(b or "").strip().casefold()


def _in_main(sha: str, repo: Path) -> bool:
    if not re.fullmatch(r"[0-9a-f]{40}", sha):
        return False
    try:
        done = subprocess.run(["git", "-C", str(repo), "cherry", "main", sha], capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.SubprocessError):
        return False
    return done.returncode == 0 and all(line.startswith("-") for line in done.stdout.splitlines())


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


def eligible(state_dir: Path, state: dict[str, Any], claimer: str) -> bool:
    routes = [rid for rid, route in state["routes"].items() if _same(route.get("peer"), claimer)]
    return any(coord.evaluate_route(state_dir, rid, "review").get("allowed") for rid in routes)


def queue(state_dir: Path, claimer: str, repo: Path = REPO) -> list[dict[str, str]]:
    with coord._state_lock(state_dir):
        state = coord._load_state(state_dir)
    return waiting(state, claimer, repo)


def blocking(state_dir: Path, claimer: str, repo: Path = REPO) -> list[dict[str, str]]:
    with coord._state_lock(state_dir):
        state = coord._load_state(state_dir)
    if not any(_same(route.get("peer"), claimer) for route in state["routes"].values()):
        raise LookupError(f"{claimer!r} names no agent with a route; claim under the agent's own name (Decision 0026)")
    if not eligible(state_dir, state, claimer):
        return []
    return waiting(state, claimer, repo)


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


def refusal(rows: list[dict[str, str]], claimer: str) -> str:
    lines = [f"waiting for review: {r['task']} by {r['owner']} at {r['candidate']}" for r in rows]
    lines.append(
        f"refused: {claimer} is eligible to review and {len(rows)} candidate(s) of other peers wait. Review them with"
        " record-review, or their owners withdraw stale ones with withdraw-candidate (Decision 0026)"
    )
    return "\n".join(lines)
