#!/usr/bin/env python3
"""Shared local coordination, quota circuit breaker, checkpoints, and main integration."""

from __future__ import annotations

import argparse
import contextlib
import fcntl
import json
import math
import os
import re
import subprocess
import sys
import tempfile
import uuid
from contextvars import ContextVar
from datetime import datetime, timedelta, timezone
from hashlib import sha256
from pathlib import Path
from time import monotonic
from typing import Any, Callable, Iterator

HARD_BLOCKS = {
    "quota_exhausted",
    "paused_due_to_low_quota",
    "model_unavailable",
    "authentication_failed",
    "auth_failed",
    "provider_unavailable",
    "blocked_unverified_pool",
}
_submitting_local = ContextVar("submitting_local", default=False)
VALID_ACTIONS = {"work", "small_safe", "checkpoint", "review", "probe", "delegate", "wake"}
TRUSTED_RELIABILITIES = {"verified", "verified_local"}
SHA40_RE = re.compile(r"^[0-9a-f]{40}$")
DRAIN_QUOTA_PCT = 10.0
QUOTA_ALLOWANCE_END = datetime(2026, 12, 13, 15, 18, 55, tzinfo=timezone.utc)


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _parse_iso(ts: str) -> datetime:
    if ts.endswith("Z"):
        ts = ts[:-1] + "+00:00"
    dt = datetime.fromisoformat(ts)
    if dt.tzinfo is None:
        return dt.replace(tzinfo=timezone.utc)
    return dt


def work_quota_floor(now: datetime, route_id: str | None = None) -> float:
    if (route_id == "codex:current-codex-session"
            and _parse_iso("2026-12-17T08:13:20Z") <= now < _parse_iso("2026-12-17T16:00:00Z")):
        return 0
    if _parse_iso("2026-12-09") <= now < QUOTA_ALLOWANCE_END:
        return 0
    return DRAIN_QUOTA_PCT


def _route_pools(route: dict[str, Any]) -> set[str]:
    pools = set(route.get("quota_pools") or [])
    if route.get("native_pool"):
        pools.add(route["native_pool"])
    return pools


def _pid_alive(pid: int) -> bool:
    if pid <= 0:
        return False
    try:
        os.kill(pid, 0)
        return True
    except ProcessLookupError:
        return False
    except PermissionError:
        return True


def default_state_dir(repo_root: Path | None = None) -> Path:
    common = _git(repo_root or Path.cwd(), "rev-parse", "--path-format=absolute", "--git-common-dir")
    return Path(common).resolve() / "daily-driver-state"


STATE_JSON = json.JSONEncoder(indent=2, sort_keys=True, ensure_ascii=True)


def _json_bytes(data: Any) -> bytes:
    return (STATE_JSON.encode(data) + "\n").encode()


def _atomic_write_json(path: Path, data: Any) -> None:
    payload = _json_bytes(data)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=".tmp-", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(payload)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp, path)
        dir_fd = os.open(path.parent, os.O_RDONLY)
        try:
            os.fsync(dir_fd)
        finally:
            os.close(dir_fd)
    except Exception:
        Path(tmp).unlink(missing_ok=True)
        raise


@contextlib.contextmanager
def _flock_file(lock_path: Path) -> Iterator[None]:
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    fd = os.open(str(lock_path), os.O_CREAT | os.O_RDWR, 0o600)
    try:
        nested = os.environ.get("GIT_REFLOG_ACTION", "").startswith("coord-integrate ")
        fcntl.flock(fd, fcntl.LOCK_EX | (fcntl.LOCK_NB if nested else 0))
        yield
    finally:
        try:
            fcntl.flock(fd, fcntl.LOCK_UN)
        finally:
            os.close(fd)


@contextlib.contextmanager
def _state_lock(state_dir: Path) -> Iterator[None]:
    with _flock_file(state_dir / "state.lock"):
        yield


