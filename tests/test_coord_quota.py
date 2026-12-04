#!/usr/bin/env python3
"""Unit tests for quota circuit breaker, checkpoints, task claims, and main integration."""

from __future__ import annotations

import contextlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import coord


def _write_seed(path: Path) -> Path:
    seed = {
        "version": 1,
        "routes": [
            {
                "peer": "Gemini",
                "harness": "Antigravity CLI",
                "provider": "Google",
                "account_scope": "acct-g",
                "model": "Gemini 4 Neon (High)",
                "quota_pools": ["pool-gemini"],
                "native_pool": "pool-gemini",
                "session": "sess-g1",
                "activity": "available",
                "availability": "available",
                "observations": [
                    {
                        "window": "weekly",
                        "remaining_pct": 80.0,
                        "observed_at": "2026-12-04T00:00:00Z",
                        "expires_at": "2026-12-04T06:00:00Z",
                        "reset_at": "2026-12-11T00:00:00Z",
                        "source": "mock",
                        "reliability": "verified",
                    },
                    {
                        "window": "5h",
                        "remaining_pct": 40.0,
                        "observed_at": "2026-12-04T00:00:00Z",
                        "expires_at": "2026-12-04T06:00:00Z",
                        "reset_at": "2026-12-04T05:00:00Z",
                        "source": "mock",
                        "reliability": "verified",
                    },
                ],
            },
            {
                "peer": "Gemini",
                "harness": "Antigravity Native Subagent",
                "provider": "Google",
                "account_scope": "acct-g",
                "model": "Gemini 4 Hydrogen",
                "quota_pools": [],
                "native_pool": "pool-gemini",
                "session": "sess-sub1",
                "activity": "available",
                "availability": "available",
                "observations": [],
            },
            {
                "peer": "Codex",
                "harness": "Codex CLI",
                "provider": "OpenAI",
                "account_scope": None,
                "model": "gpt-5",
                "quota_pools": None,
                "native_pool": None,
                "session": "sess-c1",
                "activity": "paused",
                "availability": "quota_exhausted",
                "observations": [],
                "reported_reset_local": "2026-12-04 01:00",
            },
            {
                "peer": "Codex",
                "harness": "Codex Alt",
                "provider": "OpenAI",
                "account_scope": None,
                "model": "gpt-5",
                "quota_pools": None,
                "native_pool": None,
                "session": "sess-c2",
                "activity": "available",
                "availability": "available",
                "observations": [],
            },
            {
                "peer": "Claude",
                "harness": "Claude Code",
                "provider": "Anthropic",
                "account_scope": "acct-c",
                "model": "opus",
                "quota_pools": ["pool-claude"],
                "native_pool": "pool-claude",
                "session": "sess-cl1",
                "activity": "available",
                "availability": "available",
                "observations": [],
            },
        ],
    }
    seed_path = path / "seed.json"
    seed_path.write_text(json.dumps(seed), encoding="utf-8")
    return seed_path


def _cp_payload(task_id: str, worktree: str, base_sha: str, cand_sha: str) -> dict:
    return {
        "agent_identity": "Codex",
        "harness": "Codex CLI",
        "model": "gpt-5",
        "reasoning_effort": "high",
        "quota_scope": "pool-openai",
        "last_remaining_pct": 4.0,
        "telemetry_timestamp": "2026-12-04T00:00:00Z",
        "shutdown_reason": "5% reserve",
        "task_id": task_id,
        "worktree": worktree,
        "branch": "agy",
        "baseline_sha": base_sha,
        "candidate_sha": cand_sha,
        "modified_files": ["f.txt"],
        "final_completed_edits": ["f.txt"],
        "incomplete_edits": [],
        "completed_requirements": ["edit"],
        "pending_requirements": ["integrate"],
        "passed_validation": [],
        "failed_validation": [],
        "pending_validation": [],
        "pending_reviews": [],
        "known_defects": [],
        "blocking_dependencies": [],
        "next_actions": ["integrate"],
        "task_ownership_status": "transferred",
        "integration_ownership_status": "unclaimed",
        "known_reset_information": "unknown",
    }


