from __future__ import annotations

import json
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import coord
import peer_telemetry as pt

NOW = datetime(2026, 12, 7, 3, 10, tzinfo=timezone.utc)


def event(at: datetime, used: float, resets: datetime) -> str:
    return json.dumps({
        "timestamp": at.isoformat().replace("+00:00", "Z"), "type": "event_msg",
        "payload": {"type": "token_count", "rate_limits": {
            "primary": {"used_percent": used, "window_minutes": 10080, "resets_at": resets.timestamp()},
            "secondary": None}},
    })


def agy(remaining: float, resets: datetime, tokens: int = 0) -> dict:
    bucket = {"id": "gemini-5h", "window": "5h", "remaining_fraction": remaining,
              "reset_time": resets.isoformat().replace("+00:00", "Z")}
    return {"status": "SUCCESS", "usage": {"total_tokens": tokens},
            "command": {"data": {"groups": [{"name": "Gemini Models", "buckets": [bucket]},
                                            {"name": "Claude and GPT models", "buckets": [dict(bucket, id="3p-5h")]}]}}}


class PeerTelemetryTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.sessions = self.root / "sessions"
        (self.sessions / "2026" / "12" / "07").mkdir(parents=True)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def log(self, *lines: str) -> None:
        (self.sessions / "2026" / "12" / "07" / "rollout-x.jsonl").write_text("\n".join(lines) + "\n")

    def test_codex_reading_keeps_its_own_timestamp(self) -> None:
        resets = NOW + timedelta(days=6)
        self.log(event(NOW - timedelta(minutes=20), 40, resets), event(NOW - timedelta(minutes=2), 13, resets), '{"broken"')
        found = pt.codex_observations(self.sessions, NOW)
        self.assertEqual([(o["window"], o["remaining_pct"]) for o in found], [("primary", 87.0)])
        self.assertEqual(found[0]["observed_at"], "2026-12-07T03:08:00.000000Z")
        self.assertEqual(found[0]["expires_at"], "2026-12-07T03:38:00.000000Z")

    def test_old_or_invalid_codex_readings_are_not_freshened(self) -> None:
        resets = NOW + timedelta(days=6)
        self.log(event(NOW - timedelta(minutes=31), 13, resets))
        self.assertEqual(pt.codex_observations(self.sessions, NOW), [])
        self.log(event(NOW, 140, resets), event(NOW, 13, NOW - timedelta(minutes=1)))
        self.assertEqual(pt.codex_observations(self.sessions, NOW), [])
        self.log(event(NOW + timedelta(hours=1), 13, resets))
        self.assertEqual(pt.codex_observations(self.sessions, NOW), [])

    def test_codex_consumption_survives_the_observed_reset_timestamp_drift(self) -> None:
        state_dir = self.state("available", "quota_exhausted")
        reset = NOW + timedelta(days=6)
        original = NOW - timedelta(minutes=31)
        self.log(event(original, 65, reset))
        pt.refresh(state_dir, self.sessions, original)

        actual_reset = reset - timedelta(seconds=1)
        self.log(event(NOW, 66, actual_reset))
        observation = pt.refresh(state_dir, self.sessions, NOW)[pt.CODEX_ROUTE][0]
        self.assertEqual(observation["remaining_pct"], 34)
        self.assertEqual(observation["reset_at"], pt._obs("primary", 34, NOW, actual_reset)["reset_at"])
        assessment = coord.evaluate_route(state_dir, pt.CODEX_ROUTE, "work", now_iso=NOW.isoformat())
        self.assertEqual(assessment["effective_remaining_pct"], 34)

        later = NOW + timedelta(seconds=1)
        self.log(event(later, 60, reset + timedelta(seconds=1)))
        self.assertEqual(pt.refresh(state_dir, self.sessions, later)[pt.CODEX_ROUTE], [])
        self.log(event(later, 67, reset - timedelta(seconds=2)))
        self.assertEqual([o["remaining_pct"] for o in pt.refresh(state_dir, self.sessions, later)[pt.CODEX_ROUTE]], [33])
        saved = coord._load_state(state_dir)["routes"][pt.CODEX_ROUTE]["observations"][-1]
        self.assertEqual(saved["reset_at"], pt._obs("primary", 33, later, reset)["reset_at"])

        later += timedelta(seconds=1)
        self.log(event(later, 68, reset - timedelta(seconds=3)))
        self.assertEqual(pt.refresh(state_dir, self.sessions, later)[pt.CODEX_ROUTE], [])

    def test_other_routes_keep_their_reset_timestamp_tolerance(self) -> None:
        state_dir = self.state("available", "available")
        reset = NOW + timedelta(hours=4)
        expiry = (NOW + timedelta(minutes=30)).isoformat()
        coord.record_observation(state_dir, pt.AGY_ROUTE, "5h", 95, NOW.isoformat(), expiry,
                                 pt.AGY_SOURCE, reset.isoformat(), "verified_local", monotonic_within_reset=True)
        later = NOW + timedelta(seconds=1)
        older_reset = reset - timedelta(seconds=2)
        with self.assertRaisesRegex(ValueError, "Older reset window rejected"):
            coord.record_observation(state_dir, pt.AGY_ROUTE, "5h", 94, later.isoformat(), expiry,
                                     pt.AGY_SOURCE, older_reset.isoformat(), "verified_local", monotonic_within_reset=True)

    def test_delayed_codex_sample_keeps_newer_shared_pool_charges(self) -> None:
        state_dir = self.state("available", "quota_exhausted", pool="available")
        reset = NOW + timedelta(days=6)
        self.log(event(NOW, 84, reset))
        pt.refresh(state_dir, self.sessions, NOW)

        peer = "codex:herdr"
        for request, seconds, cost in (("before-sample", 1, 1), ("after-sample", 3, 6)):
            result = coord.dispatch(
                state_dir, request, peer, "small_safe", lambda _: {},
                estimated_cost_pct=cost, now_iso=(NOW + timedelta(seconds=seconds)).isoformat(),
            )
            self.assertTrue(result["dispatched"])

        received = NOW + timedelta(seconds=4)
        shifted_reset = reset - timedelta(seconds=2)
        self.log(event(NOW + timedelta(seconds=2), 86, shifted_reset))
        pt.refresh(state_dir, self.sessions, received)
        for route in (pt.CODEX_ROUTE, peer):
            assessment = coord.evaluate_route(state_dir, route, "work", now_iso=received.isoformat())
            self.assertEqual(assessment["effective_remaining_pct"], 8)
            self.assertFalse(assessment["allowed"])

        self.log(event(received, 87, shifted_reset))
        pt.refresh(state_dir, self.sessions, received)
        assessment = coord.evaluate_route(state_dir, pt.CODEX_ROUTE, "work", now_iso=received.isoformat())
        self.assertEqual(assessment["effective_remaining_pct"], 13)
        self.assertTrue(assessment["allowed"])

    def test_partial_codex_sample_keeps_charges_against_older_window(self) -> None:
        state_dir = self.state("available", "quota_exhausted")
        reset = NOW + timedelta(days=6)
        short_reset = NOW + timedelta(hours=4)

        def reading(at, weekly, fast, drift=0):
            sample = json.loads(event(at, weekly, reset - timedelta(seconds=drift)))
            sample["payload"]["rate_limits"]["secondary"] = {
                "used_percent": fast, "window_minutes": 300,
                "resets_at": (short_reset - timedelta(seconds=min(drift, 2))).timestamp(),
            }
            self.log(json.dumps(sample))
            return pt.refresh(state_dir, self.sessions, at)[pt.CODEX_ROUTE]

        reading(NOW, 86, 30)
        charged = NOW + timedelta(seconds=1)
        self.assertTrue(coord.dispatch(
            state_dir, "after-weekly", pt.CODEX_ROUTE, "small_safe", lambda _: {},
            estimated_cost_pct=6, now_iso=charged.isoformat(),
        )["dispatched"])

        observed = NOW + timedelta(seconds=2)
        self.assertEqual([o["window"] for o in reading(observed, 87, 31, drift=3)], ["secondary"])
        assessment = coord.evaluate_route(state_dir, pt.CODEX_ROUTE, "work", now_iso=observed.isoformat())
        self.assertEqual(assessment["effective_remaining_pct"], 8)
        self.assertFalse(assessment["allowed"])

        observed += timedelta(seconds=1)
        self.assertEqual([o["window"] for o in reading(observed, 87, 32, drift=2)], ["primary", "secondary"])
        assessment = coord.evaluate_route(state_dir, pt.CODEX_ROUTE, "work", now_iso=observed.isoformat())
        self.assertEqual(assessment["effective_remaining_pct"], 13)
        self.assertTrue(assessment["allowed"])

    def test_agy_reads_only_the_gemini_pool_under_both_window_names(self) -> None:
        found = pt.agy_observations(agy(0.97, NOW + timedelta(hours=4)), NOW)
        self.assertEqual(sorted(o["window"] for o in found), ["5h", "gemini-5h"])
        self.assertEqual({o["remaining_pct"] for o in found}, {97.0})
        self.assertEqual(pt.agy_observations(agy(1.4, NOW + timedelta(hours=4)), NOW), [])
        self.assertEqual(pt.agy_observations(agy(0.5, NOW - timedelta(hours=1)), NOW), [])

    def state(self, codex: str, gemini: str, pool: str | None = None) -> Path:
        state_dir = self.root / "state"
        seed = self.root / "seed.json"
        routes = [
            {"peer": "Codex", "harness": "current codex session", "availability": codex, "quota_pools": ["codex"]},
            {"peer": "Gemini", "harness": "antigravity cli", "session": pt.AGY_ROUTE.rsplit(":", 1)[1],
             "availability": gemini},
        ]
        if pool:
            routes.append({"peer": "Codex", "harness": "herdr", "availability": pool, "quota_pools": ["codex"]})
        seed.write_text(json.dumps({"version": 1, "routes": routes}))
        state_dir.mkdir()
        coord.init_state(state_dir, seed)
        return state_dir

    def test_refresh_skips_status_checks_on_a_latched_route(self) -> None:
        state_dir = self.state("available", "quota_exhausted")
        calls = []
        report = pt.refresh(state_dir, self.sessions, NOW, run_agy=lambda: calls.append(1) or agy(0.9, NOW + timedelta(hours=1)))
        self.assertEqual(calls, [])
        self.assertIn("latched", report[pt.AGY_ROUTE])

    def test_latched_codex_route_is_never_rewritten(self) -> None:
        state_dir = self.state("quota_exhausted", "available")
        with coord._state_lock(state_dir):
            before = dict(coord._load_state(state_dir)["routes"][pt.CODEX_ROUTE])
        self.log(event(NOW - timedelta(minutes=1), 100, NOW + timedelta(days=6)))
        report = pt.refresh(state_dir, self.sessions, NOW, run_agy=lambda: agy(0.9, NOW + timedelta(hours=1)))
        self.assertIn("latched", report[pt.CODEX_ROUTE])
        with coord._state_lock(state_dir):
            route = coord._load_state(state_dir)["routes"][pt.CODEX_ROUTE]
        for key in ("block_generation", "blocked_at", "latched_block", "availability", "observations"):
            self.assertEqual(route.get(key), before.get(key), key)

    def test_correlated_block_still_refreshes_and_records_both_agy_names(self) -> None:
        state_dir = self.state("available", "available", pool="quota_exhausted")
        self.log(event(NOW - timedelta(minutes=1), 13, NOW + timedelta(days=6)))
        report = pt.refresh(state_dir, self.sessions, NOW, run_agy=lambda: agy(0.9, NOW + timedelta(hours=1)))
        self.assertEqual([o["window"] for o in report[pt.CODEX_ROUTE]], ["primary"])
        self.assertEqual(sorted(o["window"] for o in report[pt.AGY_ROUTE]), ["5h", "gemini-5h"])

    def test_agy_is_not_queried_while_its_pool_is_blocked(self) -> None:
        seed = self.root / "seed.json"
        seed.write_text(json.dumps({"version": 1, "routes": [
            {"peer": "Codex", "harness": "current codex session", "availability": "available"},
            {"peer": "Gemini", "harness": "antigravity cli", "session": pt.AGY_ROUTE.rsplit(":", 1)[1],
             "availability": "available", "quota_pools": ["antigravity:gemini-models"]},
            {"peer": "Gemini", "harness": "herdr", "session": "g2", "availability": "quota_exhausted",
             "quota_pools": ["antigravity:gemini-models"]},
        ]}))
        state_dir = self.root / "state"
        state_dir.mkdir()
        coord.init_state(state_dir, seed)
        calls = []
        report = pt.refresh(state_dir, self.sessions, NOW, run_agy=lambda: calls.append(1) or agy(0.9, NOW + timedelta(hours=1)))
        self.assertEqual(calls, [])
        self.assertIn("skipped: blocked", report[pt.AGY_ROUTE])

    def test_telemetry_refresh_does_not_probe_after_a_recovery_sample_expires(self) -> None:
        seed = self.root / "seed.json"
        seed.write_text(json.dumps({"version": 1, "routes": [
            {"peer": "Gemini", "harness": "antigravity cli", "session": pt.AGY_ROUTE.rsplit(":", 1)[1]},
            {"peer": "Gemini", "harness": "herdr", "session": "g2"},
        ]}))
        state_dir = self.root / "state"
        state_dir.mkdir()
        coord.init_state(state_dir, seed)
        recovered = (NOW - timedelta(minutes=10)).isoformat()
        expiry = (NOW - timedelta(minutes=1)).isoformat()
        coord.trip_circuit_breaker(state_dir, "route", "gemini:herdr:g2", "quota_exhausted", "fixture",
                                  at=(NOW - timedelta(minutes=15)).isoformat())

        def verify():
            coord.record_observation(state_dir, pt.AGY_ROUTE, "5h", 90, recovered, expiry, "fixture")
            return True

        coord.reactivate(state_dir, pt.AGY_ROUTE, "authorized_check", "owner", check_fn=verify,
                         auth_token="one-shot", now_iso=recovered)
        checkpoint = coord.evaluate_route(state_dir, pt.AGY_ROUTE, "checkpoint", now_iso=NOW.isoformat())
        self.assertTrue(checkpoint["allowed"])
        self.assertEqual(checkpoint["state"], "missing_or_stale_telemetry")

        def unexpected_query():
            self.fail("A stale recovery sample must not trigger a provider query")

        pt.refresh(state_dir, self.sessions, NOW, run_agy=unexpected_query)

        future = (NOW + timedelta(minutes=1)).isoformat()
        coord.record_observation(state_dir, pt.AGY_ROUTE, "weekly", 95, future,
                                 (NOW + timedelta(minutes=5)).isoformat(), "future sample")
        checkpoint = coord.evaluate_route(state_dir, pt.AGY_ROUTE, "checkpoint", now_iso=NOW.isoformat())
        self.assertTrue(checkpoint["allowed"])
        self.assertTrue(checkpoint.get("passive_recovery_only"))
        pt.refresh(state_dir, self.sessions, NOW, run_agy=unexpected_query)

    def test_a_future_dated_log_does_not_hide_valid_readings(self) -> None:
        resets = NOW + timedelta(days=6)
        valid = self.sessions / "2026" / "12" / "07" / "rollout-a.jsonl"
        valid.write_text(event(NOW - timedelta(minutes=3), 13, resets) + "\n")
        self.log(event(NOW + timedelta(hours=2), 50, resets))
        self.assertEqual([o["remaining_pct"] for o in pt.codex_observations(self.sessions, NOW)], [87.0])

    def test_read_errors_are_reported_not_raised(self) -> None:
        state_dir = self.state("available", "available")
        def broken() -> dict:
            raise pt.subprocess.TimeoutExpired("agy", 30)
        report = pt.refresh(state_dir, self.sessions, NOW, run_agy=broken)
        self.assertEqual(report[pt.AGY_ROUTE], "unavailable: TimeoutExpired")
        self.assertEqual(pt.agy_observations({"command": None}, NOW), [])
        self.assertEqual(pt.agy_observations({"command": {"data": None}}, NOW), [])

    def test_null_newest_limits_fall_back_and_huge_resets_are_skipped(self) -> None:
        resets = NOW + timedelta(days=6)
        null = json.dumps({"timestamp": "2026-12-07T03:09:30Z", "payload": {"rate_limits": None}})
        self.log(event(NOW - timedelta(minutes=2), 13, resets), null)
        self.assertEqual([o["remaining_pct"] for o in pt.codex_observations(self.sessions, NOW)], [87.0])
        huge = json.loads(event(NOW - timedelta(minutes=1), 13, resets))
        huge["payload"]["rate_limits"]["primary"]["resets_at"] = 1e300
        self.log(json.dumps(huge))
        self.assertEqual(pt.codex_observations(self.sessions, NOW), [])

    def test_agy_must_report_zero_inference(self) -> None:
        class Done:
            stdout = json.dumps(agy(0.9, NOW + timedelta(hours=1), tokens=5))
        original = pt.subprocess.run
        pt.subprocess.run = lambda *a, **k: Done()
        try:
            with self.assertRaises(ValueError):
                pt._run_agy()
        finally:
            pt.subprocess.run = original


if __name__ == "__main__":
    unittest.main()
