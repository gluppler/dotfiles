#!/usr/bin/env python3
from __future__ import annotations

import argparse
import heapq
import json
import os
import stat
import subprocess
import sys
from contextlib import ExitStack, contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Iterator

sys.path.insert(0, str(Path(__file__).resolve().parent))
import coord
from claude_statusline import MAX_FRESHNESS, _iso, _number

CODEX_ROUTE = "codex:current-codex-session"
CODEX_SOURCE = "Codex session token_count rate_limits (local log read)"
CODEX_SLOTS = ("primary", "secondary")
CODEX_TAIL_BYTES = 2 << 20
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


@contextmanager
def _directory(name: str | Path, parent: int | None = None) -> Iterator[int]:
    fd = os.open(name, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=parent)
    try:
        yield fd
    finally:
        os.close(fd)


def _recent_rollouts(root: int) -> tuple[list[tuple[int, tuple[str, ...], os.stat_result]], bool]:
    recent = []
    incomplete = False

    def scan(folder: int, parts: tuple[str, ...]) -> None:
        nonlocal incomplete
        with os.scandir(folder) as entries:
            for entry in entries:
                try:
                    if len(parts) < 3:
                        if entry.is_dir(follow_symlinks=False):
                            with _directory(entry.name, folder) as child:
                                scan(child, (*parts, entry.name))
                    elif entry.name.startswith("rollout-") and entry.name.endswith(".jsonl"):
                        info = entry.stat(follow_symlinks=False)
                        if stat.S_ISREG(info.st_mode):
                            heapq.heappush(recent, (info.st_mtime_ns, (*parts, entry.name), info))
                            if len(recent) > 5:
                                heapq.heappop(recent)
                except OSError:
                    incomplete = True

    try:
        scan(root, ())
    except OSError:
        incomplete = True
    return recent, incomplete


def _read_rollout(
    root: int, parts: tuple[str, ...], expected: os.stat_result, now: datetime,
) -> tuple[tuple[datetime, dict[str, Any]] | None, bool]:
    with ExitStack() as stack:
        for name in parts[:-1]:
            root = stack.enter_context(_directory(name, root))
        fd = os.open(parts[-1], os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=root)
        stack.callback(os.close, fd)
        info = os.fstat(fd)
        if not stat.S_ISREG(info.st_mode) or not os.path.samestat(info, expected):
            raise OSError("rollout changed during discovery")
        count = min(info.st_size, CODEX_TAIL_BYTES + 1)
        data = os.pread(fd, count, info.st_size - count)
    short = len(data) != count or info.st_size < expected.st_size
    return _latest_rate_limits(data, count > CODEX_TAIL_BYTES, now), short


def _latest_rate_limits(data: bytes, clipped: bool, now: datetime) -> tuple[datetime, dict[str, Any]] | None:
    start = data.find(b"\n") + 1 if clipped else 0
    end = data.rfind(b"\n", start)
    while end > start and (marker := data.rfind(b'"rate_limits"', start, end)) >= start:
        line_start = max(start, data.rfind(b"\n", start, marker) + 1)
        line_end = data.find(b"\n", marker, end + 1)
        end = line_start - 1
        try:
            event = json.loads(data[line_start:line_end])
            payload = event["payload"]
            limits = payload["rate_limits"]
            if (event["type"] != "event_msg" or payload["type"] != "token_count"
                    or not isinstance(limits, dict) or limits.get("limit_id") != "codex"
                    or not isinstance(limits.get("primary"), dict)):
                continue
            timestamp = event["timestamp"]
            if isinstance(timestamp, str):
                observed = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
                if observed.tzinfo is not None and observed <= now:
                    return observed.astimezone(timezone.utc), limits
        except (ValueError, KeyError, TypeError, OverflowError, RecursionError):
            continue
    if clipped:
        raise ValueError("no Codex reading within rollout limit")
    return None


def _codex_window(slot: str, entry: Any, observed: datetime) -> dict[str, Any]:
    if not isinstance(entry, dict):
        raise ValueError
    used, epoch = _number(entry.get("used_percent")), _number(entry.get("resets_at"))
    if used is None or epoch is None or not 0.0 <= used <= 100.0:
        raise ValueError
    resets = datetime.fromtimestamp(epoch, timezone.utc)
    if resets <= observed:
        raise ValueError
    return _obs(slot, 100.0 - used, observed, resets)


def _shutdown_limit(now: datetime) -> float:
    return min(5.0, coord.work_quota_floor(now, CODEX_ROUTE))