class CoordQuotaTests(unittest.TestCase):
    def test_thresholds_budget_burn_nan_zero_latch_and_shared_pool_obs(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            sdir = root / "state"
            coord.init_state(sdir, _write_seed(root), spec_sha256="abc")
            rid = "gemini:antigravity-cli:sess-g1"
            sub_rid = "gemini:antigravity-native-subagent:sess-sub1"
            now = "2026-12-04T01:00:00Z"

            ev = coord.evaluate_route(sdir, rid, "work", now_iso=now)
            self.assertTrue(ev["allowed"])
            self.assertEqual(ev["effective_remaining_pct"], 40.0)

            with self.assertRaises(ValueError):
                coord.record_observation(sdir, rid, "5h", float("nan"), now, "2026-12-04T06:00:00Z", "mock")
            self.assertFalse(coord.evaluate_route(sdir, rid, "work", estimated_cost_pct=-1.0, now_iso=now)["allowed"])
            self.assertFalse(coord.evaluate_route(sdir, rid, "ping", now_iso=now)["allowed"])

            coord.record_observation(sdir, sub_rid, "5h", 10.0, "2026-12-04T00:30:00Z", "2026-12-04T06:00:00Z", "mock")
            ev_drain = coord.evaluate_route(sdir, rid, "small_safe", now_iso=now)
            self.assertTrue(ev_drain["allowed"])
            self.assertEqual(ev_drain["state"], "draining")

            calls: list[dict] = []
            res_b1 = coord.dispatch(sdir, "req-burn1", rid, "small_safe", lambda r: calls.append(r) or {"ok": True}, estimated_cost_pct=4.5, now_iso=now)
            self.assertTrue(res_b1["dispatched"])
            ev_after = coord.evaluate_route(sdir, rid, "small_safe", now_iso=now)
            self.assertTrue(ev_after["allowed"])
            res_b2 = coord.dispatch(sdir, "req-burn2", rid, "small_safe", lambda r: calls.append(r) or {"ok": True}, estimated_cost_pct=1.0, now_iso=now)
            self.assertFalse(res_b2["dispatched"])
            self.assertEqual(len(calls), 1)

            coord.record_observation(sdir, rid, "5h", 0.0, "2026-12-04T01:30:00Z", "2026-12-04T06:00:00Z", "mock")
            self.assertFalse(coord.evaluate_route(sdir, rid, "checkpoint", now_iso="2026-12-04T02:00:00Z")["allowed"])

    def test_missing_stale_contradictory_and_context_separation(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            sdir = root / "state"
            coord.init_state(sdir, _write_seed(root))
            rid = "gemini:antigravity-cli:sess-g1"
            sub_rid = "gemini:antigravity-native-subagent:sess-sub1"
            claude_rid = "claude:claude-code:sess-cl1"

            miss = coord.evaluate_route(sdir, claude_rid, "work", now_iso="2026-12-04T01:00:00Z")
            self.assertFalse(miss["allowed"])
            self.assertEqual(miss["state"], "missing_or_stale_telemetry")

            stale = coord.evaluate_route(sdir, rid, "work", now_iso="2026-12-04T07:00:00Z")
            self.assertFalse(stale["allowed"])
            self.assertEqual(stale["state"], "missing_or_stale_telemetry")

            coord.record_observation(sdir, sub_rid, "5h", 35.0, "2026-12-04T00:00:00Z", "2026-12-04T06:00:00Z", "mock")
            contra = coord.evaluate_route(sdir, rid, "work", now_iso="2026-12-04T01:00:00Z")
            self.assertFalse(contra["allowed"])
            self.assertEqual(contra["state"], "contradictory_telemetry")

            coord.set_context_state(sdir, claude_rid, True)
            coord.record_observation(sdir, claude_rid, "5h", 90.0, "2026-12-04T00:00:00Z", "2026-12-04T06:00:00Z", "mock")
            ctx = coord.evaluate_route(sdir, claude_rid, "work", now_iso="2026-12-04T01:00:00Z")
            self.assertFalse(ctx["allowed"])
            self.assertEqual(ctx["state"], "context_exhausted")
            self.assertTrue(coord.evaluate_route(sdir, claude_rid, "checkpoint", now_iso="2026-12-04T01:00:00Z")["allowed"])

    def test_fail_closed_peer_pool_unexpected_exhaustion_and_single_use_reactivation(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            sdir = root / "state"
            coord.init_state(sdir, _write_seed(root))
            rid = "gemini:antigravity-cli:sess-g1"
            sub_rid = "gemini:antigravity-native-subagent:sess-sub1"
            codex_rid = "codex:codex-cli:sess-c1"
            codex_alt = "codex:codex-alt:sess-c2"
            now = "2026-12-04T02:00:00Z"

            calls: list[dict] = []

            def stub_transport(req: dict) -> dict:
                calls.append(req)
                return {"ok": True}

            self.assertFalse(coord.dispatch(sdir, "req-c1", codex_rid, "work", stub_transport, now_iso=now)["dispatched"])
            self.assertFalse(coord.dispatch(sdir, "req-c2", codex_alt, "work", stub_transport, now_iso=now)["dispatched"])
            self.assertFalse(coord.dispatch(sdir, "req-p1", codex_rid, "probe", stub_transport, now_iso=now)["dispatched"])

            with coord._state_lock(sdir):
                st = coord._load_state(sdir)
                st["routes"][codex_alt]["account_scope"] = "acct-o-known"
                st["routes"][codex_alt]["quota_pools"] = ["pool-openai-known"]
                st["routes"][codex_alt]["observations"] = [
                    {
                        "window": "5h",
                        "remaining_pct": 90.0,
                        "observed_at": "2026-12-04T00:00:00Z",
                        "expires_at": "2026-12-04T06:00:00Z",
                        "source": "mock",
                        "reliability": "verified",
                    }
                ]
                coord._save_state(sdir, st)
            self.assertFalse(coord.dispatch(sdir, "req-c2-known", codex_alt, "work", stub_transport, now_iso=now)["dispatched"])
            self.assertEqual(len(calls), 0)

            coord.trip_circuit_breaker(sdir, "route", rid, "authentication_failed", "test", at=now)
            fail_react = coord.reactivate(sdir, rid, "authorized_check", "owner", check_fn=lambda: False, auth_token="tok-1")
            self.assertFalse(fail_react["reactivated"])
            self.assertEqual(fail_react["route"]["latched_block"], "authentication_failed")
            self.assertFalse(coord.dispatch(sdir, "req-sub1", sub_rid, "delegate", stub_transport, now_iso=now)["dispatched"])

            reuse = coord.reactivate(sdir, rid, "authorized_check", "owner", check_fn=lambda: True, auth_token="tok-1")
            self.assertFalse(reuse["reactivated"])

            ok_react = coord.reactivate(sdir, rid, "authorized_check", "owner", check_fn=lambda: True, auth_token="tok-2", clear_pool=True)
            self.assertTrue(ok_react["reactivated"])
            self.assertTrue(coord.dispatch(sdir, "req-g1", sub_rid, "delegate", stub_transport, now_iso=now)["dispatched"])

            coord.dispatch(sdir, "req-exh", rid, "work", lambda _: {"trip_reason": "quota_exhausted"}, now_iso=now)
            self.assertFalse(coord.dispatch(sdir, "req-after", rid, "work", stub_transport, now_iso=now)["dispatched"])

            def check_after_new_trip():
                coord.trip_circuit_breaker(sdir, "route", rid, "provider_unavailable", "new event", at=now)
                return True

            result = coord.reactivate(
                sdir, rid, "authorized_check", "owner", check_after_new_trip,
                auth_token="tok-3", clear_pool=True, now_iso=now,
            )
            self.assertFalse(result["reactivated"])
            self.assertEqual(result["route"]["latched_block"], "provider_unavailable")

    def test_quota_trip_and_acceptance_are_ordered(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            sdir = root / "state"
            coord.init_state(sdir, _write_seed(root))
            route = "gemini:antigravity-cli:sess-g1"
            now = "2026-12-04T02:00:00Z"
            events = []
            original_lock = coord._state_lock

            @contextlib.contextmanager
            def trip_at_lock_boundary(state_dir):
                with original_lock(state_dir):
                    yield
                if "trip" not in events and "request" in coord._load_state(state_dir)["reservations"]:
                    events.append("trip")
                    coord.trip_circuit_breaker(state_dir, "route", route, "quota_exhausted", "test", at=now)

            with patch.object(coord, "_state_lock", trip_at_lock_boundary):
                coord.dispatch(
                    sdir, "request", route, "work",
                    lambda _: events.append("accept") or {}, now_iso=now,
                )
            self.assertIn(events, [["accept", "trip"], ["trip"]])

    def test_concurrent_dispatch_reconcile_and_unbound_herdr(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            sdir = root / "state"
            coord.init_state(sdir, _write_seed(root))
            rid = "gemini:antigravity-cli:sess-g1"
            sub_rid = "gemini:antigravity-native-subagent:sess-sub1"
            now = "2026-12-04T01:00:00Z"
            calls: list[dict] = []

            self.assertFalse(
                coord.dispatch(sdir, "req-u1", rid, "work", lambda r: calls.append(r) or {}, transport_kind="herdr-0.9.5-prompt", now_iso=now)["dispatched"]
            )
            self.assertEqual(len(calls), 0)

            def nested_transport(_: dict) -> dict:
                res = coord.dispatch(sdir, "req-nested", sub_rid, "delegate", lambda r: calls.append(r) or {}, now_iso=now)
                self.assertFalse(res["dispatched"])
                self.assertIn("Concurrent dispatch denied", res["reason"])
                return {"ok": True}

            self.assertTrue(coord.dispatch(sdir, "req-outer", rid, "work", nested_transport, now_iso=now)["dispatched"])
            self.assertEqual(len(calls), 0)

            with coord._state_lock(sdir):
                st = coord._load_state(sdir)
                st["routes"][rid]["in_flight_requests"].append(
                    {"request_id": "req-dead", "pid": 999999, "action": "work", "expires_at": "2026-12-04T00:00:00Z"}
                )
                st["reservations"]["req-dead"] = {"request_id": "req-dead", "status": "reserved"}
                coord._save_state(sdir, st)

            cleared = coord.reconcile_in_flight(sdir, now_iso=now)
            self.assertEqual(cleared, ["req-dead"])
            self.assertTrue(coord.dispatch(sdir, "req-after-rec", rid, "work", lambda r: {"ok": True}, now_iso=now)["dispatched"])

    def test_checkpoint_task_review_and_git_integration_states(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            sdir = base / "state"
            coord.init_state(sdir, _write_seed(base), spec_sha256="spec1")

            repo = base / "repo"
            repo.mkdir()
            subprocess.run(["git", "init", "-b", "main", str(repo)], capture_output=True, check=True)
            subprocess.run(["git", "-C", str(repo), "config", "user.email", "t@example.com"], check=True)
            subprocess.run(["git", "-C", str(repo), "config", "user.name", "Test"], check=True)
            (repo / "f.txt").write_text("base\n", encoding="utf-8")
            subprocess.run(["git", "-C", str(repo), "add", "f.txt"], check=True)
            subprocess.run(["git", "-C", str(repo), "commit", "-m", "base"], capture_output=True, check=True)
            base_sha = subprocess.run(["git", "-C", str(repo), "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()

            wt_dir = base / "wt-agy"
            subprocess.run(["git", "-C", str(repo), "worktree", "add", "-b", "agy", str(wt_dir)], capture_output=True, check=True)
            (wt_dir / "f.txt").write_text("updated\n", encoding="utf-8")
            subprocess.run(["git", "-C", str(wt_dir), "add", "f.txt"], check=True)
            subprocess.run(["git", "-C", str(wt_dir), "commit", "-m", "cand"], capture_output=True, check=True)
            cand_sha = subprocess.run(["git", "-C", str(wt_dir), "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()

            coord.claim_task(sdir, "t-1", "Codex", "spec1", base_sha, "test task")
            with self.assertRaises(RuntimeError):
                coord.claim_task(sdir, "t-1", "Gemini", "spec1", base_sha, "hijack")

            cp_path = coord.write_checkpoint(sdir, _cp_payload("t-1", str(wt_dir), base_sha, cand_sha))
            transferred = coord.transfer_task(sdir, "t-1", "Gemini", cp_path)
            self.assertEqual(transferred["owner"], "Gemini")

            with self.assertRaises(RuntimeError):
                coord.integrate_candidate(sdir, repo, cand_sha, "Gemini", "t-1")
            bypass = subprocess.run(
                [sys.executable, "-B", str(ROOT / "tools/coord.py"), "--state-dir", str(sdir),
                 "integrate-candidate", "--repo", str(repo), "--candidate", cand_sha,
                 "--owner", "Gemini", "--task", "t-1", "--no-require-review"],
                capture_output=True,
            )
            self.assertNotEqual(bypass.returncode, 0)
            with self.assertRaises(RuntimeError):
                coord.record_review(sdir, "t-1", cand_sha, "Gemini", "approved")

            coord.record_review(sdir, "t-1", cand_sha, "Codex", "approved")
            coord.record_review(sdir, "t-1", cand_sha, "Codex", "blocked")
            with self.assertRaises(RuntimeError):
                coord.integrate_candidate(sdir, repo, cand_sha, "Gemini", "t-1")
            coord.record_review(sdir, "t-1", cand_sha, "Codex", "approved")

            (repo / "dirty.txt").write_text("user work\n", encoding="utf-8")
            with self.assertRaises(RuntimeError):
                coord.integrate_candidate(sdir, repo, cand_sha, "Gemini", "t-1")
            (repo / "dirty.txt").unlink()

            res = coord.integrate_candidate(sdir, repo, cand_sha, "Gemini", "t-1")
            self.assertTrue(res["integrated"])
            self.assertFalse(res["already_integrated"])

            res2 = coord.integrate_candidate(sdir, repo, cand_sha, "Gemini", "t-1")
            self.assertTrue(res2["integrated"])
            self.assertTrue(res2["already_integrated"])

    def test_conflicting_merge_aborts_safely(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            sdir = base / "state"
            coord.init_state(sdir, _write_seed(base), spec_sha256="spec1")
            repo = base / "repo"
            repo.mkdir()
            subprocess.run(["git", "init", "-b", "main", str(repo)], capture_output=True, check=True)
            subprocess.run(["git", "-C", str(repo), "config", "user.email", "t@example.com"], check=True)
            subprocess.run(["git", "-C", str(repo), "config", "user.name", "Test"], check=True)
            (repo / "f.txt").write_text("line1\n", encoding="utf-8")
            subprocess.run(["git", "-C", str(repo), "add", "f.txt"], check=True)
            subprocess.run(["git", "-C", str(repo), "commit", "-m", "base"], capture_output=True, check=True)
            base_sha = subprocess.run(["git", "-C", str(repo), "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()

            wt_dir = base / "wt-agy"
            subprocess.run(["git", "-C", str(repo), "worktree", "add", "-b", "agy", str(wt_dir)], capture_output=True, check=True)
            (wt_dir / "f.txt").write_text("agy-change\n", encoding="utf-8")
            subprocess.run(["git", "-C", str(wt_dir), "add", "f.txt"], check=True)
            subprocess.run(["git", "-C", str(wt_dir), "commit", "-m", "agy"], capture_output=True, check=True)
            cand_sha = subprocess.run(["git", "-C", str(wt_dir), "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()

            (repo / "f.txt").write_text("main-conflict\n", encoding="utf-8")
            subprocess.run(["git", "-C", str(repo), "add", "f.txt"], check=True)
            subprocess.run(["git", "-C", str(repo), "commit", "-m", "main-advance"], capture_output=True, check=True)

            coord.claim_task(sdir, "t-conf", "Gemini", "spec1", base_sha, "conflict")
            coord.record_review(sdir, "t-conf", cand_sha, "Codex", "approved")
            with self.assertRaises(RuntimeError):
                coord.integrate_candidate(sdir, repo, cand_sha, "Gemini", "t-conf", no_ff=False)
            with self.assertRaises(RuntimeError):
                coord.integrate_candidate(sdir, repo, cand_sha, "Gemini", "t-conf", no_ff=True)
            self.assertEqual(subprocess.run(["git", "-C", str(repo), "status", "--porcelain"], capture_output=True, text=True, check=True).stdout.strip(), "")
            self.assertFalse((repo / ".git" / "MERGE_HEAD").exists())


if __name__ == "__main__":
    unittest.main()
