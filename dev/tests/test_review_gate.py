from __future__ import annotations

import contextlib
import hashlib
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
import coord
import review_gate as gate
import scratch


def iso(at: datetime) -> str:
    return at.isoformat().replace("+00:00", "Z")


class ReviewGateTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.repo = self.root / 'a "quoted": repo'
        self.repo.parent.mkdir(parents=True, exist_ok=True)
        git = ["git", "-C", str(self.repo), "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid"]
        subprocess.run(["git", "init", "-q", "-b", "main", str(self.repo)], check=True)
        self.policy = self.repo / "docs/CONSTITUTION.md"
        self.policy.parent.mkdir()
        self.policy.write_bytes(b"Policy\n")
        self.digest = hashlib.sha256(self.policy.read_bytes()).hexdigest()
        subprocess.run([*git, "add", "docs/CONSTITUTION.md"], check=True)
        subprocess.run([*git, "commit", "-q", "-m", "base"], check=True)
        self.merged = subprocess.run([*git, "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
        subprocess.run([*git, "checkout", "-q", "-b", "side"], check=True)
        (self.repo / "side.txt").write_text("side\n")
        subprocess.run([*git, "add", "side.txt"], check=True)
        subprocess.run([*git, "commit", "-q", "-m", "side"], check=True)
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
        return [row["task"] for row in gate.queue(self.state_dir, claimer, self.repo)]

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

    def test_review_queue_is_readable_without_review_eligibility(self) -> None:
        self.task("codex-open", "Codex", self.side)
        self.assertEqual(self.owed("Gemini"), ["codex-open"])
        self.assertFalse(coord.evaluate_route(self.state_dir, "gemini:antigravity-cli", "review")["allowed"])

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

    def test_a_blocked_review_hands_back_only_the_sha_its_report_names(self) -> None:
        self.task("codex-open", "Codex", self.side)
        with self.assertRaisesRegex(ValueError, "40-char"):
            coord.record_review(self.state_dir, "codex-open", self.side[:9], "Claude", "blocked")
        coord.record_review(self.state_dir, "codex-open", self.side, "Claude", "blocked")
        self.assertEqual(self.owed("Claude"), ["codex-open"])
        report = self.root / "review.md"
        report.write_text(f"Blocked {self.side}\n")
        reviewed = coord.record_review(self.state_dir, "codex-open", self.side, "Claude", "blocked", str(report))
        self.assertIsNone(reviewed.get("unreported_block_sha"))
        self.assertEqual(self.owed("Claude"), [])
        self.task("codex-open", "Codex", "e" * 40, review_verdict="blocked", reviewed_sha=self.side)
        self.assertEqual(self.owed("Claude"), ["codex-open"])

    def test_a_blocked_review_recorded_before_the_gate_counts_when_its_report_names_the_sha(self) -> None:
        named, other = self.root / "named.md", self.root / "other.md"
        named.write_text(f"Blocked {self.side}\n")
        other.write_text(f"Blocked {self.merged}\n")
        self.task("legacy-named", "Codex", self.side, review_verdict="blocked", review_report_path=str(named))
        self.task("legacy-other", "Codex", self.side, review_verdict="blocked", review_report_path=str(other))
        self.task("legacy-missing", "Codex", self.side, review_verdict="blocked", review_report_path=str(self.root / "gone.md"))
        self.assertEqual(self.owed("Claude"), ["legacy-missing", "legacy-other"])

    def test_a_candidate_whose_patch_is_already_in_main_is_not_owed(self) -> None:
        git = ["git", "-C", str(self.repo), "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid"]
        subprocess.run([*git, "checkout", "-q", "-b", "copy", self.merged], check=True)
        (self.repo / "a.txt").write_text("a\n")
        subprocess.run([*git, "add", "a.txt"], check=True)
        subprocess.run([*git, "commit", "-q", "-m", "a"], check=True)
        copy = subprocess.run([*git, "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
        subprocess.run([*git, "checkout", "-q", "main"], check=True)
        subprocess.run([*git, "cherry-pick", copy], check=True, capture_output=True)
        self.task("codex-copied", "Codex", copy)
        self.task("codex-short", "Codex", copy[:9])
        self.assertEqual(self.owed("Claude"), ["codex-short"])

    def test_a_candidate_squashed_into_main_is_not_owed(self) -> None:
        git = ["git", "-C", str(self.repo), "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid"]

        def commit_on(branch: str, files: dict[str, str]) -> str:
            subprocess.run([*git, "checkout", "-q", "-B", branch, self.merged], check=True)
            for name, text in files.items():
                (self.repo / name).write_text(text)
                subprocess.run([*git, "add", name], check=True)
                subprocess.run([*git, "commit", "-q", "-m", name], check=True)
            return subprocess.run([*git, "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()

        squashed = commit_on("squashed", {"a.txt": "a\n", "b.txt": "b\n"})
        pending = commit_on("pending", {"c.txt": "c\n"})
        clashing = commit_on("clashing", {"a.txt": "other\n"})
        subprocess.run([*git, "checkout", "-q", "main"], check=True)
        for name, text in {"a.txt": "a\n", "b.txt": "b\n", "z.txt": "z\n"}.items():
            (self.repo / name).write_text(text)
        subprocess.run([*git, "add", "a.txt", "b.txt", "z.txt"], check=True)
        subprocess.run([*git, "commit", "-q", "-m", "integrate squashed with other work"], check=True)
        cherry = subprocess.run([*git, "cherry", "main", squashed], capture_output=True, text=True, check=True).stdout
        self.assertIn("+", cherry)
        self.task("codex-squashed", "Codex", squashed)
        self.task("codex-pending", "Codex", pending)
        self.task("codex-clashing", "Codex", clashing)
        store = self.repo / ".git" / "objects"
        before = sorted(p.relative_to(store) for p in store.rglob("*") if p.is_file())
        self.assertEqual(self.owed("Claude"), ["codex-clashing", "codex-pending"])
        self.assertEqual(sorted(p.relative_to(store) for p in store.rglob("*") if p.is_file()), before)

    def test_queue_merge_checks_keep_inherited_alternates(self) -> None:
        seen = []
        real = subprocess.run

        def spy(cmd, *args, **kwargs):
            if "merge-tree" in cmd:
                seen.append(kwargs["env"]["GIT_ALTERNATE_OBJECT_DIRECTORIES"])
            return real(cmd, *args, **kwargs)

        with mock.patch.dict(os.environ, {"GIT_ALTERNATE_OBJECT_DIRECTORIES": "/inherited/objects"}), \
                mock.patch.object(gate.subprocess, "run", side_effect=spy):
            gate._in_main(self.side, self.repo)
        store = str(self.repo / ".git" / "objects")
        self.assertEqual(len(seen), 1)
        self.assertTrue(seen[0].endswith(":/inherited/objects"))
        self.assertIn(store.replace('"', '\\"'), seen[0])

    def claim(self, baseline: str, digest: str) -> dict:
        args = ["--state-dir", str(self.state_dir), "claim-task", "--task", "new", "--owner", "Claude",
                "--spec-sha256", digest, "--baseline", baseline, "--description", "Independent work"]
        out = io.StringIO()
        previous = Path.cwd()
        os.chdir(self.repo)
        try:
            with mock.patch.object(scratch, "leftovers", return_value=[]), contextlib.redirect_stdout(out):
                self.assertEqual(coord.main(args), 0)
        finally:
            os.chdir(previous)
        return json.loads(out.getvalue())

    def test_claim_requires_committed_main_and_its_constitution(self) -> None:
        self.policy.write_text("Uncommitted\n")
        dirty = hashlib.sha256(self.policy.read_bytes()).hexdigest()
        with self.assertRaisesRegex(RuntimeError, "Canonical main"):
            self.claim(self.side, self.digest)
        with self.assertRaisesRegex(RuntimeError, "constitution"):
            self.claim(self.merged, dirty)
        self.assertEqual(coord._load_state(self.state_dir)["tasks"], {})
        self.assertEqual(self.claim(self.merged, self.digest)["baseline_sha"], self.merged)
        self.assertEqual(self.policy.read_text(), "Uncommitted\n")

    def test_claim_can_continue_while_both_peers_wait_for_review(self) -> None:
        self.task("codex-open", "Codex", self.side)
        self.task("claude-open", "Claude", self.side)
        self.assertEqual(self.claim(self.merged, self.digest)["status"], "claimed")
        self.assertEqual(self.owed("Claude"), ["codex-open"])
        self.assertEqual(self.owed("Codex"), ["claude-open"])
        with self.assertRaisesRegex(RuntimeError, "lacks independent review approval"):
            coord.integrate_candidate(self.state_dir, self.repo, self.side, "Claude", "claude-open")

    def test_claim_rejects_an_unknown_peer(self) -> None:
        args = ["--state-dir", str(self.state_dir), "claim-task", "--task", "new", "--owner", "Codex peer",
                "--spec-sha256", "s", "--baseline", self.merged, "--description", "Independent work"]
        err = io.StringIO()
        with mock.patch.object(scratch, "leftovers", return_value=[]), contextlib.redirect_stderr(err):
            self.assertEqual(coord.main(args), 2)
        self.assertIn("names no agent with a route", err.getvalue())


class CarriedApprovalTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.repo = self.root / "repo"
        self.base = self.commit_files({"docs/CONSTITUTION.md": "Policy\n", "f.txt": "".join(f"{n}\n" for n in range(1, 21))},
                                      "base", init=True)
        self.approved = self.branch_commit("side", self.base, {"f.txt": self.lines(10, "ten changed")}, "change ten")
        self.state_dir = self.root / "state"
        seed = self.root / "seed.json"
        seed.write_text(json.dumps({"version": 1, "routes": [
            {"peer": "Claude", "harness": "claude code", "availability": "available"},
            {"peer": "Codex", "harness": "current codex session", "availability": "available"},
        ]}))
        self.state_dir.mkdir()
        self.spec = hashlib.sha256(b"Policy\n").hexdigest()
        coord.init_state(self.state_dir, seed, spec_sha256=self.spec)
        now = datetime.now(timezone.utc)
        coord.record_observation(self.state_dir, "claude:claude-code", "5h", 80.0, iso(now), iso(now + timedelta(minutes=30)), "fixture")
        report = self.root / "review.md"
        report.write_text(f"Approved {self.approved}\n")
        with coord._state_lock(self.state_dir):
            state = coord._load_state(self.state_dir)
            state["tasks"]["t"] = {"task_id": "t", "owner": "Codex", "status": "checkpointed", "spec_sha256": self.spec,
                                   "baseline_sha": self.base, "candidate_sha": self.approved, "review_verdict": "approved",
                                   "review_approved_sha": self.approved, "review_report_path": str(report),
                                   "review_report_sha256": hashlib.sha256(report.read_bytes()).hexdigest()}
            coord._save_state(self.state_dir, state)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def git(self, *args: str) -> str:
        return subprocess.check_output(["git", "-C", str(self.repo), *args], text=True).strip()

    def lines(self, at: int, text: str, extra: str = "") -> str:
        return "".join(f"{text if n == at else n}\n" for n in range(1, 21)) + extra

    def commit_files(self, files: dict[str, str | bytes], message: str, init: bool = False) -> str:
        if init:
            subprocess.run(["git", "init", "-q", "-b", "main", str(self.repo)], check=True)
            self.git("config", "--local", "user.name", "Fixture")
            self.git("config", "--local", "user.email", "fixture@example.invalid")
        for name, body in files.items():
            path = self.repo / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(body) if isinstance(body, bytes) else path.write_text(body)
        self.git("add", *files)
        self.git("commit", "-q", "-m", message)
        return self.git("rev-parse", "HEAD")

    def branch_commit(self, name: str, start: str, files: dict[str, str | bytes], message: str) -> str:
        self.git("checkout", "-q", "-b", name, start)
        sha = self.commit_files(files, message)
        self.git("checkout", "-q", "main")
        return sha

    def rebase_onto_main(self, name: str, sha: str) -> str:
        self.git("checkout", "-q", "-b", name, "main")
        self.git("cherry-pick", sha)
        rebased = self.git("rev-parse", "HEAD")
        self.git("checkout", "-q", "main")
        return rebased

    def integrate(self, sha: str, peer: str = "Claude", route: str = "claude:claude-code", **extra: object) -> dict:
        with mock.patch.object(coord, "_validate_integration_tree", return_value={"fixture": "passed"}):
            return coord.integrate_candidate(self.state_dir, self.repo, sha, peer, "t", integration_route=route, **extra)

    def test_only_identical_changes_at_the_same_place_carry(self) -> None:
        self.commit_files({"g.txt": "unrelated\n"}, "main moves on")
        self.assertEqual(gate.carried(self.approved, self.rebase_onto_main("same", self.approved), self.repo),
                         gate.change_id(self.approved, self.repo))
        moved = self.branch_commit("moved", self.git("rev-parse", "main"), {"f.txt": self.lines(10, "10", "ten changed\n")}, "x")
        self.assertIsNone(gate.carried(self.approved, moved, self.repo))
        spaced = self.branch_commit("spaced", self.base, {"f.txt": self.lines(10, "ten  changed")}, "x")
        old_ids = {subprocess.run(["git", "patch-id", "--stable"], input=self.git("show", sha), capture_output=True, text=True,
                                  check=True).stdout.split()[0] for sha in (self.approved, spaced)}
        self.assertEqual(len(old_ids), 1)
        self.assertIsNone(gate.carried(self.approved, spaced, self.repo))
        self.commit_files({"f.txt": self.lines(12, "twelve on main")}, "context shifts")
        self.assertIsNone(gate.carried(self.approved, self.rebase_onto_main("shifted", self.approved), self.repo))
        binary = self.branch_commit("bin", self.base, {"b.bin": b"\x00\x01"}, "binary")
        self.assertIsNone(gate.change_id(binary, self.repo))
        self.assertIsNone(gate.change_id(self.approved[:9], self.repo))

    def test_integration_carries_approval_to_a_byte_identical_rebase_on_main(self) -> None:
        self.commit_files({"g.txt": "unrelated\n"}, "main moves on")
        rebased = self.rebase_onto_main("same", self.approved)
        result = self.integrate(rebased)
        self.assertEqual(result["main_head"], rebased)
        task = coord._load_state(self.state_dir)["tasks"]["t"]
        self.assertEqual((task["status"], task["candidate_sha"], task["approval_carried_from"]), ("integrated", rebased, self.approved))
        self.assertEqual(task["review_approved_sha"], self.approved)

    def test_recovery_after_a_failed_state_write_records_the_carried_approval(self) -> None:
        self.commit_files({"g.txt": "unrelated\n"}, "main moves on")
        rebased = self.rebase_onto_main("same", self.approved)
        save, failed = coord._save_state, []

        def fail_once(state_dir: Path, state: dict) -> None:
            if not failed and state["tasks"]["t"].get("status") == "integrated":
                failed.append(True)
                raise OSError("injected state-write failure")
            save(state_dir, state)

        with mock.patch.object(coord, "_save_state", side_effect=fail_once), self.assertRaisesRegex(OSError, "injected"):
            self.integrate(rebased)
        self.assertEqual((self.git("rev-parse", "main"), coord._load_state(self.state_dir)["tasks"]["t"]["status"]),
                         (rebased, "checkpointed"))
        now = datetime.now(timezone.utc)
        coord.record_observation(self.state_dir, "codex:current-codex-session", "5h", 80.0, iso(now), iso(now + timedelta(minutes=30)),
                                 "fixture")
        self.assertTrue(self.integrate(rebased, "Codex", "codex:current-codex-session")["already_integrated"])
        task = coord._load_state(self.state_dir)["tasks"]["t"]
        self.assertEqual((task["status"], task["integration_commit"], task["integration_owner"]), ("integrated", rebased, "Claude"))
        self.assertEqual((task["approval_carried_from"], task["carried_change_id"]),
                         (self.approved, gate.change_id(self.approved, self.repo)))

    def test_a_failed_or_superseded_landing_attempt_is_not_credited(self) -> None:
        base = self.commit_files({"g.txt": "unrelated\n"}, "main moves on")
        rebased = self.rebase_onto_main("same", self.approved)
        real = subprocess.run

        def merge_fails(cmd, *args, **kwargs):
            if "merge" in cmd and "--ff-only" in cmd:
                return subprocess.CompletedProcess(cmd, 1, "", "injected merge failure")
            return real(cmd, *args, **kwargs)

        with mock.patch.object(coord.subprocess, "run", side_effect=merge_fails), \
                self.assertRaisesRegex(RuntimeError, "failed safely"):
            self.integrate(rebased)
        self.assertNotIn("landing_attempt", coord._load_state(self.state_dir)["tasks"]["t"])
        self.assertEqual(self.git("rev-parse", "main"), base)

        with coord._state_lock(self.state_dir):
            state = coord._load_state(self.state_dir)
            state["tasks"]["t"]["landing_attempt"] = {"owner": "Claude", "candidate": rebased, "id": "interrupted-before-git"}
            coord._save_state(self.state_dir, state)
        descendant = self.branch_commit("other-task", rebased, {"h.txt": "another task\n"}, "another task")
        self.git("merge", "-q", "--ff-only", descendant)
        now = datetime.now(timezone.utc)
        coord.record_observation(self.state_dir, "codex:current-codex-session", "5h", 80.0, iso(now), iso(now + timedelta(minutes=30)),
                                 "fixture")
        self.assertTrue(self.integrate(rebased, "Codex", "codex:current-codex-session")["already_integrated"])
        task = coord._load_state(self.state_dir)["tasks"]["t"]
        self.assertEqual((task["status"], task["integration_commit"], task["reconciled_by"]), ("integrated", descendant, "Codex"))
        self.assertNotIn("integration_owner", task)

    def test_interrupted_landings_are_credited_only_by_their_reflog_marker(self) -> None:
        self.commit_files({"g.txt": "unrelated\n"}, "main moves on")
        rebased = self.rebase_onto_main("same", self.approved)
        save, failed = coord._save_state, []

        def fail_once(state_dir: Path, state: dict) -> None:
            if not failed and state["tasks"]["t"].get("status") == "integrated":
                failed.append(True)
                raise OSError("injected state-write failure")
            save(state_dir, state)

        with mock.patch.object(coord, "_save_state", side_effect=fail_once), self.assertRaisesRegex(OSError, "injected"):
            self.integrate(rebased, no_ff=True)
        merge = self.git("rev-parse", "main")
        self.assertNotEqual(merge, rebased)
        now = datetime.now(timezone.utc)
        coord.record_observation(self.state_dir, "codex:current-codex-session", "5h", 80.0, iso(now), iso(now + timedelta(minutes=30)),
                                 "fixture")
        self.integrate(rebased, "Codex", "codex:current-codex-session")
        task = coord._load_state(self.state_dir)["tasks"]["t"]
        self.assertEqual((task["integration_commit"], task["integration_owner"], task["reconciled_by"]), (merge, "Claude", "Codex"))

        with coord._state_lock(self.state_dir):
            state = coord._load_state(self.state_dir)
            state["tasks"]["t"].update(status="checkpointed", integration_commit=None,
                                       landing_attempt={"owner": "Claude", "candidate": rebased, "id": "never-ran"})
            state["tasks"]["t"].pop("integration_owner")
            coord._save_state(self.state_dir, state)
        self.integrate(rebased, "Codex", "codex:current-codex-session")
        self.assertNotIn("integration_owner", coord._load_state(self.state_dir)["tasks"]["t"])

    def test_a_changed_or_stacked_rebase_still_needs_review(self) -> None:
        self.commit_files({"g.txt": "unrelated\n"}, "main moves on")
        changed = self.branch_commit("changed", self.git("rev-parse", "main"), {"f.txt": self.lines(10, "ten edited")}, "x")
        with self.assertRaisesRegex(RuntimeError, "lacks independent review approval"):
            self.integrate(changed)
        extra = self.branch_commit("extra", self.git("rev-parse", "main"), {"h.txt": "unreviewed\n"}, "unreviewed")
        self.git("checkout", "-q", "-b", "stacked", extra)
        self.git("cherry-pick", self.approved)
        stacked = self.git("rev-parse", "HEAD")
        self.git("checkout", "-q", "main")
        with self.assertRaisesRegex(RuntimeError, "directly on main"):
            self.integrate(stacked)
        self.assertEqual(self.git("rev-parse", "main"), self.git("rev-parse", "extra~1"))

    def test_moved_main_invalidates_a_direct_claim_even_with_cached_policy(self) -> None:
        head = self.commit_files({"docs/CONSTITUTION.md": "New policy\n"}, "revise policy")
        for revision, message in ((self.base, "Canonical main"), (head, "constitution")):
            with self.subTest(revision=revision), self.assertRaisesRegex(RuntimeError, message):
                coord.claim_task(self.state_dir, "new", "Codex", self.spec, revision, "test", repo=self.repo)
        self.assertNotIn("new", coord._load_state(self.state_dir)["tasks"])

    def checkpoint_other(self, sha: object) -> None:
        with coord._state_lock(self.state_dir):
            state = coord._load_state(self.state_dir)
            state["tasks"]["other"].update(status="checkpointed", candidate_sha=sha)
            coord._save_state(self.state_dir, state)

    def test_another_task_in_the_stack_must_land_first(self) -> None:
        tip = self.branch_commit("top", self.approved, {"tip": "top\n"}, "top")
        coord.claim_task(self.state_dir, "other", "Codex", self.spec, self.base, "top", repo=self.repo)
        report = self.root / "tip.md"
        report.write_text(f"Approved {tip}\n")
        coord.record_review(self.state_dir, "other", tip, "Claude", "approved", str(report))
        with mock.patch.object(coord, "_validate_integration_tree", return_value=[]) as validate:
            for merge in (True, False):
                with self.assertRaisesRegex(RuntimeError, "task t "):
                    coord.integrate_candidate(self.state_dir, self.repo, tip, "Codex", "other", no_ff=merge)
            validate.assert_not_called()
            self.assertEqual(self.git("rev-parse", "main"), self.base)
            self.integrate(self.approved)
            coord.integrate_candidate(self.state_dir, self.repo, tip, "Codex", "other")
            self.assertEqual(self.git("rev-parse", "main"), tip)

    def test_a_checkpoint_during_validation_blocks_the_merge(self) -> None:
        ancestor = self.branch_commit("early", self.base, {"child": "early\n"}, "early")
        tip = self.branch_commit("late", ancestor, {"child": "late\n"}, "late")
        coord.claim_task(self.state_dir, "other", "Codex", self.spec, self.base, "early", repo=self.repo)
        report = self.root / "late.md"
        report.write_text(f"Approved {tip}\n")
        coord.record_review(self.state_dir, "t", tip, "Claude", "approved", str(report))
        with mock.patch.object(coord, "_validate_integration_tree", side_effect=lambda *_: self.checkpoint_other(ancestor)):
            with self.assertRaisesRegex(RuntimeError, "task other "):
                coord.integrate_candidate(self.state_dir, self.repo, tip, "Codex", "t")
        self.assertEqual(self.git("rev-parse", "main"), self.base)
        self.assertEqual(self.git("status", "--porcelain"), "")
        self.assertIsNone(coord._load_state(self.state_dir)["integration_lock"])

    def test_a_shared_tip_needs_both_approvals(self) -> None:
        coord.claim_task(self.state_dir, "other", "Codex", self.spec, self.base, "shared", repo=self.repo)
        self.checkpoint_other(self.approved)
        with self.assertRaisesRegex(RuntimeError, "task other "):
            self.integrate(self.approved)
        report = self.root / "shared.md"
        report.write_text(f"Approved {self.approved}\n")
        coord.record_review(self.state_dir, "other", self.approved, "Claude", "approved", str(report))
        report.write_text(f"Changed {self.approved}\n")
        with self.assertRaisesRegex(RuntimeError, "review report changed"):
            self.integrate(self.approved)
        report.write_text(f"Approved {self.approved}\n")
        self.assertTrue(self.integrate(self.approved)["integrated"])

    def test_carrying_approval_preserves_a_shared_review(self) -> None:
        coord.claim_task(self.state_dir, "other", "Codex", self.spec, self.base, "shared", repo=self.repo)
        self.checkpoint_other(self.approved)
        coord.record_review(self.state_dir, "other", self.approved, "Claude", "blocked")
        current = self.commit_files({"g.txt": "another task\n"}, "advance main")
        rebased = self.rebase_onto_main("carry", self.approved)
        with self.assertRaisesRegex(RuntimeError, "task other "):
            self.integrate(rebased)
        self.assertEqual(self.git("rev-parse", "main"), current)
        report = self.root / "other.md"
        report.write_text(f"Approved {self.approved}\n")
        coord.record_review(self.state_dir, "other", self.approved, "Claude", "approved", str(report))
        self.checkpoint_other(rebased)
        self.assertEqual(self.integrate(rebased)["main_head"], rebased)

    def test_an_exact_rebase_review_preserves_the_original_review_group(self) -> None:
        coord.claim_task(self.state_dir, "other", "Codex", self.spec, self.base, "shared", repo=self.repo)
        self.checkpoint_other(self.approved)
        coord.record_review(self.state_dir, "other", self.approved, "Claude", "blocked")
        current = self.commit_files({"g.txt": "another task\n"}, "advance main")
        rebased = self.rebase_onto_main("fresh", self.approved)
        report = self.root / "fresh.md"
        report.write_text(f"Approved {rebased}\n")
        coord.record_review(self.state_dir, "t", rebased, "Claude", "approved", str(report))
        with self.assertRaisesRegex(RuntimeError, "task other "):
            self.integrate(rebased)
        self.assertEqual(self.git("rev-parse", "main"), current)
        old = self.root / "other.md"
        old.write_text(f"Approved {self.approved}\n")
        coord.record_review(self.state_dir, "other", self.approved, "Claude", "approved", str(old))
        self.checkpoint_other(rebased)
        old.write_text(f"Different {self.approved}\n")
        with self.assertRaisesRegex(RuntimeError, "review report changed"):
            self.integrate(rebased)
        old.write_text(f"Approved {self.approved}\n")
        self.assertEqual(self.integrate(rebased)["main_head"], rebased)

    def test_post_merge_hook_reads_the_snapshot_without_waiting_for_its_parent(self) -> None:
        hooks = self.root / "hooks"
        hooks.mkdir()
        self.git("config", "--local", "core.hooksPath", str(hooks))
        hook = hooks / "post-merge"
        result = self.root / "post-merge-result"
        hook.write_text(f"""#!{sys.executable}
import json, pathlib, subprocess, sys
cmd = [sys.executable, "-B", {coord.__file__!r}, "--state-dir", {str(self.state_dir)!r}]
snapshot = json.loads(subprocess.check_output(cmd + ["status"], timeout=3))
assert snapshot["integration_lock"]["candidate_sha"] == "{self.approved}"
blocked = subprocess.run(cmd + ["record-review", "--task", "t", "--candidate", "{self.approved}",
                               "--reviewer", "Claude", "--verdict", "blocked"], timeout=3)
assert blocked.returncode != 0
pathlib.Path({str(result)!r}).write_text("ok")
""")
        hook.chmod(0o700)
        self.assertEqual(self.integrate(self.approved)["main_head"], self.approved)
        self.assertTrue(result.exists(), "merge hook could not read status or block recursive writes")
        self.assertEqual(coord._load_state(self.state_dir)["tasks"]["t"]["review_verdict"], "approved")

    def test_a_malformed_old_checkpoint_cannot_hide_a_review_or_break_unrelated_work(self) -> None:
        coord.claim_task(self.state_dir, "other", "Codex", self.spec, self.base, "other", repo=self.repo)
        self.checkpoint_other([self.base])
        coord.record_review(self.state_dir, "other", self.approved, "Claude", "blocked")
        with self.assertRaisesRegex(RuntimeError, "task other "):
            self.integrate(self.approved)
        coord.record_review(self.state_dir, "other", self.base, "Claude", "blocked")
        self.assertEqual(self.integrate(self.approved)["main_head"], self.approved)

    def test_a_blocked_review_is_visible_before_the_next_checkpoint(self) -> None:
        coord.claim_task(self.state_dir, "other", "Codex", self.spec, self.base, "other", repo=self.repo)
        self.checkpoint_other(self.base)
        args = ["--state-dir", str(self.state_dir), "record-review", "--task", "other",
                "--candidate", self.approved, "--reviewer", "Claude", "--verdict", "blocked"]
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(coord.main(args), 0)
        with self.assertRaisesRegex(RuntimeError, "task other "):
            self.integrate(self.approved)
        self.assertEqual(self.git("rev-parse", "main"), self.base)
        report = self.root / "blocked.md"
        report.write_text(f"Blocked {self.approved}\n")
        coord.record_review(self.state_dir, "other", self.approved, "Claude", "blocked", str(report))
        with self.assertRaisesRegex(RuntimeError, "task other "):
            self.integrate(self.approved)
        self.assertEqual(self.git("rev-parse", "main"), self.base)


if __name__ == "__main__":
    unittest.main()
