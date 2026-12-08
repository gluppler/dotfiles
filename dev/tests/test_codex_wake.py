from contextlib import contextmanager
from datetime import datetime, timezone
from hashlib import sha256
import json
import os
from pathlib import Path
import plistlib
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
import codex_wake
import coord


class WakeTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.state_dir = Path(directory.name)
        self.path = self.state_dir / "wake.json"
        self.now = 1800000000
        self.thread = "thread-under-test"
        self.goal = {
            "threadId": self.thread, "status": "usageLimited", "createdAt": 1,
            "updatedAt": 2, "objective": "Existing daily-driver goal", "tokenBudget": 10000,
        }
        self.timer = {
            "status": "armed", "armed_at": self.now - 200,
            "due": self.now, "reset": self.now - 1, "window": "primary",
            "thread": self.thread, "worktree": "/worktree", "spec_sha256": "constitution",
            "account": sha256(b"test-account").hexdigest(), "goal": codex_wake.goal_identity(self.goal),
        }
        self.route = {
            "peer": "Codex", "provider": "OpenAI", "route_id": codex_wake.ROUTE,
            "latched_block": "quota_exhausted", "availability": "quota_exhausted",
            "blocked_at": datetime.fromtimestamp(self.now - 100, timezone.utc).isoformat(),
            "block_generation": "initial", "in_flight_requests": [], "observations": [],
        }
        coord._atomic_write_json(self.path, self.timer)
        self.checkpoint = self.state_dir / "checkpoints" / "codex.json"
        coord._atomic_write_json(self.checkpoint, {
            "quota_scope": codex_wake.ROUTE, "worktree": "/worktree",
            "wake_thread": self.thread, "wake_block_generation": "initial",
        })
        coord._save_state(self.state_dir, {
            "version": 1, "spec_sha256": "constitution",
            "routes": {codex_wake.ROUTE: self.route}, "reservations": {},
            "checkpoints": {"codex": {"path": str(self.checkpoint)}},
        })
        self.requests = []
        self.response = {
            "accountId": "test-account", "ordinaryUsageAllowed": True,
            "rateLimits": {
                "limitId": "codex", "primary": {"usedPercent": 5, "resetsAt": self.now + 200},
                "secondary": {"usedPercent": 40, "resetsAt": self.now + 400},
            },
        }

    @contextmanager
    def connect(self):
        yield self.request

    def request(self, method, params):
        self.requests.append(method)
        if method == "thread/read":
            return {"thread": {
                "id": self.thread, "cwd": self.timer["worktree"], "modelProvider": "openai",
                "status": {"type": "idle"},
            }}
        if method == "thread/goal/get":
            return {"goal": dict(self.goal)}
        if method == "account/rateLimits/read":
            self.assertEqual(params, {"excludeResetCreditDetails": True, "supportsLunaReserve": False})
            return self.response
        self.assertEqual(method, "thread/goal/set")
        self.assertEqual(params, {
            "threadId": self.thread, "status": "active", "origin": "automatic",
        })
        return {"goal": {**self.goal, "status": "active"}}

    def run_wake(self, now=None, verify_spec=None):
        return codex_wake.wake(
            self.path, self.state_dir, self.connect,
            lambda: self.now if now is None else now, verify_spec=verify_spec,
        )

    def test_arm_from_linked_worktree_registers_canonical_script(self):
        primary = self.state_dir / "primary"
        linked = self.state_dir / "linked"
        unrelated = self.state_dir / "unrelated"
        primary.mkdir()
        unrelated.mkdir()

        def git(*args):
            subprocess.run(["git", "-C", str(primary), *args], check=True)

        git("init", "--quiet", "-b", "main")
        source = Path(codex_wake.__file__).resolve().parents[1]
        for relative in ("tools/codex_wake.py", "tools/coord.py", "docs/CONSTITUTION.md"):
            target = primary / relative
            target.parent.mkdir(exist_ok=True)
            target.write_bytes((source / relative).read_bytes())
        git("add", ".")
        git("-c", "user.name=Wake Test", "-c", "user.email=wake@example.test",
            "commit", "--quiet", "--no-gpg-sign", "-m", "Wake fixture")
        git("worktree", "add", "--quiet", "--detach", str(linked))
        git("-C", str(unrelated), "init", "--quiet")

        state = coord.default_state_dir(primary)
        coord._save_state(state, {
            "version": 1, "spec_sha256": sha256((primary / "docs" / "CONSTITUTION.md").read_bytes()).hexdigest(),
            "routes": {codex_wake.ROUTE: {}}, "reservations": {}, "checkpoints": {},
        })
        self.thread = "e2707bff-5f74-4983-bd6e-ba15b410d0c3"
        self.goal.update(threadId=self.thread, status="active")
        reset = int(time.time()) + 3600
        self.response["rateLimits"]["primary"]["resetsAt"] = reset
        self.response["rateLimits"]["secondary"]["resetsAt"] = reset + 3600
        self.timer["worktree"] = str(linked.resolve())
        self.addCleanup(os.chdir, Path.cwd())

        real_run = subprocess.run
        jobs = []

        def run(command, **kwargs):
            if command[0] == "/bin/launchctl":
                jobs.append(plistlib.loads(Path(command[-1]).read_bytes()))
                return subprocess.CompletedProcess(command, 0)
            return real_run(command, **kwargs)

        with (
            patch.dict(os.environ, CODEX_THREAD_ID=self.thread),
            patch.object(codex_wake, "app_server", self.connect),
            patch.object(subprocess, "run", side_effect=run),
        ):
            os.chdir(unrelated)
            with self.assertRaisesRegex(ValueError, "worktree of this repository"):
                codex_wake.arm(primary.resolve(), state)
            self.assertEqual(self.requests, [])
            self.assertEqual(jobs, [])

            os.chdir(linked / "tools")
            with self.assertRaisesRegex(ValueError, "primary worktree"):
                codex_wake.arm(linked.resolve(), state)
            self.assertEqual(self.requests, [])
            self.assertEqual(jobs, [])

            (linked / "tools" / "coord.py").write_text("raise RuntimeError('linked branch code')\n")
            path, _ = codex_wake.arm(primary.resolve(), state)

        timer = json.loads(path.read_text())
        self.assertEqual(path.parent, state / "codex-wakes")
        self.assertEqual(timer["worktree"], str(linked.resolve()))
        self.assertEqual(timer["due"], (reset // 60 + 1) * 60)
        self.assertEqual(self.requests, ["thread/read", "thread/goal/get", "account/rateLimits/read"])
        self.assertEqual(len(jobs), 1)
        self.assertEqual(jobs[0]["WorkingDirectory"], str(primary.resolve()))
        self.assertEqual(jobs[0]["ProgramArguments"], [
            sys.executable, "-B", str(primary.resolve() / "tools" / "codex_wake.py"), "fire", str(path),
        ])

    def test_due_time_recovers_existing_goal_once(self):
        self.assertIsNone(self.run_wake(self.now - 1))
        self.assertEqual(self.requests, [])
        self.assertIn("was reactivated", self.run_wake())
        self.assertIsNone(self.run_wake())
        self.assertEqual(self.requests.count("account/rateLimits/read"), 1)
        self.assertEqual(self.requests.count("thread/goal/set"), 1)
        self.assertEqual(json.loads(self.path.read_text())["status"], "finished")

    def test_weekly_only_bucket_recovers_the_armed_weekly_window(self):
        bucket = self.response.pop("rateLimits")
        bucket["primary"]["windowDurationMins"] = 10080
        bucket["secondary"] = None
        self.response["rateLimitsByLimitId"] = {"codex": bucket}

        self.assertIn("was reactivated", self.run_wake())
        self.assertEqual(self.requests.count("account/rateLimits/read"), 1)

    def test_missing_armed_window_does_not_activate(self):
        self.response["rateLimits"]["secondary"] = None
        self.timer["window"] = "secondary"
        coord._atomic_write_json(self.path, self.timer)

        self.assertIn("did not match the armed account and window", self.run_wake())
        self.assertEqual(self.requests.count("account/rateLimits/read"), 1)
        self.assertNotIn("thread/goal/set", self.requests)

    def test_launchd_uses_calendar_without_keepalive(self):
        when = datetime.fromtimestamp(self.now, timezone.utc)
        payload = plistlib.dumps(codex_wake.launch_job("fixture", Path("/worktree"), self.path, when))
        job = plistlib.loads(payload)
        self.assertEqual(job["StartCalendarInterval"]["Minute"], when.minute)
        self.assertNotIn("StartInterval", job)
        self.assertNotIn("KeepAlive", job)
        self.assertLessEqual(len(payload), 65536)

    def test_finished_job_unloads_after_notification_failure(self):
        thread = "e2707bff-5f74-4983-bd6e-ba15b410d0c3"
        label = f"local.dotfiles.codex-wake.{thread}.{self.timer['reset']}"
        path = self.state_dir / "codex-wakes" / f"{label}.json"
        coord._atomic_write_json(path, dict(self.timer, thread=thread))

        with (
            patch.object(codex_wake, "wake", return_value=None),
            patch.object(subprocess, "run") as run,
        ):
            codex_wake.fire_job(path, self.state_dir, self.state_dir)
        run.assert_not_called()

        def finish(*args, **kwargs):
            coord._atomic_write_json(path, dict(self.timer, thread=thread, status="finished"))
            return "Authoritative result retained locally"

        commands = []

        def failing_notification(command, **kwargs):
            commands.append(command)
            if command[0] == "/usr/bin/osascript":
                raise subprocess.CalledProcessError(1, command)

        with (
            patch.object(codex_wake, "wake", side_effect=finish),
            patch.object(subprocess, "run", side_effect=failing_notification),
        ):
            with self.assertRaises(subprocess.CalledProcessError):
                codex_wake.fire_job(path, self.state_dir, self.state_dir)
        self.assertEqual(commands[0][0], "/usr/bin/osascript")
        self.assertEqual(commands[1], ["/bin/launchctl", "bootout", f"gui/{codex_wake.os.getuid()}/{label}"])
        self.assertEqual(json.loads(path.read_text())["status"], "finished")

    def test_job_rejects_mismatched_filename_before_contact_or_cleanup(self):
        path = self.state_dir / "codex-wakes" / "another-service.json"
        coord._atomic_write_json(path, dict(self.timer, thread="e2707bff-5f74-4983-bd6e-ba15b410d0c3"))
        with patch.object(codex_wake, "wake") as wake, patch.object(subprocess, "run") as run:
            with self.assertRaisesRegex(ValueError, "does not match"):
                codex_wake.fire_job(path, self.state_dir, self.state_dir)
        wake.assert_not_called()
        run.assert_not_called()

    def test_concurrent_wakes_share_one_attempt(self):
        workers = [threading.Thread(target=self.run_wake) for _ in range(4)]
        for worker in workers:
            worker.start()
        for worker in workers:
            worker.join()
        self.assertEqual(self.requests.count("account/rateLimits/read"), 1)
        self.assertEqual(self.requests.count("thread/goal/set"), 1)

    def test_expired_wake_sends_no_request(self):
        self.assertIn("expired", self.run_wake(self.now + codex_wake.WAKE_GRACE + 1))
        self.assertEqual(self.requests, [])

    def test_changed_specification_sends_no_request(self):
        self.assertIn("constitution changed", self.run_wake(verify_spec=lambda: "changed"))
        self.assertEqual(self.requests, [])

    def test_manual_pause_sends_no_quota_request(self):
        self.goal["status"] = "paused"
        self.assertIn("must be usageLimited", self.run_wake())
        self.assertNotIn("account/rateLimits/read", self.requests)
        self.assertNotIn("thread/goal/set", self.requests)

    def test_manual_pause_during_recovery_prevents_activation(self):
        old_request = self.request

        def request(method, params):
            response = old_request(method, params)
            if method == "account/rateLimits/read":
                self.goal["status"] = "paused"
            return response

        self.request = request
        self.assertIn("activation was declined", self.run_wake())
        self.assertNotIn("thread/goal/set", self.requests)

    def test_correlated_latch_sends_no_request(self):
        state = coord._load_state(self.state_dir)
        state["routes"]["herdr"] = {**self.route, "route_id": "herdr"}
        coord._save_state(self.state_dir, state)
        self.assertIn("correlated quota scope", self.run_wake())
        self.assertEqual(self.requests, [])

    def test_unknown_ordinary_quota_does_not_activate_or_retry(self):
        self.response["ordinaryUsageAllowed"] = None
        self.assertIn("work threshold", self.run_wake())
        self.assertIsNone(self.run_wake())
        self.assertEqual(self.requests.count("account/rateLimits/read"), 1)
        self.assertNotIn("thread/goal/set", self.requests)
        self.assertEqual(coord._load_state(self.state_dir)["routes"][codex_wake.ROUTE]["latched_block"], "quota_exhausted")

    def test_exact_drain_threshold_does_not_activate(self):
        self.response["rateLimits"]["secondary"]["usedPercent"] = 90
        self.assertIn("work threshold", self.run_wake())
        self.assertNotIn("thread/goal/set", self.requests)

    def test_account_mismatch_does_not_activate(self):
        self.response["accountId"] = "different-account"
        self.assertIn("did not match", self.run_wake())
        self.assertNotIn("thread/goal/set", self.requests)

    def test_checkpoint_identity_mismatch_sends_no_request(self):
        checkpoint = json.loads(self.checkpoint.read_text())
        checkpoint["wake_thread"] = "other-thread"
        coord._atomic_write_json(self.checkpoint, checkpoint)
        self.assertIn("checkpoint does not match", self.run_wake())
        self.assertEqual(self.requests, [])

    def test_interrupted_wake_does_not_retry(self):
        self.timer["status"] = "consumed"
        coord._atomic_write_json(self.path, self.timer)
        self.assertIsNone(self.run_wake())
        self.assertEqual(self.requests, [])

    def test_newer_quota_block_is_not_cleared(self):
        old_request = self.request

        def request(method, params):
            response = old_request(method, params)
            if method == "account/rateLimits/read":
                coord.trip_circuit_breaker(
                    self.state_dir, "route", codex_wake.ROUTE, "quota_exhausted", "new block"
                )
            return response

        self.request = request
        self.assertIn("changed while checking", self.run_wake())
        self.assertNotIn("thread/goal/set", self.requests)