def _codex_sample(sessions: Path, now: datetime) -> tuple[list[dict[str, Any]], bool]:
    found = []
    try:
        with _directory(sessions) as root:
            recent, incomplete = _recent_rollouts(root)
            for _, parts, info in recent:
                try:
                    reading, short = _read_rollout(root, parts, info, now)
                    incomplete |= short
                except (OSError, ValueError):
                    incomplete = True
                    continue
                if not reading or now - reading[0] >= MAX_FRESHNESS:
                    continue
                observed, limits = reading
                for slot in CODEX_SLOTS:
                    if slot == "secondary" and limits.get(slot) is None:
                        continue
                    try:
                        found.append(_codex_window(slot, limits.get(slot), observed))
                    except (OverflowError, OSError, ValueError):
                        incomplete = True
    except OSError:
        incomplete = True
    stamp = _iso(now)
    latest = max((o["observed_at"] for o in found), default=None)
    selected = [o for o in found if o["observed_at"] == latest]
    if not incomplete and all(o["expires_at"] > stamp for o in selected):
        readings = []
        for slot in CODEX_SLOTS:
            window = [o for o in selected if o["window"] == slot]
            minimum = min((o["remaining_pct"] for o in window), default=None)
            readings.extend(o for o in window if o["remaining_pct"] == minimum)
        return readings, False
    ceiling = _shutdown_limit(now)
    restrictive = [o for o in found if o["remaining_pct"] <= ceiling and o["expires_at"] > stamp]
    return sorted(restrictive, key=lambda o: o["remaining_pct"]), True


def codex_observations(sessions: Path, now: datetime) -> list[dict[str, Any]]:
    return _codex_sample(sessions, now)[0]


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


def _record(
    state_dir: Path, route: str, source: str, found: list[dict[str, Any]], incomplete_at: datetime | None = None,
) -> list[dict[str, Any]]:
    recorded = []
    with coord._state_lock(state_dir):
        state = coord._load_state(state_dir)
        entry = state["routes"].get(route)
        if not entry or entry.get("latched_block") or entry.get("availability") in coord.HARD_BLOCKS:
            return []
        changed = False

        def expire_above(limit: float, at: datetime, window: str | None = None) -> None:
            nonlocal changed
            for old in entry.get("observations", []):
                if (old.get("source") == source and old.get("reliability") == "verified_local"
                        and (window is None or old["window"] == window)
                        and old["remaining_pct"] > limit
                        and _parse(old["observed_at"]) <= at < _parse(old["expires_at"])):
                    old["expires_at"] = _iso(at)
                    changed = True

        for obs in found:
            try:
                changed |= coord._record_observation(
                    state, route, source=source, reliability="verified_local", monotonic_within_reset=True, **obs,
                )
            except ValueError:
                if route == CODEX_ROUTE and obs["remaining_pct"] <= coord.DRAIN_QUOTA_PCT:
                    expire_above(obs["remaining_pct"], _parse(obs["observed_at"]), obs["window"])
                continue
            recorded.append(obs)
            if entry.get("latched_block"):
                break
        if incomplete_at:
            expire_above(_shutdown_limit(incomplete_at), incomplete_at)
        if changed:
            coord._save_state(state_dir, state)
    return recorded


def refresh(
    state_dir: Path, sessions: Path, now: datetime, run_agy: Callable[[], dict[str, Any]] = _run_agy,
) -> dict[str, Any]:
    sources = {
        CODEX_ROUTE: (CODEX_SOURCE, lambda: _codex_sample(sessions, now), _latched),
        AGY_ROUTE: (AGY_SOURCE, lambda: (agy_observations(run_agy(), now), False), lambda d, r: _blocked(d, r, now)),
    }
    report: dict[str, Any] = {}
    for route, (source, read, stopped) in sources.items():
        if stopped(state_dir, route):
            report[route] = ("skipped: latched, no reads recorded until a human reactivates it" if _latched(state_dir, route)
                             else "skipped: blocked, no status reads until the route or its pool clears")
            continue
        try:
            found, incomplete = read()
            report[route] = _record(state_dir, route, source, found, now if incomplete else None)
        except (OSError, ValueError, KeyError, TypeError, AttributeError, subprocess.SubprocessError) as exc:
            report[route] = f"unavailable: {type(exc).__name__}"
    return report


def _blocked(state_dir: Path, route: str, now: datetime) -> bool:
    decision = coord.evaluate_route(state_dir, route, "checkpoint", now_iso=now.isoformat())
    return decision["state"] in {"blocked", "unknown_route"} or decision.get("passive_recovery_only") is True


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