def _load_state(state_dir: Path) -> dict[str, Any]:
    spath = state_dir / "state.json"
    if not spath.is_file():
        raise RuntimeError(f"Coordination state not initialized at {spath}")
    data = json.loads(spath.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("version") != 1:
        raise RuntimeError("Incompatible or corrupt coordination state")
    return data


def _save_state(state_dir: Path, state: dict[str, Any]) -> None:
    _atomic_write_json(state_dir / "state.json", state)


def _route_id_from_seed(entry: dict[str, Any]) -> str:
    peer = str(entry.get("peer", "unknown")).lower()
    harness = str(entry.get("harness", "unknown")).lower().replace(" ", "-")
    sess = entry.get("session")
    if sess:
        return f"{peer}:{harness}:{sess}"
    return f"{peer}:{harness}"


def init_state(
    state_dir: Path,
    seed_path: Path,
    spec_sha256: str | None = None,
    force: bool = False,
) -> dict[str, Any]:
    seed = json.loads(seed_path.read_text(encoding="utf-8"))
    with _state_lock(state_dir):
        spath = state_dir / "state.json"
        if spath.exists():
            if not force:
                return _load_state(state_dir)
            cur = _load_state(state_dir)
            if cur.get("integration_lock") is not None:
                raise RuntimeError("Cannot re-initialize state while integration_lock is active")
        routes: dict[str, Any] = {}
        for entry in seed.get("routes", []):
            rid = _route_id_from_seed(entry)
            avail = entry.get("availability", "unknown")
            latched = avail if avail in HARD_BLOCKS else None
            pools = list(entry.get("quota_pools") or [])
            if entry.get("native_pool") and entry["native_pool"] not in pools:
                pools.append(entry["native_pool"])
            routes[rid] = {
                "route_id": rid,
                "peer": entry.get("peer"),
                "harness": entry.get("harness"),
                "provider": entry.get("provider"),
                "account_scope": entry.get("account_scope"),
                "model": entry.get("model"),
                "quota_pools": pools,
                "native_pool": entry.get("native_pool"),
                "session": entry.get("session"),
                "activity": entry.get("activity", "unknown"),
                "availability": avail,
                "latched_block": latched,
                "block_scope": entry.get("block_scope"),
                "reset_timezone_verified": entry.get("reset_timezone_verified"),
                "reactivation_required": entry.get("reactivation_required", False),
                "context_exhausted": False,
                "observations": entry.get("observations", []),
                "in_flight_requests": [],
                "consumed_auth_tokens": [],
                "source": entry.get("source"),
                "reported_reset_local": entry.get("reported_reset_local"),
            }
        state = {
            "version": 1,
            "initialized_at": _now_iso(),
            "spec_sha256": spec_sha256,
            "routes": routes,
            "tasks": {},
            "integration_lock": None,
            "reservations": {},
            "checkpoints": {},
        }
        _save_state(state_dir, state)
        return state


def record_observation(
    state_dir: Path,
    route_id: str,
    window: str,
    remaining_pct: float,
    observed_at: str,
    expires_at: str,
    source: str,
    reset_at: str | None = None,
    reliability: str = "verified",
    monotonic_within_reset: bool = False,
) -> dict[str, Any]:
    with _state_lock(state_dir):
        state = _load_state(state_dir)
        if _record_observation(
            state, route_id, window, remaining_pct, observed_at, expires_at,
            source, reset_at, reliability, monotonic_within_reset,
        ):
            _save_state(state_dir, state)
        return state["routes"][route_id]


def _record_observation(
    state: dict[str, Any],
    route_id: str,
    window: str,
    remaining_pct: float,
    observed_at: str,
    expires_at: str,
    source: str,
    reset_at: str | None,
    reliability: str,
    monotonic_within_reset: bool,
    *,
    redraw: bool = False,
) -> bool:
    val = float(remaining_pct)
    if not math.isfinite(val) or val < 0.0 or val > 100.0:
        raise ValueError(f"Invalid remaining_pct: {remaining_pct}")
    obs_dt = _parse_iso(observed_at)
    if route_id not in state["routes"]:
        raise KeyError(f"Unknown route: {route_id}")
    route = state["routes"][route_id]
    trusted = reliability in TRUSTED_RELIABILITIES
    obs = []
    for prev in route.get("observations", []):
        previous_trusted = prev.get("reliability") in TRUSTED_RELIABILITIES
        if prev.get("window") != window or previous_trusted != trusted:
            obs.append(prev)
            continue
        if not prev.get("observed_at"):
            continue
        previous_at = _parse_iso(prev["observed_at"])
        if obs_dt < previous_at:
            raise ValueError(f"Stale observation rejected for {route_id}/{window}")
        previous_val = float(prev["remaining_pct"])
        same_window = redraw
        if monotonic_within_reset and reset_at and prev.get("reset_at"):
            previous_reset = _parse_iso(prev["reset_at"])
            reported_reset = _parse_iso(reset_at)
            if reported_reset < previous_reset:
                local_codex = (
                    route_id == "codex:current-codex-session"
                    and reliability == prev.get("reliability") == "verified_local"
                    and source == prev.get("source")
                )
                tolerance = timedelta(seconds=2 if local_codex else 1)
                if previous_reset - reported_reset > tolerance or obs_dt >= reported_reset:
                    if not redraw or val >= previous_val or obs_dt >= reported_reset:
                        raise ValueError(f"Older reset window rejected for {route_id}/{window}")
                    expires_at = observed_at
                reset_at = prev["reset_at"]
            same_window = obs_dt < previous_reset or reported_reset == previous_reset
            if redraw and obs_dt < previous_reset < reported_reset and val >= previous_val:
                prev["reset_at"] = reset_at
                return True
        if same_window:
            if val > previous_val:
                raise ValueError(f"Remaining rose within one reset window for {route_id}/{window}")
            if redraw and val == previous_val:
                return False
        if obs_dt == previous_at:
            if previous_val == val:
                return False
            obs.append(prev)
    obs.append(
        {
            "window": window,
            "remaining_pct": val,
            "observed_at": observed_at,
            "expires_at": expires_at,
            "reset_at": reset_at,
            "source": source,
            "reliability": reliability,
        }
    )
    route["observations"] = obs
    if val <= 0.0:
        _trip_in_state(state, "route", route_id, "quota_exhausted", source, at=observed_at)
    return True


def _matches_scope(route: dict[str, Any], scope_type: str, scope_id: str | None) -> bool:
    if scope_id is None:
        return False
    if scope_type == "route":
        return route["route_id"] == scope_id
    if scope_type == "pool":
        return scope_id in _route_pools(route)
    if scope_type == "provider":
        return route.get("provider") == scope_id
    if scope_type == "account":
        return route.get("account_scope") == scope_id
    if scope_type == "peer":
        return route.get("peer") == scope_id
    return False


def _shared_quota_routes(routes: dict[str, Any], route: dict[str, Any]) -> list[dict[str, Any]]:
    pools = _route_pools(route)
    return [route] + [other for other in routes.values() if other is not route and _route_pools(other) & pools]


def _in_flight_route(routes: dict[str, Any], route: dict[str, Any]) -> str | None:
    return next((peer["route_id"] for peer in _shared_quota_routes(routes, route) if peer.get("in_flight_requests")), None)


def _correlates_fail_closed(a: dict[str, Any], b: dict[str, Any]) -> bool:
    if _route_pools(a) & _route_pools(b):
        return True
    a_unknown = a.get("account_scope") is None or not _route_pools(a)
    b_unknown = b.get("account_scope") is None or not _route_pools(b)
    if (a_unknown or b_unknown) and (
        (a.get("peer") and a.get("peer") == b.get("peer"))
        or (a.get("provider") and a.get("provider") == b.get("provider"))
    ):
        return True
    return False


def _trip_in_state(
    state: dict[str, Any],
    scope_type: str,
    scope_id: str,
    reason: str,
    source: str,
    at: str | None = None,
) -> list[str]:
    ts = at or _now_iso()
    matched = [r for r in state["routes"].values() if _matches_scope(r, scope_type, scope_id)]
    affected: list[str] = []
    for rid, route in state["routes"].items():
        if _matches_scope(route, scope_type, scope_id) or any(
            _correlates_fail_closed(m, route) for m in matched
        ):
            route["latched_block"] = reason
            route["availability"] = reason
            route["activity"] = "paused"
            route["block_source"] = source
            route["blocked_at"] = ts
            route["block_generation"] = uuid.uuid4().hex
            affected.append(rid)
    return sorted(affected)


def trip_circuit_breaker(
    state_dir: Path,
    scope_type: str,
    scope_id: str,
    reason: str,
    source: str,
    at: str | None = None,
) -> list[str]:
    with _state_lock(state_dir):
        state = _load_state(state_dir)
        affected = _trip_in_state(state, scope_type, scope_id, reason, source, at)
        _save_state(state_dir, state)
        return affected


def set_context_state(state_dir: Path, route_id: str, exhausted: bool) -> dict[str, Any]:
    with _state_lock(state_dir):
        state = _load_state(state_dir)
        route = state["routes"][route_id]
        route["context_exhausted"] = bool(exhausted)
        _save_state(state_dir, state)
        return route


def _verified_recovery(route: dict[str, Any], now: datetime) -> tuple[datetime | None, datetime]:
    timestamp = route.get("reactivated_at")
    authorization = route.get("last_auth_source")
    if not timestamp or not authorization or authorization != route.get("reactivation_source"):
        return None, now
    recovered_at = _parse_iso(timestamp)
    if route.get("blocked_at") and recovered_at <= _parse_iso(route["blocked_at"]):
        return None, now
    verified_at, deadline = None, now
    for observation in route.get("observations", []):
        if observation.get("reliability") not in TRUSTED_RELIABILITIES:
            continue
        observed_at = observation.get("observed_at")
        expires_at = observation.get("expires_at")
        if observed_at and expires_at:
            observed, expires = _parse_iso(observed_at), _parse_iso(expires_at)
            if recovered_at <= observed <= now and observed < expires:
                verified_at = recovered_at
                deadline = max(deadline, expires)
    return verified_at, deadline


def _superseded_sibling_quota_block(
    route: dict[str, Any], other: dict[str, Any], recovered_at: datetime | None,
) -> bool:
    if not recovered_at or not other.get("blocked_at"):
        return False
    if (other.get("latched_block") or other.get("availability")) != "quota_exhausted":
        return False
    account = route.get("account_scope")
    if (account and account == other.get("account_scope")) or _route_pools(route) & _route_pools(other):
        return False
    return _parse_iso(other["blocked_at"]) < recovered_at


def _evaluate_in_state(
    state: dict[str, Any],
    route_id: str,
    action: str,
    estimated_cost_pct: float = 0.0,
    now_iso: str | None = None,
) -> dict[str, Any]:
    if action not in VALID_ACTIONS:
        return {"allowed": False, "state": "invalid_action", "reason": f"Unknown action: {action}"}
    cost = float(estimated_cost_pct)
    if not math.isfinite(cost) or cost < 0.0:
        return {"allowed": False, "state": "invalid_cost", "reason": f"Invalid cost: {estimated_cost_pct}"}
    if route_id not in state["routes"]:
        return {"allowed": False, "state": "unknown_route", "reason": f"Unknown route {route_id}"}
    route = state["routes"][route_id]
    now_dt = _parse_iso(now_iso or _now_iso())

    if route.get("latched_block") or route.get("availability") in HARD_BLOCKS:
        reason = route.get("latched_block") or route.get("availability")
        return {"allowed": False, "state": "blocked", "reason": f"Latched block: {reason}"}

    if route.get("context_exhausted"):
        return {
            "allowed": action == "checkpoint",
            "state": "context_exhausted",
            "reason": "Context exhausted; only checkpoint permitted",
        }

    if action == "probe":
        return {"allowed": False, "state": "blocked", "reason": "Automatic probing is prohibited"}

    recovered_at, recovery_until = _verified_recovery(route, now_dt)
    expiries = []
    passive = False
    for other in state["routes"].values():
        if other["route_id"] != route_id and _correlates_fail_closed(route, other):
            if other.get("latched_block") or other.get("availability") in HARD_BLOCKS:
                if _superseded_sibling_quota_block(route, other, recovered_at):
                    passive = recovery_until <= now_dt
                    expiries.append(recovery_until)
                    continue
                return {
                    "allowed": False,
                    "state": "blocked",
                    "reason": f"Correlated scope blocked via {other['route_id']}",
                }

    if route.get("native_pool") is None and action == "delegate":
        return {
            "allowed": False,
            "state": "unverified_pool",
            "reason": "Native subagent quota pool unverified",
        }

    peer_routes = _shared_quota_routes(state["routes"], route)

    by_win_latest: dict[str, tuple[datetime, list[dict[str, Any]]]] = {}
    for cand in peer_routes if not passive else ():
        for obs in cand.get("observations", []):
            obs_t = obs.get("observed_at")
            if not obs_t or obs.get("reliability") not in TRUSTED_RELIABILITIES:
                continue
            observed = _parse_iso(obs_t)
            if observed > now_dt:
                return {
                    "allowed": action == "checkpoint",
                    "state": "contradictory_telemetry",
                    "reason": "Observation timestamp is in the future",
                }
            window = str(obs.get("window"))
            latest = by_win_latest.get(window)
            if latest is None or observed > latest[0]:
                by_win_latest[window] = (observed, [obs])
            elif observed == latest[0]:
                latest[1].append(obs)

    if passive or not by_win_latest:
        return {
            "allowed": action == "checkpoint",
            "state": "missing_or_stale_telemetry",
            "reason": "No fresh trusted telemetry available; automated work denied",
            "passive_recovery_only": passive,
        }

    scoped_routes = {peer["route_id"] for peer in peer_routes}
    charges = []
    for entry in state["reservations"].values():
        debit = entry.get("estimated_cost_pct", 0.0)
        if not debit or entry.get("route_id") not in scoped_routes:
            continue
        at = entry.get("settled_at") or entry.get("reconciled_at")
        if not at and entry["status"] != "reserved":
            at = entry["created_at"]
        charges.append((_parse_iso(at) if at else None, debit))
    remaining = []
    for win, (observed, samples) in by_win_latest.items():
        vals = {float(obs["remaining_pct"]) for obs in samples}
        if len(vals) > 1:
            return {
                "allowed": action == "checkpoint",
                "state": "contradictory_telemetry",
                "reason": f"Contradictory values for window {win} at same timestamp",
            }
        expiry = max((_parse_iso(obs["expires_at"]) for obs in samples if obs.get("expires_at")), default=now_dt)
        if expiry <= now_dt:
            return {
                "allowed": action == "checkpoint",
                "state": "missing_or_stale_telemetry",
                "reason": f"Latest trusted observation expired for window {win}",
            }
        expiries.append(expiry)
        remaining.append(vals.pop() - sum(debit for at, debit in charges if at is None or at >= observed))

    effective = max(0.0, min(remaining))
    projected = effective - cost

    quota = {"effective_remaining_pct": effective}
    if effective == 0:
        return dict(quota, allowed=False, state="blocked", reason="Effective quota exhausted (0%)")
    allowance_route = route_id if action in {"work", "review", "delegate"} else None
    temporary_allowance = work_quota_floor(now_dt, allowance_route) == 0 and route.get("availability") == "available"
    if temporary_allowance:
        if projected < 0:
            return dict(quota, allowed=False, state="insufficient_quota", reason="Estimated cost exceeds allowance")
        if action == "wake" and projected <= DRAIN_QUOTA_PCT:
            expiries.append(QUOTA_ALLOWANCE_END)
    elif projected <= 5:
        return dict(quota, allowed=action == "checkpoint", state="checkpointing", reason="At or below 5% shutdown reserve")
    elif projected <= DRAIN_QUOTA_PCT:
        return dict(quota, allowed=action in {"small_safe", "checkpoint"}, state="draining",
                    reason="Drain mode (<=10% and >5%): only small_safe or checkpoint permitted")
    return dict(quota, allowed=True, state="available", fresh_until=min(expiries).isoformat(),
                reason="Eligible within quota thresholds")


def evaluate_route(
    state_dir: Path,
    route_id: str,
    action: str,
    estimated_cost_pct: float = 0.0,
    now_iso: str | None = None,
) -> dict[str, Any]:
    with _state_lock(state_dir):
        state = _load_state(state_dir)
        return _evaluate_in_state(state, route_id, action, estimated_cost_pct, now_iso)


def reconcile_in_flight(state_dir: Path, now_iso: str | None = None) -> list[str]:
    cleared: list[str] = []
    with _state_lock(state_dir):
        now_dt = _parse_iso(now_iso or _now_iso())
        state = _load_state(state_dir)
        for route in state["routes"].values():
            kept: list[Any] = []
            for entry in route.get("in_flight_requests", []):
                rid = entry["request_id"] if isinstance(entry, dict) else entry
                pid = entry.get("pid", 0) if isinstance(entry, dict) else 0
                exp = entry.get("expires_at") if isinstance(entry, dict) else None
                expired = bool(exp and _parse_iso(exp) <= now_dt)
                dead = bool(pid and not _pid_alive(int(pid)))
                if expired or dead or not isinstance(entry, dict):
                    cleared.append(rid)
                    if rid in state["reservations"] and state["reservations"][rid]["status"] == "reserved":
                        reservation = state["reservations"][rid]
                        latest = max(
                            (_parse_iso(sample["observed_at"])
                             for peer in _shared_quota_routes(state["routes"], route)
                             for sample in peer.get("observations", [])
                             if sample.get("reliability") in TRUSTED_RELIABILITIES and sample.get("observed_at")),
                            default=now_dt,
                        )
                        reservation["status"] = "uncertain"
                        reservation["reconciled_at"] = max(now_dt, latest).isoformat()
                else:
                    kept.append(entry)
            route["in_flight_requests"] = kept
        _save_state(state_dir, state)
    return cleared


def dispatch(
    state_dir: Path,
    request_id: str,
    route_id: str,
    action: str,
    transport_fn: Callable[[dict[str, Any]], dict[str, Any]],
    expected_session: str | None = None,
    transport_kind: str = "local",
    estimated_cost_pct: float = 0.0,
    now_iso: str | None = None,
    lease_seconds: int = 300,
) -> dict[str, Any]:
    """Serialize only bounded local acceptance callbacks with quota updates."""
    if transport_kind != "local":
        return {
            "dispatched": False,
            "reason": f"Transport {transport_kind} is disabled due to unbound identity resolution",
        }
    if _submitting_local.get():
        return {"dispatched": False, "reason": "Concurrent dispatch denied during local acceptance"}
    cost = float(estimated_cost_pct)
    if not math.isfinite(cost) or cost < 0.0:
        return {"dispatched": False, "reason": f"Invalid estimated_cost_pct: {estimated_cost_pct}"}

    with _state_lock(state_dir):
        now_dt = _parse_iso(now_iso or _now_iso())
        started = monotonic() if cost > 0.0 and now_iso is None else None
        exp_iso = (now_dt + timedelta(seconds=lease_seconds)).isoformat()
        state = _load_state(state_dir)
        if request_id in state["reservations"]:
            prev = state["reservations"][request_id]
            return {
                "dispatched": False,
                "reason": f"Duplicate request_id {request_id} (status={prev.get('status')}); replay denied",
            }
        decision = _evaluate_in_state(state, route_id, action, cost, now_dt.isoformat())
        if not decision["allowed"]:
            return {"dispatched": False, "decision": decision, "reason": decision["reason"]}

        route = state["routes"][route_id]
        if expected_session is not None and route.get("session") != expected_session:
            return {
                "dispatched": False,
                "reason": f"Session binding mismatch: expected {expected_session}, got {route.get('session')}",
            }

        busy = _in_flight_route(state["routes"], route) if action != "checkpoint" else None
        if busy:
            return {
                "dispatched": False,
                "reason": f"Concurrent dispatch denied: overlapping pool already in flight on {busy}",
            }

        state["reservations"][request_id] = {
            "request_id": request_id,
            "route_id": route_id,
            "action": action,
            "status": "reserved",
            "estimated_cost_pct": cost,
            "created_at": now_dt.isoformat(),
        }
        route["in_flight_requests"].append(
            {
                "request_id": request_id,
                "pid": os.getpid(),
                "action": action,
                "expires_at": exp_iso,
            }
        )
        _save_state(state_dir, state)

        status = "uncertain"
        resp: dict[str, Any] = {}
        trip_reason: str | None = None
        caught_base: BaseException | None = None
        submission = _submitting_local.set(True)
        try:
            resp = transport_fn({"request_id": request_id, "route_id": route_id, "action": action})
            trip_reason = resp.get("trip_reason")
            status = "completed"
        except Exception as exc:
            resp = {"error": str(exc)}
        except BaseException as exc:
            resp = {"error": type(exc).__name__}
            caught_base = exc
        finally:
            _submitting_local.reset(submission)

        route["in_flight_requests"] = [
            e
            for e in route.get("in_flight_requests", [])
            if (e.get("request_id") if isinstance(e, dict) else e) != request_id
        ]
        state["reservations"][request_id]["status"] = status
        state["reservations"][request_id]["outcome"] = resp
        if cost > 0.0:
            settled_at = _parse_iso(now_iso or _now_iso())
            elapsed = monotonic() - started if started is not None else 0.0
            state["reservations"][request_id]["settled_at"] = max(
                settled_at, now_dt + timedelta(seconds=elapsed)
            ).isoformat()
        if trip_reason:
            norm = trip_reason if trip_reason in HARD_BLOCKS else "quota_exhausted"
            _trip_in_state(state, "route", route_id, norm, "transport_feedback", now_dt.isoformat())
        _save_state(state_dir, state)

    if caught_base is not None:
        raise caught_base
    return {"dispatched": status == "completed", "status": status, "outcome": resp}


def _recovery_routes(
    routes: dict[str, Any], route_id: str, clear_pool: bool
) -> dict[str, Any]:
    pools = _route_pools(routes[route_id]) if clear_pool else set()
    return {
        rid: route
        for rid, route in routes.items()
        if rid == route_id or pools & _route_pools(route)
    }


def _unblock_route(route: dict[str, Any], source: str, now_iso: str) -> None:
    route["latched_block"] = None
    route["availability"] = "available"
    route["activity"] = "available"
    route["block_generation"] = uuid.uuid4().hex
    route["reactivated_at"] = now_iso
    route["reactivation_source"] = source


def reactivate(
    state_dir: Path,
    route_id: str,
    mode: str,
    source: str,
    check_fn: Callable[[], bool] | None = None,
    auth_token: str | None = None,
    clear_pool: bool = False,
    now_iso: str | None = None,
) -> dict[str, Any]:
    if mode not in {"human_explicit", "trusted_recovery_event", "authorized_check"}:
        raise ValueError(f"Unsupported reactivation mode: {mode}")
    ts = now_iso or _now_iso()

    if mode == "authorized_check":
        if not auth_token:
            raise ValueError("authorized_check requires a non-empty single-use auth_token")
        with _state_lock(state_dir):
            state = _load_state(state_dir)
            route = state["routes"][route_id]
            consumed = route.setdefault("consumed_auth_tokens", [])
            if auth_token in consumed:
                return {"reactivated": False, "reason": "auth_token already consumed", "route": route}
            prior_reason = route.get("latched_block") or route.get("availability") or "quota_exhausted"
            if prior_reason not in HARD_BLOCKS:
                prior_reason = "quota_exhausted"
            pending_blocks = {
                rid: target.get("block_generation")
                for rid, target in _recovery_routes(state["routes"], route_id, clear_pool).items()
            }
            consumed.append(auth_token)
            route["last_auth_source"] = source
            _save_state(state_dir, state)

        passed = False
        try:
            passed = bool(check_fn()) if check_fn is not None else False
        except Exception:
            passed = False

        with _state_lock(state_dir):
            state = _load_state(state_dir)
            routes = _recovery_routes(state["routes"], route_id, clear_pool)
            if pending_blocks != {rid: target.get("block_generation") for rid, target in routes.items()}:
                return {
                    "reactivated": False,
                    "reason": "Quota block changed while recovery was pending",
                    "route": routes[route_id],
                }
            if not passed:
                _trip_in_state(state, "route", route_id, prior_reason, f"failed_check:{source}", at=ts)
                _save_state(state_dir, state)
                return {"reactivated": False, "route": state["routes"][route_id]}
            for route in routes.values():
                _unblock_route(route, source, ts)
            _save_state(state_dir, state)
            return {"reactivated": True, "route": routes[route_id]}

    with _state_lock(state_dir):
        state = _load_state(state_dir)
        routes = _recovery_routes(state["routes"], route_id, clear_pool)
        for route in routes.values():
            _unblock_route(route, source, ts)
        _save_state(state_dir, state)
        return {"reactivated": True, "route": routes[route_id]}


def claim_task(
    state_dir: Path,
    task_id: str,
    owner: str,
    spec_sha256: str,
    baseline_sha: str,
    description: str,
    *,
    repo: Path = Path("."),
) -> dict[str, Any]:
    with _flock_file(state_dir / "integration.lock"):
        primary = _primary_worktree(repo)
        baseline = _main_ref(primary)
        if baseline != baseline_sha:
            raise RuntimeError(f"Canonical main is {baseline}. Read its specification before claiming.")
        if _committed_spec(primary, baseline) != spec_sha256:
            raise RuntimeError("Committed constitution SHA-256 differs from the task claim")
        return _store_claim(state_dir, task_id, owner, spec_sha256, baseline, description)


def _store_claim(
    state_dir: Path, task_id: str, owner: str, spec_sha256: str, baseline_sha: str, description: str,
) -> dict[str, Any]:
    with _state_lock(state_dir):
        state = _load_state(state_dir)
        if state.get("spec_sha256") and state["spec_sha256"] != spec_sha256:
            raise RuntimeError(f"Spec mismatch: state={state['spec_sha256']}, claim={spec_sha256}")
        existing = state["tasks"].get(task_id)
        if existing and existing.get("status") == "integrated":
            raise RuntimeError(f"Task {task_id} is already integrated")
        if existing and existing.get("owner") not in {None, owner} and existing.get("status") != "unclaimed":
            raise RuntimeError(f"Task {task_id} already claimed by {existing['owner']}")
        task = {
            "task_id": task_id,
            "owner": owner,
            "spec_sha256": spec_sha256,
            "baseline_sha": baseline_sha,
            "description": description,
            "status": "claimed",
            "candidate_sha": None,
            "review_approved_sha": None,
            "reviewer": None,
            "integration_commit": None,
            "updated_at": _now_iso(),
        }
        if existing is not None:
            task["claim_id"] = uuid.uuid4().hex
        state["tasks"][task_id] = task
        _save_state(state_dir, state)
        return task


def _read_review_report(report_path: str | None, candidate_sha: str) -> tuple[str, str]:
    if not report_path:
        raise RuntimeError("Approval requires a review report file (--report)")
    try:
        path = Path(report_path).resolve(strict=True)
        if not path.is_file():
            raise RuntimeError("Approval requires a regular review report file")
        report = path.read_bytes()
    except OSError as exc:
        raise RuntimeError(f"Cannot read review report: {report_path}") from exc
    if candidate_sha.encode("ascii") not in report:
        raise RuntimeError("The review report must name the exact candidate SHA")
    return str(path), sha256(report).hexdigest()


def _require_review_report(task: dict[str, Any], candidate_sha: str) -> None:
    report_digest = task.get("review_report_sha256")
    if not report_digest:
        raise RuntimeError("Record approval again with a review report for the exact candidate")
    _, current_digest = _read_review_report(task.get("review_report_path"), candidate_sha)
    if current_digest != report_digest:
        raise RuntimeError("The review report changed after approval. Record a new independent approval")


def _require_candidate(sha: str) -> None:
    if not isinstance(sha, str) or not SHA40_RE.fullmatch(sha):
        raise ValueError("candidate_sha must be a 40-char hex SHA")


def record_review(
    state_dir: Path,
    task_id: str,
    candidate_sha: str,
    reviewer: str,
    verdict: str,
    report_path: str | None = None,
) -> dict[str, Any]:
    if verdict not in {"approved", "blocked"}:
        raise ValueError(f"Invalid review verdict: {verdict!r}")
    _require_candidate(candidate_sha)
    reviewer = reviewer.strip()
    if not reviewer:
        raise ValueError("Reviewer identity is required")
    with _state_lock(state_dir):
        state = _load_state(state_dir)
        if task_id not in state["tasks"]:
            raise KeyError(f"Unknown task: {task_id}")
        task = state["tasks"][task_id]
        if reviewer.casefold() == str(task.get("owner")).strip().casefold():
            raise RuntimeError("Self-approval prohibited: reviewer must differ from task owner")
        report_digest = None
        if verdict == "approved" or report_path:
            report_path, report_digest = _read_review_report(report_path, candidate_sha)
        task["reviewer"] = reviewer
        task["review_verdict"] = verdict
        task["reviewed_sha"] = candidate_sha if report_digest else None
        task["unreported_block_sha"] = None if report_digest else candidate_sha
        task["review_report_path"] = report_path
        task["review_report_sha256"] = report_digest
        task["review_approved_sha"] = candidate_sha if verdict == "approved" else None
        task["updated_at"] = _now_iso()
        _save_state(state_dir, state)
        return task


def transfer_task(
    state_dir: Path,
    task_id: str,
    new_owner: str,
    checkpoint_path: Path,
) -> dict[str, Any]:
    checkpoint_path = checkpoint_path.resolve()
    if not checkpoint_path.is_file():
        raise FileNotFoundError(f"Durable checkpoint required for transfer: {checkpoint_path}")
    cp = json.loads(checkpoint_path.read_text(encoding="utf-8"))
    if cp.get("task_id") != task_id:
        raise ValueError("Checkpoint task_id mismatch")
    with _state_lock(state_dir):
        state = _load_state(state_dir)
        if task_id not in state["tasks"]:
            raise KeyError(f"Unknown task: {task_id}")
        task = state["tasks"][task_id]
        if task.get("status") == "integrated":
            raise RuntimeError(f"Task {task_id} is already integrated")
        if not _checkpoint_matches_task(task, cp):
            raise RuntimeError(f"Checkpoint does not match the current claim for {task_id}")
        task["previous_owner"] = task.get("owner")
        task["owner"] = new_owner
        task["claim_id"] = uuid.uuid4().hex
        task["transferred_from_checkpoint"] = str(checkpoint_path)
        task.pop("checkpoint_path", None)
        task["updated_at"] = _now_iso()
        _save_state(state_dir, state)
        return task


def _checkpoint_matches_task(task: dict[str, Any], payload: dict[str, Any]) -> bool:
    owner = task.get("owner")
    peer = payload.get("agent_identity")
    return (
        isinstance(owner, str)
        and isinstance(peer, str)
        and owner.casefold() == peer.casefold()
        and task.get("baseline_sha") == payload.get("baseline_sha")
        and task.get("claim_id") == payload.get("claim_id")
    )


def write_checkpoint(state_dir: Path, payload: dict[str, Any]) -> Path:
    required = {
        "agent_identity",
        "harness",
        "model",
        "reasoning_effort",
        "quota_scope",
        "last_remaining_pct",
        "telemetry_timestamp",
        "shutdown_reason",
        "task_id",
        "worktree",
        "branch",
        "baseline_sha",
        "candidate_sha",
        "modified_files",
        "final_completed_edits",
        "incomplete_edits",
        "completed_requirements",
        "pending_requirements",
        "passed_validation",
        "failed_validation",
        "pending_validation",
        "pending_reviews",
        "known_defects",
        "blocking_dependencies",
        "next_actions",
        "task_ownership_status",
        "integration_ownership_status",
        "known_reset_information",
    }
    missing = sorted(required - set(payload.keys()))
    if missing:
        raise ValueError(f"Checkpoint missing required fields: {missing}")
    if payload["candidate_sha"] is not None:
        _require_candidate(payload["candidate_sha"])

    raw_peer = str(payload["agent_identity"]).lower()
    peer = re.sub(r"[^a-z0-9_-]+", "-", raw_peer).strip("-") or "peer"
    ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    suffix = uuid.uuid4().hex[:6]
    cp_path = (state_dir / "checkpoints" / f"{peer}-{ts}-{suffix}.json").resolve()

    with _state_lock(state_dir):
        state = _load_state(state_dir)
        route = state["routes"].get("codex:current-codex-session", {})
        thread = os.environ.get("CODEX_THREAD_ID")
        if (
            peer == "codex" and payload["quota_scope"] == route.get("route_id") and thread
            and route.get("latched_block") in {"quota_exhausted", "paused_due_to_low_quota"}
            and route.get("block_generation")
        ):
            payload = {
                **payload, "wake_thread": thread,
                "wake_block_generation": route["block_generation"],
            }
        _atomic_write_json(cp_path, payload)
        task = state["tasks"].get(payload["task_id"])
        if task and not _checkpoint_matches_task(task, payload):
            return cp_path
        state["checkpoints"][peer] = {
            "path": str(cp_path),
            "task_id": payload["task_id"],
            "recorded_at": _now_iso(),
        }
        if task and task.get("status") != "integrated":
            task["status"] = "checkpointed"
            task["checkpoint_path"] = str(cp_path)
            if payload.get("candidate_sha"):
                task["candidate_sha"] = payload["candidate_sha"]
        _save_state(state_dir, state)
    return cp_path


def _git(repo: Path, *args: str) -> str:
    result = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, errors="surrogateescape")
    if result.returncode:
        raise RuntimeError(f"git {args[0]} failed: {result.stderr.strip()}")
    return result.stdout.removesuffix("\n")


