from __future__ import annotations

import argparse
import json
import re
import subprocess
from hashlib import sha256
from pathlib import Path

import coord

TASK_ID = re.compile(r"`([a-z0-9][a-z0-9.-]*)`")
INTEGRATION = re.compile(r"^(?:\*\*)?(?:Claude Code\. )?integrated\s+(?:(?:into\s+`main`\s+)?at\s+)?\(?`([0-9a-f]{7,40})`", re.I)


def _git(repo: Path, *args: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(repo), *args], timeout=10)


def _ledger(text: str) -> dict[str, str]:
    _, heading, rest = text.partition("\n### Queued Work")
    if not heading:
        raise ValueError("Queued Work is missing from main:docs/PROGRESS.md")
    rows = rest.split("\n##", 1)[0].splitlines()
    if not any(row.startswith("| Priority | Task ID |") for row in rows):
        raise ValueError("The canonical queue table is missing")
    ledger = {}
    for row in rows:
        if not row.startswith("| `P"):
            continue
        _, task, columns = row[1:].removesuffix("|").split("|", 2)
        task_id = TASK_ID.fullmatch(task.strip())
        _, sep, status = columns.rpartition("|")
        if not sep or not task_id or task_id[1] in ledger:
            raise ValueError("Invalid or duplicate task in the canonical queue")
        ledger[task_id[1]] = status.strip()
    return ledger


def _pending(tasks: dict, ledger: dict[str, str], main_history: set[str]) -> dict:
    pending = {}
    for task_id, status in ledger.items():
        landing = INTEGRATION.search(status)
        if not landing or sum(sha.startswith(landing[1]) for sha in main_history) != 1:
            pending[task_id] = {"stage": "queued"}
    for task_id, task in tasks.items():
        candidate = task.get("candidate_sha")
        if (task.get("status") == "integrated" and candidate in main_history
                and task.get("integration_commit") in main_history):
            pending.pop(task_id, None)
            continue
        stage = task.get("status", "queued")
        if stage == "integrated":
            stage = "unverified_integration"
        elif candidate and (task.get("review_verdict") == "approved"
                            and task.get("review_approved_sha") == candidate and task.get("review_report_sha256")):
            stage = "approved_awaiting_integration"
        elif candidate and task.get("review_verdict") == "blocked":
            stage = "review_blocked"
        elif candidate:
            stage = "awaiting_review"
        pending[task_id] = {"stage": stage, "candidate": candidate}
    return pending


def observe(repo: Path, state_dir: Path) -> dict:
    report_path = state_dir / "queue-watch.json"
    with coord._state_lock(state_dir):
        state = coord._load_state(state_dir)
        main = _git(repo, "rev-parse", "--verify", "refs/heads/main").decode().strip()
        fingerprint = sha256(_git(repo, "show", f"{main}:docs/CONSTITUTION.md")).hexdigest()
        if state.get("spec_sha256") != fingerprint:
            raise ValueError("Shared task registry has a stale constitution fingerprint")
        history = set(_git(repo, "rev-list", main).decode().splitlines())
        ledger = _ledger(_git(repo, "show", f"{main}:docs/PROGRESS.md").decode())
        tasks = state["tasks"]
        pending = _pending(tasks, ledger, history)
        checks = any(task.get("integration_commit") == main and task.get("integration_checks")
                     for task in tasks.values() if task.get("status") == "integrated")
        queue = "work_remaining"
        if not pending:
            queue = "clear" if checks and not state.get("integration_lock") else "waiting_for_main_validation"
        previous = json.loads(report_path.read_text(encoding="utf-8")) if report_path.exists() else {}
        now = coord._now_iso()
        drained = previous.get("last_drained")
        if queue == "clear" and previous.get("queue") != "clear":
            drained = {"main": main, "observed_at": now}
        report = {"main": main, "observed_at": now, "queue": queue, "pending": pending, "last_drained": drained}
        if _git(repo, "rev-parse", "--verify", "refs/heads/main").decode().strip() != main:
            raise RuntimeError("Main changed during queue observation")
        coord._atomic_write_json(report_path, report)
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description="Record local queue and main integration progress")
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    args = parser.parse_args()
    observe(args.repo, coord.default_state_dir(args.repo))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
