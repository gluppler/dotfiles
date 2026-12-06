#!/usr/bin/env python3
"""Record Claude Code status-line rate limits as coord.py quota observations."""

from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
import coord

ROUTE_ID = "claude:claude-code"
SOURCE = "Claude Code statusLine rate_limits"
WINDOWS = (("five_hour", "5h"), ("seven_day", "weekly"))


def _iso(epoch: float) -> str:
    return datetime.fromtimestamp(epoch, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def observations(payload: dict[str, Any], now: datetime) -> list[dict[str, Any]]:
    limits = payload.get("rate_limits") or {}
    present = []
    for key, window in WINDOWS:
        entry = limits.get(key) or {}
        used = entry.get("used_percentage")
        resets = entry.get("resets_at")
        if not isinstance(used, (int, float)) or not isinstance(resets, (int, float)):
            continue
        if resets <= now.timestamp():
            continue
        present.append((window, max(0.0, min(100.0, 100.0 - float(used))), float(resets)))
    if not present:
        return []
    expires = min(resets for _, _, resets in present)
    observed = now.strftime("%Y-%m-%dT%H:%M:%SZ")
    return [
        {
            "window": window,
            "remaining_pct": round(remaining, 2),
            "observed_at": observed,
            "expires_at": _iso(expires),
            "reset_at": _iso(resets),
        }
        for window, remaining, resets in present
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
        root = Path(payload.get("workspace", {}).get("project_dir") or Path.cwd())
        recorded = record(payload, coord.default_state_dir(root), datetime.now(timezone.utc))
        print(status_text(recorded))
    except Exception as exc:
        print(f"quota telemetry error: {type(exc).__name__}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