def _primary_worktree(repo: Path) -> Path:
    first = _git(repo, "worktree", "list", "--porcelain", "-z").partition("\0")[0]
    if not first.startswith("worktree "):
        raise RuntimeError("Unable to resolve primary worktree")
    return Path(first.removeprefix("worktree "))


def _main_ref(repo: Path) -> str:
    return _git(repo, "rev-parse", "--verify", "refs/heads/main")


def _committed_spec(repo: Path, commit: str) -> str:
    result = subprocess.run(["git", "-C", str(repo), "show", f"{commit}:docs/CONSTITUTION.md"], capture_output=True)
    if result.returncode:
        raise RuntimeError("Cannot resolve the specification from the locked main HEAD")
    return sha256(result.stdout).hexdigest()


def _ancestor(repo: Path, before: str, after: str) -> bool:
    result = subprocess.run(["git", "-C", str(repo), "merge-base", "--is-ancestor", before, after], capture_output=True)
    if result.returncode not in (0, 1):
        raise RuntimeError("Cannot verify Git ancestry")
    return result.returncode == 0


def _git_dir(repo: Path) -> Path:
    return Path(_git(repo, "rev-parse", "--absolute-git-dir"))


def _clean_main_head(main_wt: Path) -> str:
    branch = _git(main_wt, "branch", "--show-current")
    if branch != "main":
        raise RuntimeError(f"Primary worktree is on {branch!r}, expected 'main'")
    git_dir = _git_dir(main_wt)
    for marker in ("MERGE_HEAD", "CHERRY_PICK_HEAD", "REVERT_HEAD", "rebase-merge", "rebase-apply"):
        if (git_dir / marker).exists():
            raise RuntimeError(f"Main worktree has active {marker}; aborting integration")
    if _git(main_wt, "status", "--porcelain"):
        raise RuntimeError("Main worktree has uncommitted changes; aborting integration safely")
    return _git(main_wt, "rev-parse", "HEAD")


