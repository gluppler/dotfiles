#!/usr/bin/env python3
"""Record Claude Code status-line rate limits as coord.py quota observations."""

from __future__ import annotations

import json
import math
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
import coord

ROUTE_ID = "claude:claude-code"
SOURCE = "Claude Code statusLine rate_limits"
WINDOWS = (("five_hour", "5h", timedelta(hours=5)), ("seven_day", "weekly", timedelta(days=7)))
MAX_FRESHNESS = timedelta(minutes=30)
CLOCK_SLACK = timedelta(minutes=5)


def _iso(moment: datetime) -> str:
    return moment.astimezone(timezone.utc).isoformat(timespec="microseconds").replace("+00:00", "Z")


def _number(value: Any) -> float | None:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    value = float(value)
    return value if math.isfinite(value) else None


def observations(payload: dict[str, Any], now: datetime) -> list[dict[str, Any]]:
    limits = payload.get("rate_limits")
    if not isinstance(limits, dict):
        return []
    parsed = []
    for key, window, length in WINDOWS:
        entry = limits.get(key)
        if not isinstance(entry, dict):
            return []
        used = _number(entry.get("used_percentage"))
        resets_epoch = _number(entry.get("resets_at"))
        if used is None or resets_epoch is None or not 0.0 <= used <= 100.0:
            return []
        resets = datetime.fromtimestamp(resets_epoch, timezone.utc)
        if not now < resets <= now + length + CLOCK_SLACK:
            return []
        parsed.append((window, 100.0 - used, resets))
    expires = min([now + MAX_FRESHNESS] + [resets for _, _, resets in parsed])
    return [
        {
            "window": window,
            "remaining_pct": remaining,
            "observed_at": _iso(now),
            "expires_at": _iso(expires),
            "reset_at": _iso(resets),
        }
        for window, remaining, resets in parsed
    ]


def record(payload: dict[str, Any], state_dir: Path, now: datetime) -> list[dict[str, Any]]:
    recorded = []
    for obs in observations(payload, now):
        try:
            coord.record_observation(
                state_dir,
                ROUTE_ID,
                obs["window"],
                obs["remaining_pct"],
                obs["observed_at"],
                obs["expires_at"],
                SOURCE,
                reset_at=obs["reset_at"],
                reliability="verified_local",
                monotonic_within_reset=True,
            )
        except ValueError:
            continue
        recorded.append(obs)
    return recorded


def status_text(recorded: list[dict[str, Any]]) -> str:
    if not recorded:
        return "quota telemetry unavailable"
    return " · ".join(f"{obs['window']} {obs['remaining_pct']:.0f}% left" for obs in recorded)


def main() -> int:
    try:
        payload = json.load(sys.stdin)
        repo = Path(__file__).resolve().parents[1]
        recorded = record(payload, coord.default_state_dir(repo), datetime.now(timezone.utc))
        print(status_text(recorded))
    except Exception as exc:
        print(f"quota telemetry error: {type(exc).__name__}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
