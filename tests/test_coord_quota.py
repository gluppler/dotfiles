#!/usr/bin/env python3
"""Unit tests for quota circuit breaker, checkpoints, task claims, and main integration."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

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
                "quota_pools": ["pool-gemini"],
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
                "account_scope": "acct-o",
                "model": "gpt-5",
                "quota_pools": ["pool-openai"],
                "native_pool": None,
                "session": "sess-c1",
                "activity": "paused",
                "availability": "quota_exhausted",
                "observations": [],
                "reported_reset_local": "2026-12-04 01:00",
            },
        ],
    }
    seed_path = path / "seed.json"
    seed_path.write_text(json.dumps(seed), encoding="utf-8")
    return seed_path


class CoordQuotaTests(unittest.TestCase):
    def test_thresholds_multi_window_and_reserve_crossing(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            sdir = root / "state"
            seed = _write_seed(root)
            coord.init_state(sdir, seed, spec_sha256="abc")
            rid = "gemini:antigravity-cli:sess-g1"
            now = "2026-12-04T01:00:00Z"

            ev = coord.evaluate_route(sdir, rid, "work", now_iso=now)
            self.assertTrue(ev["allowed"])
            self.assertEqual(ev["effective_remaining_pct"], 40.0)

            coord.record_observation(sdir, rid, "5h", 10.0, "2026-12-04T00:00:00Z", "2026-12-04T06:00:00Z", "mock")
            self.assertFalse(coord.evaluate_route(sdir, rid, "work", now_iso=now)["allowed"])
            self.assertTrue(coord.evaluate_route(sdir, rid, "small_safe", now_iso=now)["allowed"])
            self.assertEqual(coord.evaluate_route(sdir, rid, "small_safe", now_iso=now)["state"], "draining")

            self.assertFalse(coord.evaluate_route(sdir, rid, "small_safe", estimated_cost_pct=5.0, now_iso=now)["allowed"])
            self.assertTrue(coord.evaluate_route(sdir, rid, "checkpoint", estimated_cost_pct=5.0, now_iso=now)["allowed"])

            coord.record_observation(sdir, rid, "5h", 5.0, "2026-12-04T00:00:00Z", "2026-12-04T06:00:00Z", "mock")
            self.assertFalse(coord.evaluate_route(sdir, rid, "small_safe", now_iso=now)["allowed"])
            self.assertTrue(coord.evaluate_route(sdir, rid, "checkpoint", now_iso=now)["allowed"])
            self.assertEqual(coord.evaluate_route(sdir, rid, "checkpoint", now_iso=now)["state"], "checkpointing")

    def test_missing_stale_contradictory_and_context_separation(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            sdir = root / "state"
            seed = _write_seed(root)
            coord.init_state(sdir, seed)
            rid = "gemini:antigravity-cli:sess-g1"

            stale = coord.evaluate_route(sdir, rid, "work", now_iso="2026-12-04T07:00:00Z")
            self.assertFalse(stale["allowed"])
            self.assertEqual(stale["state"], "missing_or_stale_telemetry")

            coord.set_context_state(sdir, rid, True)
            ctx = coord.evaluate_route(sdir, rid, "work", now_iso="2026-12-04T01:00:00Z")
            self.assertFalse(ctx["allowed"])
            self.assertEqual(ctx["state"], "context_exhausted")
            self.assertTrue(coord.evaluate_route(sdir, rid, "checkpoint", now_iso="2026-12-04T01:00:00Z")["allowed"])

    def test_trip_shared_pool_zero_sends_and_reactivation(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            sdir = root / "state"
            seed = _write_seed(root)
            coord.init_state(sdir, seed)
            rid = "gemini:antigravity-cli:sess-g1"
            sub_rid = "gemini:antigravity-native-subagent:sess-sub1"
            codex_rid = "codex:codex-cli:sess-c1"
            now = "2026-12-04T02:00:00Z"

            calls: list[dict] = []

            def stub_transport(req: dict) -> dict:
                calls.append(req)
                return {"ok": True}

            res_codex = coord.dispatch(sdir, "req-1", codex_rid, "work", stub_transport, now_iso=now)
            self.assertFalse(res_codex["dispatched"])
            self.assertEqual(len(calls), 0)

            res_probe = coord.dispatch(sdir, "req-2", codex_rid, "probe", stub_transport, now_iso=now)
            self.assertFalse(res_probe["dispatched"])
            self.assertEqual(len(calls), 0)

            coord.trip_circuit_breaker(sdir, "route", rid, "authentication_failed", "test", at=now)
            self.assertFalse(coord.dispatch(sdir, "req-3", rid, "work", stub_transport, now_iso=now)["dispatched"])
            self.assertFalse(coord.dispatch(sdir, "req-4", sub_rid, "delegate", stub_transport, now_iso=now)["dispatched"])
            self.assertEqual(len(calls), 0)

            fail_react = coord.reactivate(sdir, codex_rid, "authorized_check", "owner", check_fn=lambda: False)
            self.assertFalse(fail_react["reactivated"])
            self.assertFalse(coord.dispatch(sdir, "req-5", codex_rid, "work", stub_transport, now_iso=now)["dispatched"])
            self.assertEqual(len(calls), 0)

            ok_react = coord.reactivate(sdir, rid, "human_explicit", "owner")
            self.assertTrue(ok_react["reactivated"])
            coord.reactivate(sdir, sub_rid, "trusted_recovery_event", "usage-feed")
            ok_disp = coord.dispatch(sdir, "req-6", rid, "work", stub_transport, expected_session="sess-g1", now_iso=now)
            self.assertTrue(ok_disp["dispatched"])
            self.assertEqual(len(calls), 1)

            dup = coord.dispatch(sdir, "req-6", rid, "work", stub_transport, expected_session="sess-g1", now_iso=now)
            self.assertFalse(dup["dispatched"])
            self.assertEqual(len(calls), 1)

    def test_unbound_herdr_transport_and_session_mismatch_and_ambiguous_send(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            sdir = root / "state"
            seed = _write_seed(root)
            coord.init_state(sdir, seed)
            rid = "gemini:antigravity-cli:sess-g1"
            now = "2026-12-04T01:00:00Z"
            calls: list[dict] = []

            def ok_transport(req: dict) -> dict:
                calls.append(req)
                return {"ok": True}

            unbound = coord.dispatch(
                sdir, "req-u1", rid, "work", ok_transport, transport_kind="herdr-0.9.5-prompt", now_iso=now
            )
            self.assertFalse(unbound["dispatched"])
            self.assertEqual(len(calls), 0)

            mismatch = coord.dispatch(
                sdir, "req-m1", rid, "work", ok_transport, expected_session="wrong-sess", now_iso=now
            )
            self.assertFalse(mismatch["dispatched"])
            self.assertEqual(len(calls), 0)

            def failing_transport(_: dict) -> dict:
                raise TimeoutError("ambiguous")

            unc = coord.dispatch(sdir, "req-a1", rid, "work", failing_transport, now_iso=now)
            self.assertFalse(unc["dispatched"])
            self.assertEqual(unc["status"], "uncertain")
            replay = coord.dispatch(sdir, "req-a1", rid, "work", ok_transport, now_iso=now)
            self.assertFalse(replay["dispatched"])
            self.assertEqual(len(calls), 0)

    def test_checkpoint_task_transfer_and_git_integration(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            sdir = base / "state"
            seed = _write_seed(base)
            coord.init_state(sdir, seed, spec_sha256="spec1")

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
            cp_path = coord.write_checkpoint(
                sdir,
                {
                    "agent_identity": "Codex",
                    "harness": "Codex CLI",
                    "model": "gpt-5",
                    "reasoning_effort": "high",
                    "quota_scope": "pool-openai",
                    "last_remaining_pct": 4.0,
                    "telemetry_timestamp": "2026-12-04T00:00:00Z",
                    "shutdown_reason": "5% reserve",
                    "task_id": "t-1",
                    "worktree": str(wt_dir),
                    "branch": "agy",
                    "baseline_sha": base_sha,
                    "candidate_sha": cand_sha,
                    "modified_files": ["f.txt"],
                    "completed_requirements": ["edit"],
                    "pending_requirements": ["integrate"],
                    "passed_validation": [],
                    "failed_validation": [],
                    "pending_validation": [],
                    "pending_reviews": [],
                    "next_actions": ["integrate"],
                    "task_ownership_status": "transferred",
                    "integration_ownership_status": "unclaimed",
                },
            )
            transferred = coord.transfer_task(sdir, "t-1", "Gemini", cp_path)
            self.assertEqual(transferred["owner"], "Gemini")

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


if __name__ == "__main__":
    unittest.main()
