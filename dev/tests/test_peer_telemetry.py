from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import coord
import peer_telemetry as pt

NOW = datetime(2026, 12, 7, 3, 10, tzinfo=timezone.utc)


def event(at: datetime, used: float, resets: datetime) -> str:
    return json.dumps({
        "timestamp": at.isoformat().replace("+00:00", "Z"), "type": "event_msg",
        "payload": {"type": "token_count", "rate_limits": {
            "limit_id": "codex",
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

    def test_simultaneous_samples_use_the_lowest_allowance_per_window(self) -> None:
        state = self.state("available", "quota_exhausted")
        reset = NOW + timedelta(days=6)
        day = self.sessions / "2026/12/07"
        for name, weekly, fast, delta in (("a", 80, 7, 10), ("b", 4, 90, 0)):
            sample = json.loads(event(NOW, 100 - weekly, reset + timedelta(seconds=delta)))
            sample["payload"]["rate_limits"]["secondary"] = {
                "used_percent": 100 - fast, "resets_at": (reset - timedelta(seconds=delta)).timestamp(),
            }
            (day / f"rollout-{name}.jsonl").write_text(json.dumps(sample) + "\n")
        for first, second in ((1, 2), (2, 1)):
            os.utime(day / "rollout-a.jsonl", (first, first))
            os.utime(day / "rollout-b.jsonl", (second, second))
            readings = pt.refresh(state, self.sessions, NOW)[pt.CODEX_ROUTE]
            self.assertEqual([(o["window"], o["remaining_pct"]) for o in readings],
                             [("primary", 4), ("secondary", 7)])
            decision = coord.evaluate_route(state, pt.CODEX_ROUTE, "work", now_iso=NOW.isoformat())
            self.assertFalse(decision["allowed"])
            self.assertEqual(decision["effective_remaining_pct"], 4)

    def test_equal_exhaustion_reports_keep_the_compatible_reset(self) -> None:
        state = self.state("available", "quota_exhausted")
        before = NOW - timedelta(seconds=1)
        reset = NOW + timedelta(days=6)
        self.log(event(before, 20, reset))
        pt.refresh(state, self.sessions, before)
        self.log(event(NOW, 100, reset - timedelta(seconds=10)))
        other = self.sessions / "2026/12/07/rollout-other.jsonl"
        other.write_text(event(NOW, 100, reset) + "\n")
        pt.refresh(state, self.sessions, NOW)
        self.assertTrue(pt._latched(state, pt.CODEX_ROUTE))
        self.assertFalse(coord.evaluate_route(state, pt.CODEX_ROUTE, "work", now_iso=NOW.isoformat())["allowed"])

    def test_cached_allowance_expires_when_a_checkpoint_has_an_incompatible_reset(self) -> None:
        state = self.state("available", "quota_exhausted")
        reset = NOW + timedelta(days=6)
        self.log(event(NOW, 20, reset + timedelta(seconds=10)))
        pt.refresh(state, self.sessions, NOW)
        other = self.sessions / "2026/12/07/rollout-other.jsonl"
        other.write_text(event(NOW, 96, reset) + "\n")
        pt.refresh(state, self.sessions, NOW)
        decision = coord.evaluate_route(state, pt.CODEX_ROUTE, "work", now_iso=NOW.isoformat())
        self.assertEqual(decision["state"], "missing_or_stale_telemetry")
        other.write_text(event(NOW + timedelta(seconds=1), 96, reset + timedelta(seconds=10)) + "\n")
        later = NOW + timedelta(seconds=1)
        pt.refresh(state, self.sessions, later)
        self.assertEqual(coord.evaluate_route(state, pt.CODEX_ROUTE, "work", now_iso=later.isoformat())["state"],
                         "checkpointing")

    def test_only_completed_codex_token_records_supply_the_allowance(self) -> None:
        reset = NOW + timedelta(days=6)
        original = event(NOW - timedelta(minutes=2), 96, reset)
        for key in ("type", "payload", "bucket", "missing", "timezone"):
            with self.subTest(field=key):
                other = json.loads(event(NOW, 20, reset))
                limits = other["payload"]["rate_limits"]
                if key == "type":
                    other["type"] = "response_item"
                elif key == "payload":
                    other["payload"]["type"] = "message"
                elif key == "bucket":
                    limits["limit_id"] = "another"
                elif key == "missing":
                    del limits["limit_id"]
                else:
                    other["timestamp"] = NOW.replace(tzinfo=None).isoformat()
                self.log(original, json.dumps(other))
                observed = pt.codex_observations(self.sessions, NOW)
                self.assertEqual([o["remaining_pct"] for o in observed], [4])

    def test_partial_last_record_must_be_terminated_before_use(self) -> None:
        reset = NOW + timedelta(days=6)
        self.log(event(NOW - timedelta(minutes=2), 96, reset))
        log, = self.sessions.rglob("rollout-*.jsonl")
        with log.open("a") as stream:
            stream.write(event(NOW, 20, reset))
        self.assertEqual(pt.codex_observations(self.sessions, NOW)[0]["remaining_pct"], 4)
        with log.open("a") as stream:
            stream.write("\n")
        self.assertEqual(pt.codex_observations(self.sessions, NOW)[0]["remaining_pct"], 80)

    def test_secondary_only_cannot_replace_primary_checkpoint(self) -> None:
        reset = NOW + timedelta(days=6)
        state = self.state("available", "quota_exhausted")
        partial = json.loads(event(NOW, 20, reset))
        limits = partial["payload"]["rate_limits"]
        limits["secondary"], limits["primary"] = limits["primary"], None
        self.log(event(NOW - timedelta(minutes=1), 96, reset), json.dumps(partial))
        pt.refresh(state, self.sessions, NOW)
        decision = coord.evaluate_route(state, pt.CODEX_ROUTE, "work", now_iso=NOW.isoformat())
        self.assertFalse(decision["allowed"])
        self.assertEqual(decision["effective_remaining_pct"], 4)

    def test_broken_window_cannot_raise_the_remaining_allowance(self) -> None:
        for field in ("primary", "secondary"):
            with self.subTest(field=field):
                sample = json.loads(event(NOW, 20, NOW + timedelta(days=6)))
                limits = sample["payload"]["rate_limits"]
                limits["secondary"] = limits["primary"]
                limits[field] = {"resets_at": "unavailable", "used_percent": 96}
                self.log(json.dumps(sample))
                self.assertEqual(pt.codex_observations(self.sessions, NOW), [])

    def test_bounded_tail_keeps_only_whole_records(self) -> None:
        entry = event(NOW, 96, NOW + timedelta(days=6)).encode() + b"\n"
        self.log()
        log, = self.sessions.rglob("rollout-*.jsonl")
        suffix = entry + b"x" * ((2 << 20) - len(entry) - 1) + b"\n"
        log.write_bytes(b"history\n" + suffix)
        self.assertEqual(pt.codex_observations(self.sessions, NOW)[0]["remaining_pct"], 4)
        log.write_bytes(b"historyX" + suffix)
        self.assertEqual(pt.codex_observations(self.sessions, NOW), [])
        log.write_bytes(entry + b"x" * (2 << 20) + b"\n")
        self.assertEqual(pt.codex_observations(self.sessions, NOW), [])
        older = event(NOW - timedelta(minutes=2), 20, NOW + timedelta(days=6))
        log.with_name("rollout-older.jsonl").write_text(older + "\n")
        self.assertEqual(pt.codex_observations(self.sessions, NOW), [])
        with log.open("ab") as stream:
            stream.write(entry)
        self.assertEqual(pt.codex_observations(self.sessions, NOW)[0]["remaining_pct"], 4)

    def test_clipped_sibling_cannot_mask_a_new_checkpoint(self) -> None:
        state = self.state("available", "quota_exhausted")
        reset = NOW + timedelta(days=6)
        before = NOW - timedelta(minutes=1)
        self.log(event(before, 20, reset))
        pt.refresh(state, self.sessions, before)
        self.assertTrue(coord.evaluate_route(state, pt.CODEX_ROUTE, "work", now_iso=before.isoformat())["allowed"])
        self.log(event(NOW, 96, reset))
        other = self.sessions / "2026/12/07/rollout-long.jsonl"
        other.write_bytes(b'{"type":"response_item","data":"' + b'x' * (2 << 20) + b'"}\n')
        pt.refresh(state, self.sessions, NOW)
        decision = coord.evaluate_route(state, pt.CODEX_ROUTE, "work", now_iso=NOW.isoformat())
        self.assertEqual(decision["effective_remaining_pct"], 4)
        self.assertEqual(decision["state"], "checkpointing")
        calls = []
        dispatch = coord.dispatch(state, "masked", pt.CODEX_ROUTE, "work",
                                  lambda _: calls.append("work") or {},
                                  estimated_cost_pct=1, now_iso=NOW.isoformat())
        self.assertEqual(calls, [])
        self.assertFalse(dispatch["dispatched"])

    def test_ambiguous_tail_expires_a_cached_allowance_until_a_new_measurement(self) -> None:
        state = self.state("available", "quota_exhausted")
        reset = NOW + timedelta(days=6)
        before = NOW - timedelta(minutes=1)
        self.log(event(before, 20, reset))
        pt.refresh(state, self.sessions, before)
        self.log(event(NOW, 96, reset), "x" * (2 << 20))
        pt.refresh(state, self.sessions, NOW)
        decision = coord.evaluate_route(state, pt.CODEX_ROUTE, "work", now_iso=NOW.isoformat())
        self.assertFalse(decision["allowed"])
        self.assertNotIn("effective_remaining_pct", decision)
        self.log(event(before, 20, reset))
        pt.refresh(state, self.sessions, NOW)
        self.assertFalse(coord.evaluate_route(state, pt.CODEX_ROUTE, "work", now_iso=NOW.isoformat())["allowed"])
        self.log(event(NOW, 30, reset))
        pt.refresh(state, self.sessions, NOW)
        self.assertTrue(coord.evaluate_route(state, pt.CODEX_ROUTE, "work", now_iso=NOW.isoformat())["allowed"])

    def test_incomplete_selection_cannot_revoke_a_later_or_independent_measurement(self) -> None:
        state = self.state("available", "quota_exhausted")
        reset = NOW + timedelta(days=6)
        later = NOW + timedelta(seconds=1)
        self.log(event(later, 20, reset))
        pt.refresh(state, self.sessions, later)
        coord.record_observation(state, pt.CODEX_ROUTE, "other", 60,
                                 NOW.isoformat(), (NOW + timedelta(minutes=5)).isoformat(), "independent")
        self.log("x" * (2 << 20))
        pt.refresh(state, self.sessions, NOW)
        decision = coord.evaluate_route(state, pt.CODEX_ROUTE, "work", now_iso=later.isoformat())
        self.assertEqual(decision["effective_remaining_pct"], 60)
        self.assertTrue(decision["allowed"])

    def test_exhaustion_in_one_window_trips_even_if_another_is_broken(self) -> None:
        state = self.state("available", "quota_exhausted")
        sample = json.loads(event(NOW, 100, NOW + timedelta(days=6)))
        sample["payload"]["rate_limits"]["secondary"] = {"used_percent": 20}
        self.log(json.dumps(sample))
        pt.refresh(state, self.sessions, NOW)
        self.assertTrue(pt._latched(state, pt.CODEX_ROUTE))
        self.assertFalse(coord.evaluate_route(state, pt.CODEX_ROUTE, "work", now_iso=NOW.isoformat())["allowed"])

    def test_clipped_selection_cannot_reopen_small_dispatch(self) -> None:
        state = self.state("available", "quota_exhausted")
        before = NOW - timedelta(minutes=31)
        self.log(event(before, 96, NOW - timedelta(minutes=1)))
        pt.refresh(state, self.sessions, before)
        self.log(event(NOW, 92, NOW + timedelta(days=6)))
        (self.sessions / "2026/12/07/rollout-long.jsonl").write_bytes(b'x' * (2 << 20) + b'\n')
        pt.refresh(state, self.sessions, NOW)
        calls = []
        result = coord.dispatch(state, "small", pt.CODEX_ROUTE, "small_safe",
                                lambda _: calls.append("small") or {},
                                estimated_cost_pct=1, now_iso=NOW.isoformat())
        self.assertEqual(calls, [])
        self.assertFalse(result["dispatched"])

    def test_clipped_sibling_cannot_hide_zero_behind_a_newer_high_reading(self) -> None:
        state = self.state("available", "quota_exhausted")
        coord.record_observation(state, pt.CODEX_ROUTE, "other", 60, NOW.isoformat(),
                                 (NOW + timedelta(minutes=5)).isoformat(), "independent")
        reset = NOW + timedelta(days=6)
        day = self.sessions / "2026/12/07"
        self.log(event(NOW - timedelta(seconds=1), 100, reset))
        (day / "rollout-new.jsonl").write_text(event(NOW, 20, reset) + "\n")
        (day / "rollout-long.jsonl").write_bytes(b'x' * (2 << 20) + b'\n')
        pt.refresh(state, self.sessions, NOW)
        self.assertTrue(pt._latched(state, pt.CODEX_ROUTE))
        self.assertFalse(coord.evaluate_route(state, pt.CODEX_ROUTE, "work", now_iso=NOW.isoformat())["allowed"])

    def test_expired_zero_cannot_latch_a_new_window(self) -> None:
        state = self.state("available", "quota_exhausted")
        self.log(event(NOW - timedelta(minutes=2), 100, NOW))
        day = self.sessions / "2026/12/07"
        (day / "rollout-other.jsonl").write_text(event(NOW, 20, NOW + timedelta(days=6)) + "\n")
        (day / "rollout-clipped.jsonl").write_bytes(b'x' * (2 << 20) + b'\n')
        pt.refresh(state, self.sessions, NOW)
        self.assertFalse(pt._latched(state, pt.CODEX_ROUTE))
        self.assertFalse(coord.evaluate_route(state, pt.CODEX_ROUTE, "work", now_iso=NOW.isoformat())["allowed"])

    def test_stale_zero_does_not_hide_a_newer_checkpoint(self) -> None:
        state = self.state("available", "quota_exhausted")
        reset = NOW + timedelta(days=6)
        coord.record_observation(state, pt.CODEX_ROUTE, "primary", 60,
                                 (NOW - timedelta(seconds=1)).isoformat(),
                                 (NOW + timedelta(minutes=5)).isoformat(), "independent")
        day = self.sessions / "2026/12/07"
        self.log(event(NOW - timedelta(seconds=2), 100, reset))
        (day / "rollout-new.jsonl").write_text(event(NOW, 96, reset) + "\n")
        (day / "rollout-clipped.jsonl").write_bytes(b'x' * (2 << 20) + b'\n')
        pt.refresh(state, self.sessions, NOW)
        decision = coord.evaluate_route(state, pt.CODEX_ROUTE, "work", now_iso=NOW.isoformat())
        self.assertEqual(decision["state"], "checkpointing")
        self.assertEqual(decision["effective_remaining_pct"], 4)

    def test_late_enumeration_error_keeps_discovered_exhaustion(self) -> None:
        state = self.state("available", "quota_exhausted")
        self.log(event(NOW, 100, NOW + timedelta(days=6)))
        scandir = os.scandir
        root = self.sessions.stat()

        @contextmanager
        def fail_after_entries(folder):
            def items():
                yield from entries
                if os.path.samestat(os.fstat(folder), root):
                    raise OSError
            with scandir(folder) as entries:
                yield items()

        with patch.object(os, "scandir", fail_after_entries):
            pt.refresh(state, self.sessions, NOW)
        self.assertTrue(pt._latched(state, pt.CODEX_ROUTE))

    def test_short_read_keeps_whole_lines_and_the_original_boundary(self) -> None:
        state = self.state("available", "quota_exhausted")
        entry = event(NOW, 100, NOW + timedelta(days=6)).encode() + b'\n'
        day = self.sessions / "2026/12/07"
        log = day / "rollout-x.jsonl"
        suffix = entry + b'x' * ((2 << 20) - len(entry) - 1) + b'\n'
        pread = os.pread
        with patch.object(os, "pread", lambda fd, n, pos: pread(fd, n, pos)[:-1]):
            log.write_bytes(b'historyX' + suffix)
            self.assertEqual(pt.codex_observations(self.sessions, NOW), [])
            log.write_bytes(b'history\n' + suffix)
            self.assertEqual(pt.codex_observations(self.sessions, NOW)[0]["remaining_pct"], 0)
            log.write_bytes(entry + b'{}\n')
            pt.refresh(state, self.sessions, NOW)
            self.assertTrue(pt._latched(state, pt.CODEX_ROUTE))

    def test_linked_and_nonregular_logs_cannot_supply_telemetry(self) -> None:
        outside = self.root / "unrelated"
        outside.mkdir()
        unrelated = outside / "rollout-unrelated.jsonl"
        unrelated.write_text(event(NOW, 20, NOW + timedelta(days=6)) + "\n")
        log = self.sessions / "2026/12/07/rollout-x.jsonl"
        log.symlink_to(unrelated)
        self.assertEqual(pt.codex_observations(self.sessions, NOW), [])
        log.unlink()
        os.mkfifo(log)
        subprocess.run([sys.executable, "-B", "-c",
                        "import peer_telemetry as pt, sys\nfrom pathlib import Path\n"
                        "raise SystemExit(bool(pt.codex_observations(Path(sys.argv[1]), "
                        "pt.datetime.now(pt.timezone.utc))))", str(self.sessions)],
                       cwd=ROOT / "tools", check=True, timeout=4)
        (log.parent.parent / "08").symlink_to(outside)
        self.assertEqual(pt.codex_observations(self.sessions, NOW), [])

    def test_short_read_cannot_promote_an_older_log(self) -> None:
        reset = NOW + timedelta(days=6)
        self.log(event(NOW, 96, reset))
        older = self.sessions / "2026/12/07/rollout-older.jsonl"
        older.write_text(event(NOW - timedelta(minutes=1), 20, reset) + "\n")
        pread = os.pread

        def truncate_low(fd, count, offset):
            chunk = pread(fd, count, offset)
            return chunk[:-1] if b'"used_percent": 96' in chunk else chunk

        with patch.object(os, "pread", truncate_low):
            self.assertEqual(pt.codex_observations(self.sessions, NOW), [])

    def test_sessions_root_must_be_a_real_directory(self) -> None:
        self.log(event(NOW, 20, NOW + timedelta(days=6)))
        alias = self.root / "alias"
        alias.symlink_to(self.sessions)
        self.assertEqual(pt.codex_observations(alias, NOW), [])

    def test_swapping_a_date_while_scanning_cannot_redirect_a_read(self) -> None:
        day = self.sessions / "2026/12/07"
        info = day.stat()
        outside = self.root / "outside"
        outside.mkdir()
        (outside / "rollout-x.jsonl").write_text(event(NOW, 20, NOW + timedelta(days=6)) + "\n")
        scandir = os.scandir

        def swap(folder):
            current = os.fstat(folder) if isinstance(folder, int) else Path(folder).stat()
            if os.path.samestat(info, current):
                day.rename(self.root / "original")
                day.symlink_to(outside)
            return scandir(folder)

        with patch.object(os, "scandir", swap):
            self.assertEqual(pt.codex_observations(self.sessions, NOW), [])
        self.assertTrue(day.is_symlink())

    def test_maximum_five_bounded_reads(self) -> None:
        entry = event(NOW, 96, NOW + timedelta(days=6)).encode() + b"\n"
        for i in range(6):
            log = self.sessions / f"2026/12/07/rollout-{i}.jsonl"
            with log.open("wb") as stream:
                stream.seek(4 << 20)
                stream.write(b"\n" + entry)
        with patch.object(os, "pread", wraps=os.pread) as read:
            self.assertEqual(pt.codex_observations(self.sessions, NOW)[0]["remaining_pct"], 4)
        self.assertEqual(read.call_count, 5)
        for call in read.call_args_list:
            self.assertLessEqual(call.args[1], (2 << 20) + 1)

    def test_unreadable_date_prevents_grants_but_keeps_exhaustion(self) -> None:
        state = self.state("available", "quota_exhausted")
        self.log(event(NOW, 20, NOW + timedelta(days=6)))
        inaccessible = self.sessions / "2026/12/08"
        inaccessible.mkdir()
        scandir = os.scandir

        def deny_one(folder):
            current = os.fstat(folder) if isinstance(folder, int) else Path(folder).stat()
            if os.path.samestat(current, inaccessible.stat()):
                raise PermissionError
            return scandir(folder)

        with patch.object(os, "scandir", deny_one):
            self.assertEqual(pt.codex_observations(self.sessions, NOW), [])
            self.log(event(NOW, 100, NOW + timedelta(days=6)))
            pt.refresh(state, self.sessions, NOW)
            self.assertTrue(pt._latched(state, pt.CODEX_ROUTE))

    def test_large_numbers_and_bad_first_record_cannot_stop_refresh(self) -> None:
        reset = NOW + timedelta(days=6)
        self.log(event(NOW, 10**1000, reset))
        self.assertEqual(pt.codex_observations(self.sessions, NOW), [])
        self.log('{"rate_limits":{}}')
        self.assertEqual(pt.codex_observations(self.sessions, NOW), [])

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
        self.log(event(NOW, 96, resets), event(NOW + timedelta(seconds=1), 50, resets))
        self.assertEqual([o["remaining_pct"] for o in pt.codex_observations(self.sessions, NOW)], [4.0])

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
