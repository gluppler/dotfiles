#!/usr/bin/env python3
"""Unit tests for quota circuit breaker, checkpoints, task claims, and main integration."""

from __future__ import annotations

import contextlib
from hashlib import sha256
import json
import os
import shutil
import signal
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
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


def _write_constitution(repo: Path, body: str = "Initial policy\n") -> str:
    path = repo / "docs" / "CONSTITUTION.md"
    path.parent.mkdir(exist_ok=True)
    path.write_text(body)
    return sha256(path.read_bytes()).hexdigest()


class CoordQuotaTests(unittest.TestCase):
    def test_codex_wake_checkpoint_records_current_quota_generation(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            state_dir = Path(td)
            route_id = "codex:current-codex-session"
            route = {
                "route_id": route_id, "latched_block": "quota_exhausted",
                "block_generation": "active-block",
            }
            coord._save_state(state_dir, {
                "version": 1, "routes": {route_id: route}, "checkpoints": {}, "tasks": {},
            })
            payload = _cp_payload("test-task", str(state_dir), "1" * 40, "2" * 40)
            payload["quota_scope"] = route_id
            thread_id = "1f0b2723-09dd-4f03-abee-ce7ae8a170b7"
            with patch.dict("os.environ", {"CODEX_THREAD_ID": thread_id}):
                path = coord.write_checkpoint(state_dir, payload)
            checkpoint = json.loads(path.read_text())
            self.assertEqual(checkpoint["wake_thread"], thread_id)
            self.assertEqual(checkpoint["wake_block_generation"], "active-block")

    def test_same_route_dispute_blocks_dispatch_until_newer_sample(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            state = root / "state"
            coord.init_state(state, _write_seed(root))
            route = "gemini:antigravity-cli:sess-g1"
            when = "2026-12-04T01:00:00Z"
            expires = "2026-12-04T05:00:00Z"
            coord.record_observation(state, route, "5h", 5, when, expires, "mock-a")
            coord.record_observation(state, route, "5h", 80, when, expires, "mock-b")

            calls = []
            result = coord.dispatch(state, "disputed", route, "work", calls.append, now_iso=when)
            self.assertEqual(calls, [])
            self.assertEqual(result["decision"]["state"], "contradictory_telemetry")

            later = "2026-12-04T02:00:00Z"
            coord.record_observation(state, route, "5h", 70, later, expires, "mock-c")
            result = coord.evaluate_route(state, route, "work", now_iso=later)
            self.assertTrue(result["allowed"])
            self.assertEqual(result["effective_remaining_pct"], 70)

    def test_expired_latest_shared_window_cannot_use_older_sample_or_weekly(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            state = root / "state"
            coord.init_state(state, _write_seed(root))
            route = "gemini:antigravity-cli:sess-g1"
            sibling = "gemini:antigravity-native-subagent:sess-sub1"
            when = "2026-12-04T01:00:00Z"
            expires = "2026-12-04T02:00:00Z"
            coord.record_observation(state, sibling, "5h", 5, when, expires, "mock")

            for route_id in (route, sibling):
                with self.subTest(route=route_id):
                    calls = []
                    result = coord.dispatch(state, route_id, route_id, "work", calls.append, now_iso=expires)
                    self.assertEqual(calls, [])
                    self.assertEqual(result["decision"]["state"], "missing_or_stale_telemetry")

    def test_replayed_shared_observation_preserves_reserved_quota(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            state = root / "state"
            coord.init_state(state, _write_seed(root))
            route = "gemini:antigravity-cli:sess-g1"
            sibling = "gemini:antigravity-native-subagent:sess-sub1"
            when = "2026-12-04T01:00:00Z"
            expires = "2026-12-04T05:00:00Z"
            coord.record_observation(state, route, "5h", 10, when, expires, "mock")
            result = coord.dispatch(
                state, "reserved", route, "small_safe", lambda _: {}, estimated_cost_pct=4.5, now_iso=when,
            )
            self.assertTrue(result["dispatched"])

            for source in (route, sibling):
                with self.subTest(source=source):
                    coord.record_observation(state, source, "5h", 10, when, expires, "mock")
                    result = coord.evaluate_route(state, route, "small_safe", estimated_cost_pct=1, now_iso=when)
                    self.assertFalse(result["allowed"])
                    self.assertEqual(result["effective_remaining_pct"], 5.5)

    def test_status_keeps_checkpoint_paths_for_each_of_a_peers_tasks(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            codex = root / "codex"
            other = root / "agy"
            codex.mkdir()
            git = ["git", "-C", str(codex)]
            subprocess.run([*git, "init", "-q", "-b", "main"], check=True)
            subprocess.run(
                [*git, "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                 "commit", "-q", "--allow-empty", "-m", "Fixture baseline"],
                check=True,
            )
            subprocess.run([*git, "worktree", "add", "-q", "-b", "review", str(other)], check=True)
            state = coord.default_state_dir(codex)
            coord.init_state(state, _write_seed(root), spec_sha256="spec")
            paths = {}
            for task, candidate in (("quickshell", "b" * 40), ("key-map", "c" * 40)):
                coord.claim_task(state, task, "Codex", "spec", "a" * 40, "fixture")
                payload = _cp_payload(task, str(codex), "a" * 40, candidate)
                payload["pending_reviews"] = [f"{task} independent review"]
                paths[task] = coord.write_checkpoint(state, payload)

            raw = subprocess.check_output(
                [sys.executable, "-B", str(ROOT / "tools/coord.py"), "status"],
                cwd=other, text=True,
            )
            ledger = json.loads(raw)
            for task, expected in paths.items():
                checkpoint = Path(ledger["tasks"][task]["checkpoint_path"])
                self.assertTrue(checkpoint.is_absolute())
                self.assertEqual(checkpoint, expected)
                self.assertEqual(json.loads(checkpoint.read_text())["pending_reviews"], [f"{task} independent review"])
            self.assertEqual(ledger["checkpoints"]["codex"]["path"], str(paths["key-map"]))
            relative = Path("..") / paths["quickshell"].relative_to(root.resolve())
            raw = subprocess.check_output(
                [sys.executable, "-B", str(ROOT / "tools/coord.py"), "transfer-task",
                 "--task", "quickshell", "--new-owner", "Gemini", "--checkpoint", str(relative)],
                cwd=other, text=True,
            )
            transferred = json.loads(raw)
            self.assertNotIn("checkpoint_path", transferred)
            self.assertEqual(transferred["transferred_from_checkpoint"], str(paths["quickshell"]))

    def test_delayed_previous_owner_checkpoint_keeps_current_candidate(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            state = root / "state"
            coord.init_state(state, _write_seed(root), spec_sha256="spec")
            baseline, old_candidate, new_candidate = "a" * 40, "b" * 40, "c" * 40
            coord.claim_task(state, "t", "Codex", "spec", baseline, "fixture")
            old_payload = _cp_payload("t", str(root), baseline, old_candidate)
            old = coord.write_checkpoint(state, old_payload)
            transferred = coord.transfer_task(state, "t", "Claude", old)
            self.assertNotIn("checkpoint_path", transferred)
            self.assertEqual(transferred["transferred_from_checkpoint"], str(old))
            new_payload = dict(
                old_payload, agent_identity="Claude", claim_id=transferred["claim_id"], candidate_sha=new_candidate,
            )
            current = coord.write_checkpoint(state, new_payload)

            delayed = coord.write_checkpoint(state, old_payload)
            self.assertTrue(delayed.is_file())
            ledger = coord._load_state(state)
            self.assertEqual(ledger["tasks"]["t"]["candidate_sha"], new_candidate)
            self.assertEqual(ledger["tasks"]["t"]["checkpoint_path"], str(current))
            self.assertEqual(ledger["checkpoints"]["codex"]["path"], str(old))
            with self.assertRaisesRegex(RuntimeError, "does not match the current claim"):
                coord.transfer_task(state, "t", "Gemini", delayed)

    def test_delayed_checkpoint_after_task_returns_to_same_owner(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            state = root / "state"
            coord.init_state(state, _write_seed(root), spec_sha256="spec")
            baseline, old_candidate, new_candidate = "a" * 40, "b" * 40, "c" * 40
            coord.claim_task(state, "t", "Codex", "spec", baseline, "fixture")
            old_payload = _cp_payload("t", str(root), baseline, old_candidate)
            old = coord.write_checkpoint(state, old_payload)
            transferred = coord.transfer_task(state, "t", "Claude", old)
            intermediate = coord.write_checkpoint(state, dict(
                old_payload, agent_identity="Claude", claim_id=transferred.get("claim_id"),
            ))
            returned = coord.transfer_task(state, "t", "Codex", intermediate)
            latest = coord.write_checkpoint(state, dict(
                old_payload, claim_id=returned.get("claim_id"), candidate_sha=new_candidate,
            ))

            delayed = coord.write_checkpoint(state, old_payload)
            self.assertTrue(delayed.is_file())
            ledger = coord._load_state(state)
            self.assertEqual(ledger["tasks"]["t"]["candidate_sha"], new_candidate)
            self.assertEqual(ledger["tasks"]["t"]["checkpoint_path"], str(latest))
            self.assertEqual(ledger["checkpoints"]["codex"]["path"], str(latest))

    def test_integrate_rejects_claim_on_superseded_main_constitution(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            repo = root / "repo"
            repo.mkdir()
            state = root / "state"

            def git(*args):
                return subprocess.check_output(["git", "-C", str(repo), *args], text=True).strip()

            git("init", "-b", "main")
            git("config", "user.email", "fixture@example.invalid")
            git("config", "user.name", "Fixture")
            original_spec = _write_constitution(repo)
            git("add", "docs/CONSTITUTION.md")
            git("commit", "-m", "Initial policy")
            coord.init_state(state, _write_seed(root), spec_sha256=original_spec)
            coord.claim_task(state, "t", "Codex", original_spec, git("rev-parse", "HEAD"), "fixture")

            _write_constitution(repo, "Revised policy\n")
            git("commit", "-am", "Revise constitution")
            revised_head = git("rev-parse", "HEAD")
            git("switch", "-c", "candidate")
            git("commit", "--allow-empty", "-m", "Reviewed fixture candidate")
            candidate = git("rev-parse", "HEAD")
            git("switch", "main")
            report = root / "review.md"
            report.write_text(f"Reviewed {candidate}\n", encoding="utf-8")
            coord.record_review(state, "t", candidate, "Claude", "approved", str(report))

            for expected in (None, original_spec):
                with self.subTest(expected=expected):
                    with self.assertRaisesRegex(RuntimeError, "Specification SHA-256 mismatch"):
                        coord.integrate_candidate(state, repo, candidate, "Codex", "t", expect_spec_sha256=expected)
            self.assertEqual(git("rev-parse", "HEAD"), revised_head)
            self.assertIsNone(coord._load_state(state)["integration_lock"])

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

    def test_owner_allows_all_available_models_until_the_weekly_reset(self) -> None:
        reset = "2026-12-13T15:18:55Z"
        before = "2026-12-13T15:18:54Z"
        evaluate = coord._evaluate_in_state
        for route_id in ("codex:current-codex-session", "claude:claude-code", "gemini:antigravity-cli:sess-g1"):
            with self.subTest(route=route_id):
                observation = dict(window="primary", reliability="verified_local",
                                   observed_at="2026-12-13T15:00:00Z",
                                   expires_at="2026-12-13T15:30:00Z", remaining_pct=2.0)
                route = dict(route_id=route_id, availability="available", native_pool="mock",
                             observations=[observation])
                state = {"routes": {route_id: route}, "reservations": {}}
                for action in ("work", "review", "delegate"):
                    self.assertTrue(evaluate(state, route_id, action, 2.0, before)["allowed"], action)
                    self.assertFalse(evaluate(state, route_id, action, 2.1, before)["allowed"], action)
                    self.assertFalse(evaluate(state, route_id, action, 0.1, reset)["allowed"], action)
                self.assertFalse(evaluate(state, route_id, "probe", 0.0, before)["allowed"])
                route["native_pool"] = None
                self.assertEqual(evaluate(state, route_id, "delegate", 0.1, before)["state"], "unverified_pool")
                route["availability"] = "unknown"
                self.assertFalse(evaluate(state, route_id, "work", 0.1, before)["allowed"])
                route["availability"] = "available"
                observation["expires_at"] = before
                self.assertFalse(evaluate(state, route_id, "work", 0.1, before)["allowed"])
                observation["expires_at"] = reset
                observation["remaining_pct"] = 0.0
                self.assertEqual(evaluate(state, route_id, "work", 0.0, before)["state"], "blocked")
                observation["remaining_pct"] = 2.0
                route["latched_block"] = "quota_exhausted"
                self.assertEqual(evaluate(state, route_id, "work", 0.1, before)["state"], "blocked")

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

    def test_verified_recovery_supersedes_older_unconfirmed_sibling_quota_block(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            state = root / "state"
            coord.init_state(state, _write_seed(root))
            route = "codex:codex-alt:sess-c2"
            sibling = "codex:codex-cli:sess-c1"
            recovered = "2026-12-04T02:00:00Z"
            expiry = "2026-12-04T02:05:00Z"
            coord.trip_circuit_breaker(state, "route", sibling, "quota_exhausted", "owner",
                                      at="2026-12-04T01:00:00Z")

            def verify():
                coord.record_observation(state, route, "weekly", 100, recovered, expiry, "provider")
                return True

            coord.reactivate(state, route, "authorized_check", "owner", check_fn=verify,
                             auth_token="one-shot", now_iso=recovered)
            self.assertTrue(coord.evaluate_route(state, route, "work", now_iso=recovered)["allowed"])
            self.assertFalse(coord.evaluate_route(state, sibling, "work", now_iso=recovered)["allowed"])

            def unexpected_request(_):
                self.fail("Expired recovery telemetry must not issue a provider request")

            denied = coord.dispatch(state, "expired-recovery", route, "work", unexpected_request, now_iso=expiry)
            self.assertFalse(denied["dispatched"])
            self.assertEqual(denied["decision"]["state"], "missing_or_stale_telemetry")
            self.assertTrue(coord.evaluate_route(state, route, "checkpoint", now_iso=expiry)["allowed"])

            later = "2026-12-04T02:07:00Z"
            coord.record_observation(state, route, "weekly", 95, later, "2026-12-04T02:12:00Z", "passive notification")
            self.assertTrue(coord.evaluate_route(state, route, "work", now_iso=later)["allowed"])
            self.assertFalse(coord.evaluate_route(state, sibling, "work", now_iso=later)["allowed"])

            with coord._state_lock(state):
                saved = coord._load_state(state)
                for rid in (route, sibling):
                    saved["routes"][rid]["quota_pools"] = ["confirmed-shared"]
                coord._save_state(state, saved)
            self.assertEqual(coord.evaluate_route(state, route, "work", now_iso=later)["state"], "blocked")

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

    def test_passive_sample_during_dispatch_wait_or_acceptance_keeps_charge(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            sdir = root / "state"
            coord.init_state(sdir, _write_seed(root))
            route = "gemini:antigravity-cli:sess-g1"
            expiry = "2026-12-04T03:00:00Z"
            coord.record_observation(sdir, route, "5h", 15, "2026-12-04T02:00:00Z", expiry, "test")
            at = "2026-12-04T02:00:01Z"
            original_lock = coord._state_lock

            @contextlib.contextmanager
            def delayed_lock(state_dir):
                nonlocal at
                at = "2026-12-04T02:00:03Z"
                with original_lock(state_dir):
                    yield

            def accept(_):
                nonlocal at
                at = "2026-12-04T02:00:05Z"
                return {}

            with patch.object(coord, "_now_iso", side_effect=lambda: at), patch.object(coord, "_state_lock", delayed_lock):
                self.assertTrue(coord.dispatch(sdir, "debit", route, "small_safe", accept, estimated_cost_pct=6)["dispatched"])

            later = "2026-12-04T02:00:06Z"
            for observed in ("2026-12-04T02:00:02Z", "2026-12-04T02:00:04Z"):
                coord.record_observation(sdir, route, "5h", 14, observed, expiry, "test")
                result = coord.evaluate_route(sdir, route, "work", now_iso=later)
                self.assertEqual(result["effective_remaining_pct"], 8)
                self.assertFalse(result["allowed"])

    def test_settlement_after_clock_rollback_keeps_charge_for_delayed_sample(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            sdir = root / "state"
            coord.init_state(sdir, _write_seed(root))
            route = "gemini:antigravity-cli:sess-g1"
            expiry = "2026-12-04T03:00:00Z"
            coord.record_observation(sdir, route, "5h", 15, "2026-12-04T02:00:00Z", expiry, "test")
            utc = "2026-12-04T02:00:01Z"
            elapsed = 100.0

            def accept(_):
                nonlocal utc, elapsed
                utc = "2026-12-04T01:59:59Z"
                elapsed += 4
                return {}

            with (patch.object(coord, "_now_iso", side_effect=lambda: utc),
                  patch.object(coord, "monotonic", side_effect=lambda: elapsed, create=True)):
                self.assertTrue(coord.dispatch(sdir, "debit", route, "small_safe", accept, estimated_cost_pct=6)["dispatched"])

            coord.record_observation(sdir, route, "5h", 14, "2026-12-04T02:00:04Z", expiry, "test")
            decision = coord.evaluate_route(sdir, route, "work", now_iso="2026-12-04T02:00:07Z")
            self.assertEqual(decision["effective_remaining_pct"], 8)
            self.assertFalse(decision["allowed"])

    def test_interrupted_acceptance_keeps_charge_until_sample_after_reconcile(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            sdir = root / "state"
            coord.init_state(sdir, _write_seed(root))
            route = "gemini:antigravity-cli:sess-g1"
            expiry = "2026-12-04T03:00:00Z"
            coord.record_observation(sdir, route, "5h", 15, "2026-12-04T02:00:00Z", expiry, "test")
            save = coord._save_state

            def interrupted_save(state_dir, snapshot):
                if snapshot["reservations"]["debit"]["status"] != "reserved":
                    raise OSError("settlement was not written")
                save(state_dir, snapshot)

            with patch.object(coord, "_save_state", interrupted_save):
                with self.assertRaisesRegex(OSError, "settlement was not written"):
                    coord.dispatch(sdir, "debit", route, "small_safe", lambda _: {}, lease_seconds=1,
                                   estimated_cost_pct=6, now_iso="2026-12-04T02:00:01Z")

            observed = "2026-12-04T02:00:02Z"
            reconcile_at = "2026-12-04T02:00:03Z"
            coord.record_observation(sdir, route, "5h", 14, observed, expiry, "test")
            before = coord.evaluate_route(sdir, route, "work", now_iso=reconcile_at)
            coord.record_observation(sdir, route, "5h", 14, "2026-12-04T02:00:04Z", expiry, "test")
            at = reconcile_at
            acquired = "2026-12-04T02:00:02Z"
            original_lock = coord._state_lock

            @contextlib.contextmanager
            def delayed_lock(state_dir):
                nonlocal at
                at = acquired
                with original_lock(state_dir):
                    yield

            with patch.object(coord, "_now_iso", side_effect=lambda: at), patch.object(coord, "_state_lock", delayed_lock):
                self.assertEqual(coord.reconcile_in_flight(sdir), ["debit"])
            after = coord.evaluate_route(sdir, route, "work", now_iso="2026-12-04T02:00:05Z")
            self.assertEqual([before["effective_remaining_pct"], after["effective_remaining_pct"]], [8, 8])
            self.assertFalse(after["allowed"])

            later = "2026-12-04T02:00:06Z"
            coord.record_observation(sdir, route, "5h", 13, later, expiry, "test")
            self.assertTrue(coord.evaluate_route(sdir, route, "work", now_iso=later)["allowed"])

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
            repo = base / "repo"
            repo.mkdir()
            subprocess.run(["git", "init", "-b", "main", str(repo)], capture_output=True, check=True)
            subprocess.run(["git", "-C", str(repo), "config", "user.email", "t@example.com"], check=True)
            subprocess.run(["git", "-C", str(repo), "config", "user.name", "Test"], check=True)
            digest = _write_constitution(repo)
            coord.init_state(sdir, _write_seed(base), spec_sha256=digest)
            (repo / "f.txt").write_text("base\n", encoding="utf-8")
            for script in (
                "tools/check_policy.py", "tools/check_size.py", "tools/check_design.py",
                "library/electronics-src/build.py", "library/notes-src/build.py",
            ):
                script_path = repo / script
                script_path.parent.mkdir(parents=True, exist_ok=True)
                script_path.write_text("")
            (repo / "tools/build_kh_mockups.py").write_text(
                'import os\n'
                'import time\n'
                'from pathlib import Path\n'
                'if marker := os.environ.get("DAILY_DRIVER_TEST_VALIDATION_PID"):\n'
                '    Path(marker).write_text(str(os.getpid()))\n'
                '    time.sleep(30)\n'
                'if not Path("unit-test-ran").is_file():\n'
                '    raise SystemExit("candidate unit test did not run")\n'
                'if Path("f.txt").read_text() == "rejected\\n":\n'
                '    raise SystemExit("candidate generator mismatch")\n'
            )
            (repo / "tests").mkdir()
            (repo / "tests/test_candidate.py").write_text(
                "from pathlib import Path\n"
                "from unittest import SkipTest, TestCase\n"
                "class SkippedTests(TestCase):\n"
                "    @classmethod\n"
                "    def setUpClass(cls):\n"
                "        raise SkipTest('fixture skips setup')\n"
                "    def test_skipped(self):\n"
                "        self.fail('skipped test ran')\n"
                "class CandidateTests(TestCase):\n"
                "    def test_candidate(self):\n"
                "        self.assertTrue(Path('f.txt').is_file())\n"
                "        Path('unit-test-ran').touch()\n"
                "    def test_skipped_subtests(self):\n"
                "        for value in (1, 2):\n"
                "            with self.subTest(value=value):\n"
                "                self.skipTest('fixture skips subtest')\n"
            )
            subprocess.run(["git", "-C", str(repo), "add", "f.txt", "docs", "tools", "library", "tests"], check=True)
            subprocess.run(["git", "-C", str(repo), "commit", "-m", "base"], capture_output=True, check=True)
            base_sha = subprocess.run(["git", "-C", str(repo), "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()

            wt_dir = base / "wt-agy"
            subprocess.run(["git", "-C", str(repo), "worktree", "add", "-b", "agy", str(wt_dir)], capture_output=True, check=True)
            (wt_dir / "f.txt").write_text("rejected\n", encoding="utf-8")
            subprocess.run(["git", "-C", str(wt_dir), "add", "f.txt"], check=True)
            subprocess.run(["git", "-C", str(wt_dir), "commit", "-m", "cand"], capture_output=True, check=True)
            cand_sha = subprocess.run(["git", "-C", str(wt_dir), "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()

            scratch = base / "validation-scratch"
            scratch.mkdir()
            leases = scratch / "leases"
            validate_cli = [sys.executable, "-B", str(ROOT / "tools/coord.py"), "--state-dir", str(sdir),
                            "validate-candidate", "--repo", str(wt_dir), "--candidate"]
            env = {**os.environ, "TMPDIR": str(scratch), "DOTFILES_SCRATCH_BASE": str(leases)}
            rejected = subprocess.run([*validate_cli, cand_sha], capture_output=True, text=True, env=env)
            self.assertNotEqual(rejected.returncode, 0)
            self.assertIn("candidate generator mismatch", rejected.stderr)
            self.assertEqual(list(leases.glob("*")), [])

            accepted = subprocess.run([*validate_cli, base_sha], capture_output=True, text=True, env=env)
            self.assertEqual(accepted.returncode, 0, accepted.stderr)
            self.assertEqual(json.loads(accepted.stdout)["candidate"], base_sha)
            self.assertEqual(list(leases.glob("*")), [])
            self.assertEqual(subprocess.check_output(["git", "-C", str(repo), "rev-parse", "HEAD"], text=True).strip(), base_sha)

            git_marker = base / "git-child"
            bin_dir = base / "git-shim"
            bin_dir.mkdir()
            git = bin_dir / "git"
            git.write_text(
                f"#!{sys.executable}\n"
                "import os, subprocess, sys\n"
                "from pathlib import Path\n"
                "if os.environ['DAILY_DRIVER_TEST_GIT_STEP'] in sys.argv[1:] and "
                "any('candidate-validation' in arg for arg in sys.argv[1:]):\n"
                "    with subprocess.Popen(['sleep', '30']) as child:\n"
                f"        Path({str(git_marker)!r}).write_text(str(child.pid))\n"
                "        child.wait()\n"
                f"os.execv({shutil.which('git')!r}, sys.argv)\n"
            )
            git.chmod(0o755)
            for step in ("checkout", "status"):
                with self.subTest(git_step=step), subprocess.Popen(
                    [*validate_cli, base_sha], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                    env={**env, "PATH": str(bin_dir) + os.pathsep + env["PATH"], "DAILY_DRIVER_TEST_GIT_STEP": step},
                ) as validation:
                    try:
                        deadline = time.monotonic() + 8
                        while time.monotonic() < deadline and not git_marker.exists() and validation.poll() is None:
                            time.sleep(0.025)
                        self.assertTrue(git_marker.exists(), f"validation never reached Git {step}")
                        validation.terminate()
                        self.assertEqual(validation.wait(timeout=5), 128 + signal.SIGTERM)
                        self.assertEqual(list(leases.glob("*")), [])
                        child_pid = git_marker.read_text()
                        state = subprocess.run(["ps", "-o", "state=", "-p", child_pid], capture_output=True, text=True).stdout.strip()
                        self.assertTrue(not state or state.startswith("Z"), f"a Git {step} descendant survived cancellation")
                    finally:
                        if validation.poll() is None:
                            validation.kill()
                        if git_marker.is_file() and git_marker.read_text().isdigit():
                            with contextlib.suppress(ProcessLookupError):
                                os.kill(int(git_marker.read_text()), signal.SIGKILL)
                        git_marker.unlink(missing_ok=True)

            marker = base / "active-validator"
            with subprocess.Popen(
                [*validate_cli, base_sha], env={**env, "DAILY_DRIVER_TEST_VALIDATION_PID": str(marker)},
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            ) as validation:
                try:
                    deadline = time.monotonic() + 8
                    while time.monotonic() < deadline and not marker.exists() and validation.poll() is None:
                        time.sleep(0.025)
                    self.assertTrue(marker.exists(), "validation never reached the build gate")
                    active_leases = list(leases.glob("*/lease.json"))
                    self.assertEqual(len(active_leases), 1, "every live validation checkout needs a scratch lease")
                    self.assertEqual(json.loads(active_leases[0].read_text())["owner"], "coord")
                    validation.terminate()
                    self.assertEqual(validation.wait(timeout=5), 128 + signal.SIGTERM)
                    self.assertEqual(list(leases.glob("*")), [])
                    with self.assertRaises(ProcessLookupError):
                        os.kill(int(marker.read_text()), 0)
                    marker.unlink()
                finally:
                    if validation.poll() is None:
                        validation.kill()
                    if marker.is_file() and marker.read_text().isdigit():
                        with contextlib.suppress(ProcessLookupError):
                            os.kill(int(marker.read_text()), signal.SIGKILL)

            coord.claim_task(sdir, "t-1", "Codex", digest, base_sha, "test task")
            with self.assertRaises(RuntimeError):
                coord.claim_task(sdir, "t-1", "Gemini", digest, base_sha, "hijack")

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
            report = base / "review.md"
            with self.assertRaisesRegex(RuntimeError, "review report"):
                coord.record_review(sdir, "t-1", cand_sha, "Codex", "approved")
            with self.assertRaisesRegex(RuntimeError, "review report"):
                coord.record_review(sdir, "t-1", cand_sha, "Codex", "approved", "Goldfish approved")
            report.write_text(f"Reviewed {base_sha}\n", encoding="utf-8")
            with self.assertRaisesRegex(RuntimeError, "exact candidate"):
                coord.record_review(sdir, "t-1", cand_sha, "Codex", "approved", str(report))

            accepted_text = f"Reviewed {cand_sha}\n"
            report.write_text(accepted_text, encoding="utf-8")
            with self.assertRaisesRegex(RuntimeError, "Self-approval"):
                coord.record_review(sdir, "t-1", cand_sha, " gemini ", "approved", str(report))
            coord.record_review(sdir, "t-1", cand_sha, "Codex", "approved", str(report))
            coord.record_review(sdir, "t-1", cand_sha, "Codex", "blocked")
            with self.assertRaises(RuntimeError):
                coord.integrate_candidate(sdir, repo, cand_sha, "Gemini", "t-1")
            approval = coord.record_review(sdir, "t-1", cand_sha, "Codex", "approved", str(report))
            self.assertEqual(approval["review_report_sha256"], sha256(accepted_text.encode()).hexdigest())

            legacy = coord._load_state(sdir)
            legacy["tasks"]["t-1"].pop("review_report_sha256")
            coord._save_state(sdir, legacy)
            with self.assertRaisesRegex(RuntimeError, "review report"):
                coord.integrate_candidate(sdir, repo, cand_sha, "Gemini", "t-1")
            coord.record_review(sdir, "t-1", cand_sha, "Codex", "approved", str(report))

            report.write_text(accepted_text + "Changed after approval\n", encoding="utf-8")
            with self.assertRaisesRegex(RuntimeError, "review report changed"):
                coord.integrate_candidate(sdir, repo, cand_sha, "Gemini", "t-1")
            report.unlink()
            with self.assertRaisesRegex(RuntimeError, "review report"):
                coord.integrate_candidate(sdir, repo, cand_sha, "Gemini", "t-1")
            report.write_text(accepted_text, encoding="utf-8")

            (repo / "dirty.txt").write_text("user work\n", encoding="utf-8")
            with self.assertRaises(RuntimeError):
                coord.integrate_candidate(sdir, repo, cand_sha, "Gemini", "t-1")
            (repo / "dirty.txt").unlink()

            (wt_dir / "f.txt").write_text("updated\n", encoding="utf-8")
            with self.assertRaisesRegex(RuntimeError, "candidate generator mismatch"):
                coord.integrate_candidate(sdir, repo, cand_sha, "Gemini", "t-1")
            self.assertEqual(subprocess.check_output(["git", "-C", str(repo), "rev-parse", "HEAD"], text=True).strip(), base_sha)
            state = json.loads((sdir / "state.json").read_text())
            self.assertIsNone(state["integration_lock"])
            self.assertNotEqual(state["tasks"]["t-1"]["status"], "integrated")

            (wt_dir / "dev").mkdir()
            subprocess.run(["git", "-C", str(wt_dir), "mv", "tests", "dev/tests"], check=True)
            subprocess.run(["git", "-C", str(wt_dir), "commit", "-am", "fix generator and move tests"], capture_output=True, check=True)
            cand_sha = subprocess.check_output(["git", "-C", str(wt_dir), "rev-parse", "HEAD"], text=True).strip()
            accepted_text = f"Reviewed {cand_sha}\n"
            report.write_text(accepted_text, encoding="utf-8")
            coord.record_review(sdir, "t-1", cand_sha, "Codex", "approved", str(report))
            (wt_dir / "f.txt").write_text("rejected\n", encoding="utf-8")

            validate = coord._validate_integration_tree

            def edit_report(*args):
                checks = validate(*args)
                report.write_text(accepted_text + "Revoked during validation\n", encoding="utf-8")
                return checks

            with patch.object(coord, "_validate_integration_tree", side_effect=edit_report):
                with self.assertRaisesRegex(RuntimeError, "review report changed"):
                    coord.integrate_candidate(sdir, repo, cand_sha, "Gemini", "t-1")
            self.assertEqual((repo / "f.txt").read_text(), "base\n")
            report.write_text(accepted_text, encoding="utf-8")

            def revoke_review(*args):
                checks = validate(*args)
                coord.record_review(sdir, "t-1", cand_sha, "Codex", "blocked")
                return checks

            with patch.object(coord, "_validate_integration_tree", side_effect=revoke_review):
                with self.assertRaisesRegex(RuntimeError, "Task or specification changed during candidate validation"):
                    coord.integrate_candidate(sdir, repo, cand_sha, "Gemini", "t-1")
            self.assertEqual((repo / "f.txt").read_text(), "base\n")
            coord.record_review(sdir, "t-1", cand_sha, "Codex", "approved", str(report))

            integration_route = "claude:claude-code:sess-cl1"
            with self.assertRaisesRegex(RuntimeError, "integration route"):
                coord.integrate_candidate(sdir, repo, cand_sha, "Claude", "t-1")
            with self.assertRaisesRegex(RuntimeError, "does not belong"):
                coord.integrate_candidate(
                    sdir, repo, cand_sha, "Codex", "t-1", integration_route=integration_route,
                )
            with self.assertRaisesRegex(RuntimeError, "No fresh trusted telemetry"):
                coord.integrate_candidate(
                    sdir, repo, cand_sha, "Claude", "t-1", integration_route=integration_route,
                )
            with patch.object(coord, "_now_iso", return_value="2026-12-04T01:00:00Z"):
                coord.record_observation(
                    sdir, integration_route, "weekly", 60, "2026-12-04T00:59:00Z",
                    "2026-12-04T01:30:00Z", "fixture", reliability="verified",
                )

                def exhaust_context(*args):
                    checks = validate(*args)
                    coord.set_context_state(sdir, integration_route, True)
                    return checks

                with patch.object(coord, "_validate_integration_tree", side_effect=exhaust_context):
                    with self.assertRaisesRegex(RuntimeError, "Context exhausted"):
                        coord.integrate_candidate(
                            sdir, repo, cand_sha, "Claude", "t-1", integration_route=integration_route,
                        )
                self.assertEqual((repo / "f.txt").read_text(), "base\n")
                self.assertIsNone(coord._load_state(sdir)["integration_lock"])
                coord.set_context_state(sdir, integration_route, False)
                res = coord.integrate_candidate(
                    sdir, repo, cand_sha, "Claude", "t-1", integration_route=integration_route,
                )
            self.assertTrue(res["integrated"])
            self.assertFalse(res["already_integrated"])
            self.assertEqual((repo / "f.txt").read_text(), "updated\n")
            self.assertEqual((wt_dir / "f.txt").read_text(), "rejected\n")
            state = json.loads((sdir / "state.json").read_text())
            self.assertEqual(state["tasks"]["t-1"]["owner"], "Gemini")
            self.assertEqual(state["tasks"]["t-1"]["integration_owner"], "Claude")
            self.assertIsNone(state["integration_lock"])
            self.assertIn(["tools/check_design.py"], state["tasks"]["t-1"]["integration_checks"])

            subprocess.run(
                ["git", "-C", str(repo), "commit", "--allow-empty", "-m", "unrelated main advance"],
                capture_output=True, check=True,
            )
            newer_main = subprocess.check_output(["git", "-C", str(repo), "rev-parse", "HEAD"], text=True).strip()
            res2 = coord.integrate_candidate(sdir, repo, cand_sha, "Gemini", "t-1")
            self.assertTrue(res2["integrated"])
            self.assertTrue(res2["already_integrated"])
            self.assertEqual(res2["main_head"], newer_main)
            self.assertEqual(res2["integration_commit"], cand_sha)
            state = json.loads((sdir / "state.json").read_text())
            self.assertEqual(state["tasks"]["t-1"]["integration_commit"], cand_sha)

            coord.claim_task(sdir, "t-historical", "Gemini", digest, base_sha, "record an earlier landing")
            coord.record_review(sdir, "t-historical", cand_sha, "Codex", "approved", str(report))
            recovered = coord.integrate_candidate(sdir, repo, cand_sha, "Gemini", "t-historical")
            self.assertTrue(recovered["already_integrated"])
            self.assertEqual(recovered["main_head"], newer_main)
            self.assertEqual(recovered["integration_commit"], cand_sha)
            state = json.loads((sdir / "state.json").read_text())
            self.assertEqual(state["tasks"]["t-historical"]["integration_commit"], cand_sha)

            coord.claim_task(sdir, "t-no-history", "Gemini", digest, base_sha, "reflog history expired")
            coord.record_review(sdir, "t-no-history", cand_sha, "Codex", "approved", str(report))
            subprocess.run(["git", "-C", str(repo), "reflog", "expire", "--expire=all", "refs/heads/main"], check=True)
            with self.assertRaisesRegex(RuntimeError, "retained main reflog"):
                coord.integrate_candidate(sdir, repo, cand_sha, "Gemini", "t-no-history")
            state = json.loads((sdir / "state.json").read_text())
            self.assertIsNone(state["tasks"]["t-no-history"]["integration_commit"])
            self.assertIsNone(state["integration_lock"])
            self.assertEqual(coord.integrate_candidate(sdir, repo, cand_sha, "Gemini", "t-1")["integration_commit"], cand_sha)

            historical = coord._load_state(sdir)
            historical["tasks"]["t-1"].pop("review_report_sha256")
            historical["tasks"]["t-1"]["review_report_path"] = "Legacy review record"
            coord._save_state(sdir, historical)
            report.unlink()
            self.assertTrue(coord.integrate_candidate(sdir, repo, cand_sha, "Gemini", "t-1")["already_integrated"])
            self.assertEqual(coord._load_state(sdir)["tasks"]["t-1"], historical["tasks"]["t-1"])

            test_path = "dev/tests/test_candidate.py"
            (wt_dir / test_path).write_text("from unittest import TestCase\n", encoding="utf-8")
            subprocess.run(
                ["git", "-C", str(wt_dir), "commit", "-m", "remove tests", "--", test_path],
                capture_output=True, check=True,
            )
            empty_sha = subprocess.check_output(["git", "-C", str(wt_dir), "rev-parse", "HEAD"], text=True).strip()
            empty = subprocess.run([*validate_cli, empty_sha], capture_output=True, text=True, env=env)
            self.assertNotEqual(empty.returncode, 0)
            self.assertIn("No unit tests ran", empty.stderr)
            self.assertEqual(list(leases.glob("*")), [])

            accepted = coord._load_state(sdir)["tasks"]["t-1"]
            for owner in ("Gemini", "Codex"):
                with self.subTest(owner=owner):
                    with self.assertRaisesRegex(RuntimeError, "already integrated"):
                        coord.claim_task(sdir, "t-1", owner, digest, cand_sha, "replayed task")
                    self.assertEqual(coord._load_state(sdir)["tasks"]["t-1"], accepted)

    def test_conflicting_merge_aborts_safely(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            sdir = base / "state"
            repo = base / "repo"
            repo.mkdir()
            subprocess.run(["git", "init", "-b", "main", str(repo)], capture_output=True, check=True)
            subprocess.run(["git", "-C", str(repo), "config", "user.email", "t@example.com"], check=True)
            subprocess.run(["git", "-C", str(repo), "config", "user.name", "Test"], check=True)
            digest = _write_constitution(repo)
            coord.init_state(sdir, _write_seed(base), spec_sha256=digest)
            (repo / "f.txt").write_text("line1\n", encoding="utf-8")
            subprocess.run(["git", "-C", str(repo), "add", "f.txt", "docs/CONSTITUTION.md"], check=True)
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

            coord.claim_task(sdir, "t-conf", "Gemini", digest, base_sha, "conflict")
            report = base / "review.md"
            report.write_text(f"Reviewed {cand_sha}\n", encoding="utf-8")
            coord.record_review(sdir, "t-conf", cand_sha, "Codex", "approved", str(report))
            with self.assertRaises(RuntimeError):
                coord.integrate_candidate(sdir, repo, cand_sha, "Gemini", "t-conf", no_ff=False)
            with self.assertRaises(RuntimeError):
                coord.integrate_candidate(sdir, repo, cand_sha, "Gemini", "t-conf", no_ff=True)
            self.assertEqual(subprocess.run(["git", "-C", str(repo), "status", "--porcelain"], capture_output=True, text=True, check=True).stdout.strip(), "")
            self.assertFalse((repo / ".git" / "MERGE_HEAD").exists())


class IntegrationLibraryFloorTests(unittest.TestCase):
    def test_integration_refuses_a_candidate_that_shortens_the_library(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "repo"
            git = ["git", "-C", str(repo), "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid"]
            subprocess.run(["git", "init", "-q", "-b", "main", str(repo)], check=True)
            for script in ("tools/check_policy.py", "tools/check_size.py", "tools/build_kh_mockups.py",
                           "library/electronics-src/build.py", "library/notes-src/build.py"):
                (repo / script).parent.mkdir(parents=True, exist_ok=True)
                (repo / script).write_text("")
            (repo / "tools/check_library.py").write_text(
                "import subprocess, sys\n"
                "base = sys.argv[sys.argv.index('--base') + 1]\n"
                "old = subprocess.check_output(['git', 'show', base + ':library/page.html'])\n"
                "sys.exit(len(open('library/page.html', 'rb').read()) < len(old))\n"
            )
            (repo / "library/page.html").write_text("<p>Complete chapter text.</p>\n")
            (repo / "tests").mkdir()
            (repo / "tests/test_fixture.py").write_text(
                "import unittest\nclass T(unittest.TestCase):\n    def test_ok(self):\n        pass\n"
            )
            subprocess.run([*git, "add", "."], check=True)
            subprocess.run([*git, "commit", "-q", "-m", "base"], check=True)
            base = subprocess.check_output([*git, "rev-parse", "HEAD"], text=True).strip()

            def candidate(text: str) -> str:
                subprocess.run([*git, "checkout", "-q", "--detach", base], check=True)
                (repo / "library/page.html").write_text(text)
                subprocess.run([*git, "commit", "-q", "-am", "change the page"], check=True)
                return subprocess.check_output([*git, "rev-parse", "HEAD"], text=True).strip()

            shortened, extended = candidate("<p>Cut.</p>\n"), candidate("<p>Complete chapter text, extended.</p>\n")
            with self.assertRaisesRegex(RuntimeError, "check_library.py --base " + base):
                coord._validate_integration_tree(repo, base, shortened)
            checks = coord._validate_integration_tree(repo, base, extended)
            self.assertIn(["tools/check_library.py", "--base", base], checks)

    def test_integration_skips_mockup_check_when_candidate_removes_builder(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td) / "repo"
            git = ["git", "-C", str(repo), "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid"]
            subprocess.run(["git", "init", "-q", "-b", "main", str(repo)], check=True)
            for script in ("tools/check_policy.py", "tools/check_size.py", "tools/build_kh_mockups.py",
                           "library/electronics-src/build.py", "library/notes-src/build.py"):
                (repo / script).parent.mkdir(parents=True, exist_ok=True)
                (repo / script).write_text("")
            (repo / "tests").mkdir()
            (repo / "tests/test_fixture.py").write_text(
                "import unittest\nclass T(unittest.TestCase):\n    def test_ok(self):\n        pass\n"
            )
            subprocess.run([*git, "add", "."], check=True)
            subprocess.run([*git, "commit", "-q", "-m", "base"], check=True)
            base = subprocess.check_output([*git, "rev-parse", "HEAD"], text=True).strip()

            base_checks = coord._validate_integration_tree(repo, base, base)
            self.assertIn(["tools/build_kh_mockups.py", "--check"], base_checks)

            subprocess.run([*git, "rm", "-q", "tools/build_kh_mockups.py"], check=True)
            subprocess.run([*git, "commit", "-q", "-m", "retire mockups"], check=True)
            retired = subprocess.check_output([*git, "rev-parse", "HEAD"], text=True).strip()
            retired_checks = coord._validate_integration_tree(repo, base, retired)
            self.assertNotIn(["tools/build_kh_mockups.py", "--check"], retired_checks)
            self.assertIn(["tools/check_size.py", "--mode", "head"], retired_checks)


if __name__ == "__main__":
    unittest.main()
