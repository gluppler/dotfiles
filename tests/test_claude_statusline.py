from __future__ import annotations

import io
import json
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import claude_statusline
import coord

NOW = datetime(2026, 12, 7, 2, 0, tzinfo=timezone.utc)
FIVE_HOUR_RESET = NOW.timestamp() + 3 * 3600
WEEK_RESET = NOW.timestamp() + 5 * 86400


def payload(five_used, week_used, five_reset=FIVE_HOUR_RESET, week_reset=WEEK_RESET) -> dict:
    limits = {}
    if five_used is not None:
        limits["five_hour"] = {"used_percentage": five_used, "resets_at": five_reset}
    if week_used is not None:
        limits["seven_day"] = {"used_percentage": week_used, "resets_at": week_reset}
    return {"rate_limits": limits} if limits else {}


def iso(moment: datetime) -> str:
    return moment.strftime("%Y-%m-%dT%H:%M:%S.%fZ")


class ClaudeStatuslineTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.state = Path(self.tmp.name) / "state"
        seed = Path(self.tmp.name) / "seed.json"
        seed.write_text(
            json.dumps(
                {
                    "version": 1,
                    "routes": [
                        {
                            "peer": "Claude",
                            "harness": "Claude Code",
                            "provider": "Anthropic",
                            "activity": "available",
                            "availability": "available",
                        }
                    ],
                }
            ),
            encoding="utf-8",
        )
        coord.init_state(self.state, seed)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def evaluate(self, action: str = "work", at: datetime = NOW + timedelta(seconds=30)) -> dict:
        return coord.evaluate_route(self.state, claude_statusline.ROUTE_ID, action, now_iso=iso(at))

    def test_route_id_matches_registry_seed(self) -> None:
        self.assertIn(claude_statusline.ROUTE_ID, coord._load_state(self.state)["routes"])

    def test_records_both_windows_with_exact_remaining(self) -> None:
        recorded = claude_statusline.record(payload(37.0, 12.0), self.state, NOW)
        by_window = {obs["window"]: obs for obs in recorded}
        self.assertEqual(by_window["5h"]["remaining_pct"], 63.0)
        self.assertEqual(by_window["weekly"]["remaining_pct"], 88.0)
        route = coord._load_state(self.state)["routes"][claude_statusline.ROUTE_ID]
        self.assertEqual({o["reliability"] for o in route["observations"]}, {"verified_local"})
        result = self.evaluate()
        self.assertTrue(result["allowed"])
        self.assertEqual(result["effective_remaining_pct"], 63.0)

    def test_observation_stays_fresh_for_at_most_thirty_minutes(self) -> None:
        claude_statusline.record(payload(10.0, 10.0), self.state, NOW)
        self.assertTrue(self.evaluate(at=NOW + timedelta(minutes=29))["allowed"])
        self.assertEqual(
            self.evaluate(at=NOW + timedelta(minutes=31))["state"], "missing_or_stale_telemetry"
        )

    def test_just_above_ten_percent_is_available(self) -> None:
        claude_statusline.record(payload(89.9, 10.0), self.state, NOW)
        self.assertEqual(self.evaluate()["state"], "available")

    def test_exact_ten_percent_enters_drain(self) -> None:
        claude_statusline.record(payload(90.0, 10.0), self.state, NOW)
        self.assertEqual(self.evaluate()["state"], "draining")
        self.assertFalse(self.evaluate()["allowed"])
        self.assertTrue(self.evaluate("small_safe")["allowed"])

    def test_exact_five_percent_enters_checkpointing(self) -> None:
        claude_statusline.record(payload(95.0, 20.0), self.state, NOW)
        result = self.evaluate()
        self.assertEqual(result["state"], "checkpointing")
        self.assertFalse(result["allowed"])
        self.assertTrue(self.evaluate("checkpoint")["allowed"])

    def test_tiny_remainder_is_not_rounded_into_an_exhaustion_latch(self) -> None:
        claude_statusline.record(payload(99.996, 50.0), self.state, NOW)
        route = coord._load_state(self.state)["routes"][claude_statusline.ROUTE_ID]
        self.assertIsNone(route.get("latched_block"))
        self.assertEqual(self.evaluate()["state"], "checkpointing")

    def test_idle_session_cache_cannot_raise_remaining_within_a_window(self) -> None:
        claude_statusline.record(payload(93.0, 40.0), self.state, NOW)
        idle_redraw = NOW + timedelta(minutes=5)
        self.assertEqual(claude_statusline.record(payload(20.0, 10.0), self.state, idle_redraw), [])
        result = self.evaluate(at=idle_redraw + timedelta(seconds=1))
        self.assertEqual(result["state"], "draining")
        self.assertEqual(result["effective_remaining_pct"], 7.0)

    def test_older_reset_window_is_rejected(self) -> None:
        claude_statusline.record(payload(50.0, 50.0), self.state, NOW)
        later = NOW + timedelta(minutes=1)
        older = payload(10.0, 50.0, five_reset=FIVE_HOUR_RESET - 3600)
        self.assertEqual([o["window"] for o in claude_statusline.record(older, self.state, later)], ["weekly"])
        self.assertEqual(self.evaluate(at=later)["effective_remaining_pct"], 50.0)

    def test_new_reset_window_may_raise_remaining(self) -> None:
        claude_statusline.record(payload(90.0, 50.0), self.state, NOW)
        after_reset = NOW + timedelta(hours=3, minutes=1)
        fresh = payload(2.0, 51.0, five_reset=FIVE_HOUR_RESET + 5 * 3600)
        self.assertEqual(len(claude_statusline.record(fresh, self.state, after_reset)), 2)
        self.assertEqual(self.evaluate(at=after_reset)["effective_remaining_pct"], 49.0)

    def test_single_window_payload_records_nothing(self) -> None:
        self.assertEqual(claude_statusline.record(payload(None, 50.0), self.state, NOW), [])
        self.assertEqual(claude_statusline.record(payload(50.0, None), self.state, NOW), [])
        self.assertEqual(self.evaluate()["state"], "missing_or_stale_telemetry")

    def test_invalid_values_fail_closed(self) -> None:
        for bad in (-40.0, 140.0, float("nan"), float("inf"), True, "50", None):
            self.assertEqual(claude_statusline.observations(payload(bad, 10.0), NOW), [], bad)

    def test_reset_outside_window_length_fails_closed(self) -> None:
        passed = payload(1.0, 1.0, five_reset=NOW.timestamp() - 1)
        far = payload(1.0, 1.0, five_reset=NOW.timestamp() + 6 * 3600)
        bogus_week = payload(1.0, 1.0, week_reset=NOW.timestamp() + 30 * 86400)
        for case in (passed, far, bogus_week):
            self.assertEqual(claude_statusline.observations(case, NOW), [])

    def test_sub_second_redraws_do_not_tie(self) -> None:
        claude_statusline.record(payload(40.0, 10.0), self.state, NOW)
        claude_statusline.record(payload(41.0, 10.0), self.state, NOW + timedelta(milliseconds=200))
        self.assertEqual(self.evaluate()["effective_remaining_pct"], 59.0)

    def test_missing_rate_limits_records_nothing_and_fails_closed(self) -> None:
        self.assertEqual(claude_statusline.record({}, self.state, NOW), [])
        self.assertEqual(self.evaluate()["state"], "missing_or_stale_telemetry")
        self.assertEqual(claude_statusline.status_text([]), "quota telemetry unavailable")

    def test_main_never_raises_on_bad_input(self) -> None:
        out = io.StringIO()
        with patch.object(sys, "stdin", io.StringIO("not json")), patch.object(sys, "stdout", out):
            self.assertEqual(claude_statusline.main(), 0)
        self.assertIn("quota telemetry error", out.getvalue())


if __name__ == "__main__":
    unittest.main()
