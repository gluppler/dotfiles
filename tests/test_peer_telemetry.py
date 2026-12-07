from __future__ import annotations

import json
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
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

    def test_agy_reads_only_the_gemini_pool_under_both_window_names(self) -> None:
        found = pt.agy_observations(agy(0.97, NOW + timedelta(hours=4)), NOW)
        self.assertEqual(sorted(o["window"] for o in found), ["5h", "gemini-5h"])
        self.assertEqual({o["remaining_pct"] for o in found}, {97.0})
        self.assertEqual(pt.agy_observations(agy(1.4, NOW + timedelta(hours=4)), NOW), [])
        self.assertEqual(pt.agy_observations(agy(0.5, NOW - timedelta(hours=1)), NOW), [])

    def test_refresh_skips_status_checks_on_a_latched_route(self) -> None:
        state_dir = self.root / "state"
        seed = self.root / "seed.json"
        seed.write_text(json.dumps({"version": 1, "routes": [
            {"peer": "Codex", "harness": "current codex session", "availability": "available"},
            {"peer": "Gemini", "harness": "antigravity cli", "session": pt.AGY_ROUTE.rsplit(":", 1)[1],
             "availability": "quota_exhausted"},
        ]}))
        state_dir.mkdir()
        coord.init_state(state_dir, seed)
        calls = []
        report = pt.refresh(state_dir, self.sessions, NOW, run_agy=lambda: calls.append(1) or agy(0.9, NOW + timedelta(hours=1)))
        self.assertEqual(calls, [])
        self.assertIn("latched", report[pt.AGY_ROUTE])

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