def _validate_integration_tree(main_wt: Path, main_head: str, candidate_sha: str) -> list[list[str]]:
    if __package__:
        from . import scratch
    else:
        import scratch

    def validate(tree: Path) -> list[list[str]]:
        def git_output(*args: str) -> str:
            result = run(["git", "-C", str(tree), *args], capture=True)
            result.check_returncode()
            return result.stdout

        test_dirs = [path for path in ("dev/tests", "tests") if (tree / path).is_dir()]
        if len(test_dirs) != 1:
            raise RuntimeError("Candidate must have exactly one test directory: dev/tests or tests")
        unit_tests = [
            "-c",
            "import sys, unittest\n"
            "suite = unittest.defaultTestLoader.discover(sys.argv[1])\n"
            "result = unittest.TextTestRunner(verbosity=0).run(suite)\n"
            "if result.testsRun == 0:\n"
            "    sys.exit('No unit tests ran')\n"
            "sys.exit(not result.wasSuccessful())",
            test_dirs[0],
        ]
        checks = [
            unit_tests,
            ["tools/check_policy.py", "--allow-missing-local-assets"],
            ["tools/check_size.py", "--mode", "head"],
            ["library/electronics-src/build.py", "--check"],
            ["library/notes-src/build.py", "--check"],
        ]
        if git_output("ls-tree", candidate_sha, "--", "tools/build_kh_mockups.py"):
            checks.append(["tools/build_kh_mockups.py", "--check"])
        for gate in (["tools/check_design.py"], ["tools/check_library.py", "--base", main_head]):
            if any(
                git_output("ls-tree", commit, "--", gate[0])
                for commit in (main_head, candidate_sha)
            ):
                checks.append(gate)
        for args in checks:
            result = run([sys.executable, "-B", *args], cwd=tree, capture=True)
            if result.returncode:
                details = (result.stdout + result.stderr).strip()[-4000:]
                raise RuntimeError(f"Integration check {' '.join(args)} failed (exit {result.returncode}): {details}")
        head = git_output("rev-parse", "HEAD").strip()
        status = git_output("status", "--porcelain", "--untracked-files=no").strip()
        if head != candidate_sha or status:
            raise RuntimeError("Integration checks changed the candidate commit or tracked files")
        return checks

    with scratch.validation_runner() as run:
        return scratch.clone(
            "coord", "candidate-validation", scratch.HOURS, candidate_sha,
            repo=main_wt, run_git=run, use=validate,
        )


