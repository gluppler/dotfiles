from __future__ import annotations

import contextlib
import io
import json
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import coord
import review_gate as gate
import scratch


def iso(at: datetime) -> str:
    return at.isoformat().replace("+00:00", "Z")


class ReviewGateTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.repo = self.root / "repo"
        git = ["git", "-C", str(self.repo), "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid"]
        subprocess.run(["git", "init", "-q", "-b", "main", str(self.repo)], check=True)
        subprocess.run([*git, "commit", "-q", "--allow-empty", "-m", "base"], check=True)
        self.merged = subprocess.run([*git, "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
        subprocess.run([*git, "checkout", "-q", "-b", "side"], check=True)
        subprocess.run([*git, "commit", "-q", "--allow-empty", "-m", "side"], check=True)
        self.side = subprocess.run([*git, "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
        self.state_dir = self.root / "state"
        seed = self.root / "seed.json"
        seed.write_text(json.dumps({"version": 1, "routes": [
            {"peer": "Claude", "harness": "claude code", "availability": "available"},
            {"peer": "Codex", "harness": "current codex session", "availability": "available"},
            {"peer": "Gemini", "harness": "antigravity cli", "availability": "quota_exhausted"},
        ]}))
        self.state_dir.mkdir()
        coord.init_state(self.state_dir, seed)
        now = datetime.now(timezone.utc)
        for route in ("claude:claude-code", "codex:current-codex-session"):
            coord.record_observation(self.state_dir, route, "5h", 80.0, iso(now), iso(now + timedelta(minutes=30)), "fixture")

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def task(self, task_id: str, owner: str, sha: str | None, **extra: object) -> None:
        with coord._state_lock(self.state_dir):
            state = coord._load_state(self.state_dir)
            state["tasks"][task_id] = {"task_id": task_id, "owner": owner, "status": "checkpointed",
                                       "candidate_sha": sha, "review_approved_sha": None, **extra}
            coord._save_state(self.state_dir, state)

    def owed(self, claimer: str) -> list[str]:
        return [row["task"] for row in gate.blocking(self.state_dir, claimer, self.repo)]

    def test_only_other_peers_unreviewed_candidates_outside_main_are_owed(self) -> None:
        self.task("codex-open", "Codex", self.side)
        self.task("claude-own", "Claude", self.side)
        self.task("codex-approved", "Codex", self.side, review_approved_sha=self.side)
        self.task("codex-integrated", "Codex", self.side, status="integrated")
        self.task("codex-in-main", "Codex", self.merged)
        self.task("codex-no-candidate", "Codex", None)
        self.task("codex-blocked", "Codex", self.side, review_verdict="blocked", reviewed_sha=self.side)
        self.task("codex-blocked-older", "Codex", self.side, review_verdict="blocked", reviewed_sha=self.merged)
        self.assertEqual(self.owed("Claude"), ["codex-blocked-older", "codex-open"])
        self.assertEqual(self.owed("claude "), ["codex-blocked-older", "codex-open"])
        self.assertEqual(self.owed("Codex"), ["claude-own"])

    def test_a_peer_that_cannot_review_is_not_held_back(self) -> None:
        self.task("codex-open", "Codex", self.side)
        self.assertEqual(self.owed("Gemini"), [])
        self.assertEqual(self.owed("Nobody"), [])

    def test_only_the_owner_withdraws_and_a_new_candidate_is_owed_again(self) -> None:
        self.task("codex-open", "Codex", self.side)
        with self.assertRaises(RuntimeError):
            gate.withdraw(self.state_dir, "codex-open", "Claude", "stale")
        with self.assertRaises(ValueError):
            gate.withdraw(self.state_dir, "codex-open", "Codex", "  ")
        gate.withdraw(self.state_dir, "codex-open", "codex", "superseded by a newer candidate")
        self.assertEqual(self.owed("Claude"), [])
        with coord._state_lock(self.state_dir):
            state = coord._load_state(self.state_dir)
            state["tasks"]["codex-open"]["candidate_sha"] = "f" * 40
            coord._save_state(self.state_dir, state)
        self.assertEqual(self.owed("Claude"), ["codex-open"])

    def test_a_blocked_review_hands_back_only_the_sha_it_reviewed(self) -> None:
        self.task("codex-open", "Codex", self.side)
        coord.record_review(self.state_dir, "codex-open", self.side, "Claude", "blocked")
        self.assertEqual(self.owed("Claude"), [])
        self.task("codex-open", "Codex", "e" * 40, review_verdict="blocked", reviewed_sha=self.side)
        self.assertEqual(self.owed("Claude"), ["codex-open"])

    def test_claim_task_refuses_and_names_what_waits(self) -> None:
        self.task("codex-open", "Codex", self.side)
        args = ["--state-dir", str(self.state_dir), "claim-task", "--task", "new", "--owner", "Claude",
                "--spec-sha256", "s", "--baseline", self.merged, "--description", "d"]
        stderr = io.StringIO()
        with mock.patch.object(scratch, "leftovers", return_value=[]), \
                mock.patch.object(gate.blocking, "__defaults__", (self.repo,)), contextlib.redirect_stderr(stderr):
            self.assertEqual(coord.main(args), 2)
        self.assertIn(f"codex-open by Codex at {self.side}", stderr.getvalue())
        self.assertIn("Decision 0026", stderr.getvalue())
        with coord._state_lock(self.state_dir):
            self.assertNotIn("new", coord._load_state(self.state_dir)["tasks"])
        gate.withdraw(self.state_dir, "codex-open", "Codex", "superseded")
        with mock.patch.object(scratch, "leftovers", return_value=[]), \
                mock.patch.object(gate.blocking, "__defaults__", (self.repo,)), contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(coord.main(args), 0)


if __name__ == "__main__":
    unittest.main()
