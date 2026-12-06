from __future__ import annotations

import io
import json
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import claude_statusline
import coord

NOW = datetime(2026, 12, 7, 2, 0, tzinfo=timezone.utc)
FIVE_HOUR_RESET = NOW.timestamp() + 3 * 3600
WEEK_RESET = NOW.timestamp() + 5 * 86400


def payload(five_used: float | None, week_used: float | None) -> dict:
    limits = {}
    if five_used is not None:
        limits["five_hour"] = {"used_percentage": five_used, "resets_at": FIVE_HOUR_RESET}
    if week_used is not None:
        limits["seven_day"] = {"used_percentage": week_used, "resets_at": WEEK_RESET}
    return {"rate_limits": limits} if limits else {}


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

    def evaluate(self, action: str = "work") -> dict:
        return coord.evaluate_route(
            self.state, claude_statusline.ROUTE_ID, action, now_iso="2026-12-07T02:00:30Z"
        )

    def test_route_id_matches_registry_seed(self) -> None:
        self.assertIn(claude_statusline.ROUTE_ID, coord._load_state(self.state)["routes"])

    def test_records_both_windows_with_remaining_and_earliest_expiry(self) -> None:
        recorded = claude_statusline.record(payload(37.0, 12.0), self.state, NOW)
        by_window = {obs["window"]: obs for obs in recorded}
        self.assertEqual(by_window["5h"]["remaining_pct"], 63.0)
        self.assertEqual(by_window["weekly"]["remaining_pct"], 88.0)
        self.assertEqual(by_window["weekly"]["expires_at"], by_window["5h"]["reset_at"])
        route = coord._load_state(self.state)["routes"][claude_statusline.ROUTE_ID]
        self.assertEqual({o["reliability"] for o in route["observations"]}, {"verified_local"})
        result = self.evaluate()
        self.assertTrue(result["allowed"])
        self.assertEqual(result["effective_remaining_pct"], 63.0)

    def test_most_restrictive_window_drives_thresholds(self) -> None:
        claude_statusline.record(payload(10.0, 90.0), self.state, NOW)
        self.assertEqual(self.evaluate()["state"], "draining")
        self.assertFalse(self.evaluate()["allowed"])
        self.assertTrue(self.evaluate("small_safe")["allowed"])

    def test_exact_five_percent_enters_checkpointing(self) -> None:
        claude_statusline.record(payload(95.0, 20.0), self.state, NOW)
        result = self.evaluate()
        self.assertEqual(result["state"], "checkpointing")
        self.assertFalse(result["allowed"])
        self.assertTrue(self.evaluate("checkpoint")["allowed"])

    def test_missing_rate_limits_records_nothing_and_fails_closed(self) -> None:
        self.assertEqual(claude_statusline.record(payload(None, None), self.state, NOW), [])
        self.assertEqual(self.evaluate()["state"], "missing_or_stale_telemetry")
        self.assertEqual(claude_statusline.status_text([]), "quota telemetry unavailable")

    def test_expired_window_is_ignored(self) -> None:
        stale = {"rate_limits": {"five_hour": {"used_percentage": 1.0, "resets_at": NOW.timestamp() - 1}}}
        self.assertEqual(claude_statusline.observations(stale, NOW), [])

    def test_older_observation_does_not_overwrite_newer(self) -> None:
        claude_statusline.record(payload(50.0, 50.0), self.state, NOW)
        earlier = datetime(2026, 12, 7, 1, 0, tzinfo=timezone.utc)
        self.assertEqual(claude_statusline.record(payload(1.0, 1.0), self.state, earlier), [])
        self.assertEqual(self.evaluate()["effective_remaining_pct"], 50.0)

    def test_main_never_raises_on_bad_input(self) -> None:
        out = io.StringIO()
        with patch.object(sys, "stdin", io.StringIO("not json")), patch.object(sys, "stdout", out):
            self.assertEqual(claude_statusline.main(), 0)
        self.assertIn("quota telemetry error", out.getvalue())


if __name__ == "__main__":
    unittest.main()