def _reflog_integration_commit(main_wt: Path, main_head: str, candidate_sha: str) -> str:
    containing = set(_git(main_wt, "rev-list", "--ancestry-path", f"{candidate_sha}..{main_head}").splitlines())
    containing.add(candidate_sha)
    history = _git(main_wt, "reflog", "show", "--format=%H", "refs/heads/main").splitlines()
    history.reverse()
    for before, after in zip(history, history[1:]):
        if after in containing and before not in containing:
            return after
    raise RuntimeError("Candidate is in main, but its landing is absent from the retained main reflog")


def _proven_lander(main_wt: Path, attempt: Any, candidate_sha: str, landing: str) -> str | None:
    """The peer whose own merge, marked with its attempt id in main's reflog, produced this landing."""
    if not isinstance(attempt, dict) or attempt.get("candidate") != candidate_sha or not attempt.get("id"):
        return None
    log = subprocess.run(["git", "-C", str(main_wt), "reflog", "show", "--format=%H %gs", "refs/heads/main"],
                         capture_output=True, text=True, check=False).stdout.splitlines()
    marked = [line.split(" ", 1)[0] for line in log if f" coord-integrate {attempt['id']}:" in line]
    return attempt.get("owner") if marked == [landing] else None


def _require_integration_owner(
    state: dict[str, Any], task: dict[str, Any], owner: str, route_id: str | None,
) -> None:
    if route_id is None:
        if task.get("owner") != owner:
            raise RuntimeError("A different peer must supply its own eligible integration route")
        return
    if state["routes"].get(route_id, {}).get("peer") != owner:
        raise RuntimeError("The integration route does not belong to the named peer")
    eligibility = _evaluate_in_state(state, route_id, "work")
    if not eligibility["allowed"]:
        raise RuntimeError(f"Integration route is ineligible: {eligibility['reason']}")


