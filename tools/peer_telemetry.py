#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Callable

sys.path.insert(0, str(Path(__file__).resolve().parent))
import coord
from claude_statusline import MAX_FRESHNESS, _iso, _number

CODEX_ROUTE = "codex:current-codex-session"
CODEX_SOURCE = "Codex session token_count rate_limits (local log read)"
CODEX_SLOTS = ("primary", "secondary")
AGY_ROUTE = "gemini:antigravity-cli:ab6cc144-28aa-49a2-b2ca-ab0b37d5d7b6"
AGY_SOURCE = "agy usage --json"
AGY_GROUP = "Gemini Models"
AGY_WINDOWS = {"gemini-5h": ("gemini-5h", "5h"), "gemini-weekly": ("gemini-weekly", "weekly")}
CLOCK_SLACK = timedelta(minutes=5)


def _parse(value: str) -> datetime:
    return datetime.fromisoformat(value.replace("Z", "+00:00")).astimezone(timezone.utc)


def _obs(window: str, remaining: float, observed: datetime, resets: datetime) -> dict[str, Any]:
    return {
        "window": window,
        "remaining_pct": remaining,
        "observed_at": _iso(observed),
        "expires_at": _iso(min(observed + MAX_FRESHNESS, resets)),
        "reset_at": _iso(resets),
    }


def _latest_rate_limits(log: Path) -> tuple[datetime, dict[str, Any]] | None:
    for line in reversed(log.read_text("utf-8", errors="replace").splitlines()):
        if '"rate_limits"' not in line:
            continue
        try:
            event = json.loads(line)
            limits = event["payload"]["rate_limits"]
            return _parse(event["timestamp"]), limits
        except (ValueError, KeyError, TypeError):
            continue
    return None


def codex_observations(sessions: Path, now: datetime) -> list[dict[str, Any]]:
    logs = sorted(sessions.glob("*/*/*/rollout-*.jsonl"), key=lambda p: p.stat().st_mtime, reverse=True)[:5]
    readings = [r for r in (_latest_rate_limits(log) for log in logs) if r]
    if not readings:
        return []
    observed, limits = max(readings, key=lambda r: r[0])
    if not observed <= now + CLOCK_SLACK or now - observed >= MAX_FRESHNESS:
        return []
    found = []
    for slot in CODEX_SLOTS:
        entry = limits.get(slot) if isinstance(limits, dict) else None
        if not isinstance(entry, dict):
            continue
        used, resets_epoch = _number(entry.get("used_percent")), _number(entry.get("resets_at"))
        if used is None or resets_epoch is None or not 0.0 <= used <= 100.0:
            continue
        resets = datetime.fromtimestamp(resets_epoch, timezone.utc)
        if resets > observed:
            found.append(_obs(slot, 100.0 - used, observed, resets))
    return found


def agy_observations(payload: dict[str, Any], now: datetime) -> list[dict[str, Any]]:
    groups = payload.get("command", {}).get("data", {}).get("groups", [])
    found = []
    for group in groups:
        if group.get("name") != AGY_GROUP:
            continue
        for bucket in group.get("buckets", []):
            names = AGY_WINDOWS.get(bucket.get("id"))
            fraction = _number(bucket.get("remaining_fraction"))
            if not names or fraction is None or not 0.0 <= fraction <= 1.0:
                continue
            resets = _parse(bucket["reset_time"])
            if resets > now:
                found += [_obs(name, fraction * 100.0, now, resets) for name in names]
    return found


def _run_agy() -> dict[str, Any]:
    result = subprocess.run(["agy", "usage", "--json"], capture_output=True, text=True, timeout=30, check=True)
    payload = json.loads(result.stdout)
    if payload.get("status") != "SUCCESS" or payload.get("usage", {}).get("total_tokens", 1) != 0:
        raise ValueError("agy usage did not return a zero-inference success")
    return payload


def _record(state_dir: Path, route: str, source: str, found: list[dict[str, Any]]) -> list[dict[str, Any]]:
    recorded = []
    for obs in found:
        try:
            coord.record_observation(
                state_dir, route, obs["window"], obs["remaining_pct"], obs["observed_at"], obs["expires_at"],
                source, reset_at=obs["reset_at"], reliability="verified_local", monotonic_within_reset=True,
            )
        except ValueError:
            continue
        recorded.append(obs)
    return recorded


def refresh(
    state_dir: Path, sessions: Path, now: datetime, run_agy: Callable[[], dict[str, Any]] = _run_agy,
) -> dict[str, Any]:
    report: dict[str, Any] = {}
    report[CODEX_ROUTE] = _record(state_dir, CODEX_ROUTE, CODEX_SOURCE, codex_observations(sessions, now))
    if coord.evaluate_route(state_dir, AGY_ROUTE, "checkpoint")["state"] == "blocked":
        report[AGY_ROUTE] = "skipped: latched, no status checks until a human reactivates it"
    else:
        try:
            report[AGY_ROUTE] = _record(state_dir, AGY_ROUTE, AGY_SOURCE, agy_observations(run_agy(), now))
        except (OSError, ValueError, KeyError, subprocess.SubprocessError) as exc:
            report[AGY_ROUTE] = f"unavailable: {type(exc).__name__}"
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Refresh peer quota telemetry from local, zero-inference sources.")
    parser.add_argument("--state-dir", type=Path, default=None)
    parser.add_argument("--codex-sessions", type=Path, default=Path.home() / ".codex" / "sessions")
    args = parser.parse_args(argv)
    state_dir = args.state_dir or coord.default_state_dir(Path(__file__).resolve().parents[1])
    report = refresh(state_dir, args.codex_sessions, datetime.now(timezone.utc))
    print(json.dumps({"at": _iso(datetime.now(timezone.utc)), "recorded": report}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
