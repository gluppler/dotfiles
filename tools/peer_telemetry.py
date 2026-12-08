#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from datetime import datetime, timezone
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
    try:
        lines = log.read_text("utf-8", errors="replace").splitlines()
    except OSError:
        return None
    for line in reversed(lines):
        if '"rate_limits"' not in line:
            continue
        try:
            event = json.loads(line)
            limits = event["payload"]["rate_limits"]
            if isinstance(limits, dict) and isinstance(limits.get("primary"), dict):
                return _parse(event["timestamp"]), limits
        except (ValueError, KeyError, TypeError, AttributeError):
            continue
    return None


def _mtime(path: Path) -> float:
    try:
        return path.stat().st_mtime
    except OSError:
        return 0.0


def codex_observations(sessions: Path, now: datetime) -> list[dict[str, Any]]:
    logs = sorted(sessions.glob("*/*/*/rollout-*.jsonl"), key=_mtime, reverse=True)[:5]
    readings = [r for r in (_latest_rate_limits(log) for log in logs) if r and r[0] <= now]
    if not readings:
        return []
    observed, limits = max(readings, key=lambda r: r[0])
    if not observed <= now or now - observed >= MAX_FRESHNESS:
        return []
    found = []
    for slot in CODEX_SLOTS:
        entry = limits.get(slot) if isinstance(limits, dict) else None
        if not isinstance(entry, dict):
            continue
        used, resets_epoch = _number(entry.get("used_percent")), _number(entry.get("resets_at"))
        if used is None or resets_epoch is None or not 0.0 <= used <= 100.0:
            continue
        try:
            resets = datetime.fromtimestamp(resets_epoch, timezone.utc)
        except (OverflowError, OSError, ValueError):
            continue
        if resets > observed:
            found.append(_obs(slot, 100.0 - used, observed, resets))
    return found


def agy_observations(payload: dict[str, Any], now: datetime) -> list[dict[str, Any]]:
    groups = ((payload.get("command") or {}).get("data") or {}).get("groups") or []
    found = []
    for group in groups:
        if group.get("name") != AGY_GROUP:
            continue
        for bucket in group.get("buckets", []):
            names = AGY_WINDOWS.get(bucket.get("id"))
            fraction = _number(bucket.get("remaining_fraction"))
            if not names or fraction is None or not 0.0 <= fraction <= 1.0:
                continue
            try:
                resets = _parse(bucket["reset_time"])
            except (KeyError, TypeError, ValueError):
                continue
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
        except ValueError as exc:
            recorded.append({"window": obs["window"], "rejected": str(exc)})
            continue
        recorded.append(obs)
    return recorded


def refresh(
    state_dir: Path, sessions: Path, now: datetime, run_agy: Callable[[], dict[str, Any]] = _run_agy,
) -> dict[str, Any]:
    sources = {
        CODEX_ROUTE: (CODEX_SOURCE, lambda: codex_observations(sessions, now), _latched),
        AGY_ROUTE: (AGY_SOURCE, lambda: agy_observations(run_agy(), now), lambda d, r: _blocked(d, r, now)),
    }
    report: dict[str, Any] = {}
    for route, (source, read, stopped) in sources.items():
        if stopped(state_dir, route):
            report[route] = ("skipped: latched, no reads recorded until a human reactivates it" if _latched(state_dir, route)
                             else "skipped: blocked, no status reads until the route or its pool clears")
            continue
        try:
            report[route] = _record(state_dir, route, source, read())
        except (OSError, ValueError, KeyError, TypeError, AttributeError, subprocess.SubprocessError) as exc:
            report[route] = f"unavailable: {type(exc).__name__}"
    return report


def _blocked(state_dir: Path, route: str, now: datetime) -> bool:
    return coord.evaluate_route(state_dir, route, "checkpoint", now_iso=now.isoformat())["state"] in {"blocked", "unknown_route"}


def _latched(state_dir: Path, route: str) -> bool:
    with coord._state_lock(state_dir):
        entry = coord._load_state(state_dir)["routes"].get(route)
    return entry is None or bool(entry.get("latched_block")) or entry.get("availability") in coord.HARD_BLOCKS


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