def integrate_candidate(
    state_dir: Path,
    repo: Path,
    candidate_sha: str,
    owner: str,
    task_id: str,
    no_ff: bool = False,
    expect_spec_sha256: str | None = None,
    *,
    integration_route: str | None = None,
) -> dict[str, Any]:
    if __package__:
        from . import review_gate
    else:
        import review_gate

    _require_candidate(candidate_sha)

    lock_id = uuid.uuid4().hex
    with _flock_file(state_dir / "integration.lock"):
        with _state_lock(state_dir):
            state = _load_state(state_dir)
            if state.get("integration_lock") is not None:
                raise RuntimeError(f"Integration lock held by {state['integration_lock'].get('owner')}")
            if task_id not in state["tasks"]:
                raise KeyError(f"Task {task_id} must be claimed before integration")
            task = state["tasks"][task_id]
            _require_integration_owner(state, task, owner, integration_route)
            if expect_spec_sha256 and state.get("spec_sha256") != expect_spec_sha256:
                raise RuntimeError("Specification SHA-256 mismatch")
            if candidate_sha == task.get("baseline_sha"):
                raise RuntimeError("candidate_sha equals baseline_sha; nothing new to integrate")
            approved = task.get("review_approved_sha")
            carried = None
            if task.get("review_verdict") == "approved" and approved != candidate_sha:
                carried = review_gate.carried(approved, candidate_sha, repo)
            if task.get("review_verdict") != "approved" or (approved != candidate_sha and not carried):
                raise RuntimeError(f"Candidate {candidate_sha} lacks independent review approval")
            already_recorded = (
                task.get("status") == "integrated"
                and task.get("candidate_sha") == candidate_sha
                and bool(task.get("integration_commit"))
            )
            if not already_recorded:
                _require_review_report(task, approved)

            state["integration_lock"] = {
                "lock_id": lock_id,
                "owner": owner,
                "pid": os.getpid(),
                "task_id": task_id,
                "candidate_sha": candidate_sha,
                "acquired_at": _now_iso(),
            }
            _save_state(state_dir, state)

        try:
            main_wt = _primary_worktree(repo)
            _git(main_wt, "rev-parse", "--verify", f"{candidate_sha}^{{commit}}")
            main_head = _clean_main_head(main_wt)

            current_spec = _committed_spec(main_wt, main_head)
            if current_spec != task.get("spec_sha256") or current_spec != state.get("spec_sha256"):
                raise RuntimeError("Specification SHA-256 mismatch with locked main HEAD")

            gd = _git_dir(main_wt)

            if _ancestor(main_wt, candidate_sha, main_head):
                landing = task.get("integration_commit") if task.get("candidate_sha") == candidate_sha else None
                if not landing:
                    landing = _reflog_integration_commit(main_wt, main_head, candidate_sha)
                if _clean_main_head(main_wt) != main_head:
                    raise RuntimeError("Main HEAD changed during integration reconciliation")
                if already_recorded:
                    return {"integrated": True, "already_integrated": True, "main_head": main_head, "integration_commit": landing}
                with _state_lock(state_dir):
                    state = _load_state(state_dir)
                    if state["tasks"].get(task_id) != task or state.get("spec_sha256") != current_spec:
                        raise RuntimeError("Task or specification changed during integration reconciliation")
                    state["tasks"][task_id].update(
                        status="integrated", candidate_sha=candidate_sha, integration_commit=landing, reconciled_by=owner,
                    )
                    lander = _proven_lander(main_wt, task.get("landing_attempt"), candidate_sha, landing)
                    if lander:
                        state["tasks"][task_id]["integration_owner"] = lander
                    if carried:
                        state["tasks"][task_id].update(approval_carried_from=approved, carried_change_id=carried)
                    _save_state(state_dir, state)
                return {"integrated": True, "already_integrated": True, "main_head": main_head, "integration_commit": landing}

            if already_recorded:
                raise RuntimeError("The recorded candidate is absent from main. Obtain fresh independent review")

            if not _ancestor(main_wt, main_head, candidate_sha):
                raise RuntimeError("Main has diverged; rebase and re-review the candidate before integration")
            if carried and _git(main_wt, "rev-parse", f"{candidate_sha}^") != main_head:
                raise RuntimeError("A carried approval needs the rebased commit directly on main (Decision 0029)")

            ancestors = set(_git(main_wt, "rev-list", f"{main_head}..{candidate_sha}").splitlines()) - {candidate_sha}
            review_gate.require_stack(state["tasks"], task_id, candidate_sha, ancestors, main_wt)
            checks = _validate_integration_tree(main_wt, main_head, candidate_sha)
            if _clean_main_head(main_wt) != main_head:
                raise RuntimeError("Main HEAD changed during candidate validation")
            with _state_lock(state_dir):
                latest = _load_state(state_dir)
                if latest["tasks"].get(task_id) != task or latest.get("spec_sha256") != current_spec:
                    raise RuntimeError("Task or specification changed during candidate validation")
                _require_integration_owner(latest, task, owner, integration_route)
                _require_review_report(task, approved)
                review_gate.require_stack(latest["tasks"], task_id, candidate_sha, ancestors, main_wt)
                latest["tasks"][task_id]["landing_attempt"] = {"owner": owner, "candidate": candidate_sha, "id": lock_id}
                _save_state(state_dir, latest)

                cmd = ["git", "-C", str(main_wt), "merge", "--no-ff" if no_ff else "--ff-only"]
                if no_ff:
                    cmd.extend(["--no-edit", "-m", f"Integrate {task_id} ({candidate_sha[:9]})"])
                mg = subprocess.run([*cmd, candidate_sha], capture_output=True, text=True,
                                    env={**os.environ, "GIT_REFLOG_ACTION": f"coord-integrate {lock_id}"})
            if mg.returncode != 0:
                if (gd / "MERGE_HEAD").exists():
                    ab = subprocess.run(
                        ["git", "-C", str(main_wt), "merge", "--abort"],
                        capture_output=True,
                        text=True,
                        check=False,
                    )
                    if ab.returncode != 0 or _git(main_wt, "status", "--porcelain"):
                        raise RuntimeError(f"Merge failed and abort left dirty state: {ab.stderr.strip()}")
                details = (mg.stdout + "\n" + mg.stderr).strip()
                with _state_lock(state_dir):
                    failed = _load_state(state_dir)
                    if failed["tasks"].get(task_id, {}).get("landing_attempt", {}).get("id") == lock_id:
                        failed["tasks"][task_id].pop("landing_attempt")
                        _save_state(state_dir, failed)
                raise RuntimeError(f"Integration merge failed safely: {details}")

            if not _ancestor(main_wt, candidate_sha, "HEAD"):
                raise RuntimeError("Ancestry verification failed after merge")

            head_sha = _clean_main_head(main_wt)
            integrated_tree, reviewed_tree = _git(
                main_wt, "rev-parse", f"{head_sha}^{{tree}}", f"{candidate_sha}^{{tree}}",
            ).splitlines()
            if integrated_tree != reviewed_tree:
                raise RuntimeError("Integrated tree differs from the validated candidate")

            with _state_lock(state_dir):
                state = _load_state(state_dir)
                state["tasks"][task_id]["status"] = "integrated"
                state["tasks"][task_id]["candidate_sha"] = candidate_sha
                state["tasks"][task_id]["integration_commit"] = head_sha
                state["tasks"][task_id]["integration_owner"] = owner
                state["tasks"][task_id]["integration_checks"] = checks
                if carried:
                    state["tasks"][task_id].update(approval_carried_from=approved, carried_change_id=carried)
                _save_state(state_dir, state)

            return {"integrated": True, "already_integrated": False, "main_head": head_sha, "integration_commit": head_sha}
        finally:
            with _state_lock(state_dir):
                state = _load_state(state_dir)
                cur_lock = state.get("integration_lock")
                if cur_lock is not None and cur_lock.get("lock_id") == lock_id:
                    state["integration_lock"] = None
                    _save_state(state_dir, state)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Shared coordination and quota guard CLI.")
    parser.add_argument("--state-dir", type=Path, default=None)
    sub = parser.add_subparsers(dest="cmd", required=True)

    def command(name, *required):
        cmd = sub.add_parser(name)
        for flag in required:
            cmd.add_argument(flag, required=True)
        return cmd

    p_init = sub.add_parser("init")
    p_init.add_argument("--seed", type=Path, required=True)
    p_init.add_argument("--spec-sha256")
    p_init.add_argument("--force", action="store_true")

    p_obs = command("record-observation", "--route", "--window", "--observed-at", "--expires-at", "--source")
    p_obs.add_argument("--remaining-pct", type=float, required=True)
    p_obs.add_argument("--reset-at")
    p_obs.add_argument("--reliability", default="verified")

    p_eval = command("evaluate-route", "--route", "--action")
    p_eval.add_argument("--estimated-cost-pct", type=float, default=0.0)
    p_eval.add_argument("--now", default=None)

    command("trip", "--scope-type", "--scope-id", "--reason", "--source")

    p_ctx = command("set-context", "--route")
    p_ctx.add_argument("--exhausted", choices=["true", "false"], required=True)

    p_react = command("reactivate", "--route")
    p_react.add_argument("--mode", choices=["human_explicit", "trusted_recovery_event", "authorized_check"], required=True)
    p_react.add_argument("--source", required=True)
    p_react.add_argument("--auth-token", default=None)
    p_react.add_argument("--check-result", choices=["ok", "fail"], default="fail")
    p_react.add_argument("--clear-pool", action="store_true")

    command("claim-task", "--task", "--owner", "--spec-sha256", "--baseline", "--description")

    command("review-queue", "--owner")
    command("withdraw-candidate", "--task", "--owner", "--reason")

    p_rev = command("record-review", "--task", "--candidate", "--reviewer")
    p_rev.add_argument("--verdict", choices=["approved", "blocked"], required=True)
    p_rev.add_argument("--report", help="Review report file naming the full candidate SHA, required for approval")

    p_xfer = command("transfer-task", "--task", "--new-owner")
    p_xfer.add_argument("--checkpoint", type=Path, required=True)

    sub.add_parser("reconcile")
    sub.add_parser("status")

    p_cp = sub.add_parser("checkpoint")
    p_cp.add_argument("--json-file", type=Path, required=True)

    p_validate = sub.add_parser("validate-candidate", help="Run the integration checks on an exact commit without merging")
    p_validate.add_argument("--repo", type=Path, default=Path("."))
    p_validate.add_argument("--candidate", required=True)

    p_int = sub.add_parser("integrate-candidate")
    p_int.add_argument("--repo", type=Path, default=Path("."))
    p_int.add_argument("--candidate", required=True)
    p_int.add_argument("--owner", required=True, help="Peer taking temporary integration ownership")
    p_int.add_argument("--integration-route", help="Eligible route for the peer integrating another peer's task")
    p_int.add_argument("--task", required=True)
    p_int.add_argument("--no-ff", action="store_true")
    p_int.add_argument("--expect-spec-sha256")

    args = parser.parse_args(argv)
    if args.cmd == "validate-candidate":
        if not SHA40_RE.fullmatch(args.candidate):
            parser.error("--candidate requires a full 40-character commit SHA")
        main_wt = _primary_worktree(args.repo)
        lock_dir = args.state_dir or default_state_dir(main_wt)
        with _flock_file(lock_dir / "integration.lock"):
            baseline = _main_ref(main_wt)
            checks = _validate_integration_tree(main_wt, baseline, args.candidate)
            if _main_ref(main_wt) != baseline:
                raise RuntimeError("Main advanced during candidate validation. Validate against the new baseline.")
        print(json.dumps({"baseline": baseline, "candidate": args.candidate, "validation_checks": checks}, indent=2))
        return 0
    sdir = args.state_dir or default_state_dir()

    if args.cmd == "init":
        res = init_state(sdir, args.seed, args.spec_sha256, args.force)
        print(json.dumps({"ok": True, "routes": sorted(res["routes"].keys())}))
        return 0
    if args.cmd == "record-observation":
        res = record_observation(
            sdir,
            args.route,
            args.window,
            args.remaining_pct,
            args.observed_at,
            args.expires_at,
            args.source,
            args.reset_at,
            args.reliability,
        )
        print(json.dumps(res, indent=2))
        return 0
    if args.cmd == "evaluate-route":
        res = evaluate_route(sdir, args.route, args.action, args.estimated_cost_pct, args.now)
        print(json.dumps(res, indent=2))
        return 0 if res["allowed"] else 1
    if args.cmd == "trip":
        affected = trip_circuit_breaker(sdir, args.scope_type, args.scope_id, args.reason, args.source)
        print(json.dumps({"tripped": affected}))
        return 0
    if args.cmd == "set-context":
        res = set_context_state(sdir, args.route, args.exhausted == "true")
        print(json.dumps(res, indent=2))
        return 0
    if args.cmd == "reactivate":
        res = reactivate(
            sdir,
            args.route,
            args.mode,
            args.source,
            check_fn=(lambda: args.check_result == "ok") if args.mode == "authorized_check" else None,
            auth_token=args.auth_token,
            clear_pool=args.clear_pool,
        )
        print(json.dumps(res, indent=2))
        return 0 if res["reactivated"] else 1
    if args.cmd in ("claim-task", "integrate-candidate"):
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import scratch
        stale = scratch.leftovers()
        if stale:
            for row in stale:
                print(f"leftover scratch: {row['path']} (owner {row['owner']})", file=sys.stderr)
            print("refused: release your leased clones with tools/scratch.py release, run tools/scratch.py clean for expired leases, and remove any unleased clone you made (Decision 0025)", file=sys.stderr)
            return 2
    if args.cmd in ("claim-task", "withdraw-candidate", "review-queue"):
        import review_gate
        if args.cmd == "withdraw-candidate":
            print(json.dumps(review_gate.withdraw(sdir, args.task, args.owner, args.reason), indent=2))
            return 0
        if args.cmd == "review-queue":
            print(json.dumps(review_gate.queue(sdir, args.owner), indent=2))
            return 0
        try:
            review_gate.require_known_peer(sdir, args.owner)
        except LookupError as exc:
            print(f"refused: {exc}", file=sys.stderr)
            return 2
    if args.cmd == "claim-task":
        res = claim_task(sdir, args.task, args.owner, args.spec_sha256, args.baseline, args.description)
        print(json.dumps(res, indent=2))
        return 0
    if args.cmd == "record-review":
        res = record_review(sdir, args.task, args.candidate, args.reviewer, args.verdict, args.report)
        print(json.dumps(res, indent=2))
        return 0
    if args.cmd == "transfer-task":
        res = transfer_task(sdir, args.task, args.new_owner, args.checkpoint)
        print(json.dumps(res, indent=2))
        return 0
    if args.cmd == "reconcile":
        print(json.dumps({"cleared": reconcile_in_flight(sdir)}))
        return 0
    if args.cmd == "status":
        print(json.dumps(_load_state(sdir), indent=2))
        return 0
    if args.cmd == "checkpoint":
        payload = json.loads(args.json_file.read_text(encoding="utf-8"))
        cp_path = write_checkpoint(sdir, payload)
        print(json.dumps({"checkpoint": str(cp_path)}))
        return 0
    if args.cmd == "integrate-candidate":
        res = integrate_candidate(
            sdir,
            args.repo,
            args.candidate,
            args.owner,
            args.task,
            args.no_ff,
            args.expect_spec_sha256,
            integration_route=args.integration_route,
        )
        print(json.dumps(res, indent=2))
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
