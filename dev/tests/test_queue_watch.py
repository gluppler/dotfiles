from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))

import coord
import queue_watch

QUEUE = "# Progress\n\n### Queued Work\n\n| Priority | Task ID | Scope | State |\n| --- | --- | --- | --- |\n"


class QueueWatchTests(unittest.TestCase):
    def setUp(self) -> None:
        fixture = tempfile.TemporaryDirectory()
        self.addCleanup(fixture.cleanup)
        self.repo = Path(fixture.name)
        self.git("init", "-q", "--initial-branch=main")
        (self.repo / "docs").mkdir()
        (self.repo / "docs/CONSTITUTION.md").write_text("spec")
        self.state_dir = coord.default_state_dir(self.repo)
        self.state = {"version": 1, "tasks": {}, "spec_sha256": sha256(b"spec").hexdigest()}
        self.land_ledger("")

    def git(self, *args: str) -> str:
        return subprocess.check_output(["git", "-C", str(self.repo), *args], text=True).strip()

    def land_ledger(self, rows: str) -> None:
        (self.repo / "docs/PROGRESS.md").write_text(QUEUE + rows)
        self.git("add", "docs")
        self.git("-c", "user.name=Watcher Test", "-c", "user.email=watcher@example.invalid", "commit", "-qm", "Queue")
        self.head = self.git("rev-parse", "main")

    def observe(self) -> dict:
        coord._save_state(self.state_dir, self.state)
        return queue_watch.observe(self.repo, self.state_dir)

    def test_review_approval_keeps_the_queue_open(self) -> None:
        candidate = "a" * 40
        self.state["tasks"]["inbox"] = {"status": "checkpointed", "candidate_sha": candidate,
                                       "review_verdict": "approved", "review_approved_sha": candidate,
                                       "review_report_sha256": "b" * 64}
        report = self.observe()
        self.assertEqual(report["pending"]["inbox"]["stage"], "approved_awaiting_integration")
        self.assertIsNone(report["last_drained"])
        self.state["tasks"]["inbox"].update(status="integrated", integration_commit=self.head)
        self.assertEqual(self.observe()["pending"]["inbox"]["stage"], "unverified_integration")

    def test_unclaimed_and_partially_integrated_ledger_rows_keep_the_queue_open(self) -> None:
        self.land_ledger(f"| `P0` | `new-task` | scope | Unclaimed |\n"
                         f"| `P0` | `complete-task` | scope | Integrated (`{self.head[:9]}`) |\n"
                         f"| `P0` | `partial` | scope | Foundation integrated at `{self.head[:9]}`. |\n")
        self.assertEqual(set(self.observe()["pending"]), {"new-task", "partial"})

    def test_drain_requires_main_validation_and_records_one_transition(self) -> None:
        self.assertEqual(self.observe()["queue"], "waiting_for_main_validation")
        closed = {"status": "integrated", "candidate_sha": self.head,
                  "integration_commit": self.head, "integration_checks": [["check_policy.py"]]}
        self.state["tasks"]["closed"] = closed
        coord._save_state(self.state_dir, self.state)
        with ThreadPoolExecutor(max_workers=2) as pool:
            observations = list(pool.map(lambda _: queue_watch.observe(self.repo, self.state_dir), range(2)))
        self.assertEqual(observations[0]["queue"], "clear")
        first_drain = observations[0]["last_drained"]
        self.assertEqual(observations[1]["last_drained"], first_drain)
        self.state["tasks"]["refill"] = {"status": "claimed"}
        self.assertEqual(self.observe()["queue"], "work_remaining")
        self.state["tasks"]["refill"] = closed
        self.assertNotEqual(self.observe()["last_drained"], first_drain)

    def test_stale_specification_cannot_publish_a_drain(self) -> None:
        self.state["spec_sha256"] = "old"
        with self.assertRaisesRegex(ValueError, "stale constitution"):
            self.observe()
        self.assertFalse((self.state_dir / "queue-watch.json").exists())


if __name__ == "__main__":
    unittest.main()
