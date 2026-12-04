#!/usr/bin/env python3
"""Shared local coordination, quota circuit breaker, checkpoints, and main integration."""

from __future__ import annotations

import argparse
import contextlib
import fcntl
import json
import os
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Iterator

HARD_BLOCKS = {
    "quota_exhausted",
    "paused_due_to_low_quota",
    "model_unavailable",
    "authentication_failed",
    "auth_failed",
    "provider_unavailable",
}
UNSUPPORTED_TRANSPORTS = {"herdr-0.9.5-prompt"}


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _parse_iso(ts: str) -> datetime:
    if ts.endswith("Z"):
        ts = ts[:-1] + "+00:00"
    dt = datetime.fromisoformat(ts)
    if dt.tzinfo is None:
        return dt.replace(tzinfo=timezone.utc)
    return dt


def default_state_dir(repo_root: Path | None = None) -> Path:
    cmd = ["git"]
    if repo_root is not None:
        cmd.extend(["-C", str(repo_root)])
    cmd.extend(["rev-parse", "--git-common-dir"])
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        raise RuntimeError(f"Unable to locate git common dir: {proc.stderr.strip()}")
    common = Path(proc.stdout.strip())
    if not common.is_absolute() and repo_root is not None:
        common = (repo_root / common).resolve()
    return common / "daily-driver-state"


def _atomic_write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(data, indent=2, sort_keys=True) + "\n"
    fd, tmp_name = tempfile.mkstemp(prefix=".tmp-", dir=str(path.parent))
    tmp_path = Path(tmp_name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(payload)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp_path, path)
        dir_fd = os.open(str(path.parent), os.O_RDONLY)
        try:
            os.fsync(dir_fd)
        finally:
            os.close(dir_fd)
    except Exception:
        if tmp_path.exists():
            tmp_path.unlink(missing_ok=True)
        raise


@contextlib.contextmanager
def _state_lock(state_dir: Path) -> Iterator[None]:
    state_dir.mkdir(parents=True, exist_ok=True)
    lock_path = state_dir / "state.lock"
    fd = os.open(str(lock_path), os.O_CREAT | os.O_RDWR, 0o600)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        yield
    finally:
        try:
            fcntl.flock(fd, fcntl.LOCK_UN)
        finally:
            os.close(fd)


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
        if spath.exists() and not force:
            return _load_state(state_dir)
        routes: dict[str, Any] = {}
        for entry in seed.get("routes", []):
            rid = _route_id_from_seed(entry)
            avail = entry.get("availability", "unknown")
            latched = avail if avail in HARD_BLOCKS else None
            pools = entry.get("quota_pools") or []
            if entry.get("native_pool") and entry["native_pool"] not in pools:
                pools = list(pools) + [entry["native_pool"]]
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
                "context_exhausted": False,
                "observations": entry.get("observations", []),
                "in_flight_requests": [],
                "single_use_auth_consumed": False,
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
) -> dict[str, Any]:
    with _state_lock(state_dir):
        state = _load_state(state_dir)
        if route_id not in state["routes"]:
            raise KeyError(f"Unknown route: {route_id}")
        route = state["routes"][route_id]
        obs = [o for o in route.get("observations", []) if o.get("window") != window]
        obs.append(
            {
                "window": window,
                "remaining_pct": float(remaining_pct),
                "observed_at": observed_at,
                "expires_at": expires_at,
                "reset_at": reset_at,
                "source": source,
                "reliability": reliability,
            }
        )
        route["observations"] = obs
        _save_state(state_dir, state)
        return route


def _matches_scope(route: dict[str, Any], scope_type: str, scope_id: str) -> bool:
    if scope_type == "route":
        return route["route_id"] == scope_id
    if scope_type == "pool":
        return scope_id in (route.get("quota_pools") or []) or route.get("native_pool") == scope_id
    if scope_type == "provider":
        return route.get("provider") == scope_id
    if scope_type == "account":
        return route.get("account_scope") == scope_id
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
    affected: list[str] = []
    affected_pools: set[str] = set()
    if scope_type == "pool":
        affected_pools.add(scope_id)
    for route in state["routes"].values():
        if _matches_scope(route, scope_type, scope_id):
            affected_pools.update(route.get("quota_pools") or [])
            if route.get("native_pool"):
                affected_pools.add(route["native_pool"])
    for rid, route in state["routes"].items():
        route_pools = set(route.get("quota_pools") or [])
        if route.get("native_pool"):
            route_pools.add(route["native_pool"])
        if _matches_scope(route, scope_type, scope_id) or (route_pools & affected_pools):
            route["latched_block"] = reason
            route["availability"] = reason
            route["activity"] = "paused"
            route["block_source"] = source
            route["blocked_at"] = ts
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


def _evaluate_in_state(
    state: dict[str, Any],
    route_id: str,
    action: str,
    estimated_cost_pct: float = 0.0,
    now_iso: str | None = None,
) -> dict[str, Any]:
    if route_id not in state["routes"]:
        return {"allowed": False, "state": "unknown_route", "reason": f"Unknown route {route_id}"}
    route = state["routes"][route_id]
    now_dt = _parse_iso(now_iso or _now_iso())

    if route.get("latched_block") or route.get("availability") in HARD_BLOCKS:
        reason = route.get("latched_block") or route.get("availability")
        return {"allowed": False, "state": "blocked", "reason": f"Latched block: {reason}"}

    if route.get("context_exhausted"):
        allowed = action == "checkpoint"
        return {
            "allowed": allowed,
            "state": "context_exhausted",
            "reason": "Context exhausted; only checkpoint permitted",
        }

    if action == "probe":
        return {"allowed": False, "state": "blocked", "reason": "Automatic probing is prohibited"}

    pools = set(route.get("quota_pools") or [])
    if route.get("native_pool"):
        pools.add(route["native_pool"])
    for other in state["routes"].values():
        opools = set(other.get("quota_pools") or [])
        if other.get("native_pool"):
            opools.add(other["native_pool"])
        if (pools & opools) and (other.get("latched_block") or other.get("availability") in HARD_BLOCKS):
            return {
                "allowed": False,
                "state": "blocked",
                "reason": f"Shared pool blocked via {other['route_id']}",
            }

    if route.get("native_pool") is None and action == "delegate":
        return {
            "allowed": False,
            "state": "unverified_pool",
            "reason": "Native subagent quota pool unverified",
        }

    applicable_obs: list[dict[str, Any]] = []
    for cand in [route] + [
        r
        for r in state["routes"].values()
        if r["route_id"] != route_id and (set(r.get("quota_pools") or []) & pools)
    ]:
        for obs in cand.get("observations", []):
            exp = obs.get("expires_at")
            obs_t = obs.get("observed_at")
            if not exp or not obs_t:
                continue
            if _parse_iso(obs_t) > now_dt:
                return {
                    "allowed": action == "checkpoint",
                    "state": "contradictory_telemetry",
                    "reason": "Observation timestamp is in the future",
                }
            if _parse_iso(exp) > now_dt:
                applicable_obs.append(obs)

    if not applicable_obs:
        return {
            "allowed": action == "checkpoint",
            "state": "missing_or_stale_telemetry",
            "reason": "No fresh telemetry available; automated work denied",
        }

    by_window: dict[str, set[float]] = {}
    for obs in applicable_obs:
        by_window.setdefault(str(obs.get("window")), set()).add(float(obs["remaining_pct"]))
    for win, vals in by_window.items():
        if len(vals) > 1:
            return {
                "allowed": action == "checkpoint",
                "state": "contradictory_telemetry",
                "reason": f"Contradictory values for window {win}",
            }

    effective = min(float(o["remaining_pct"]) for o in applicable_obs)
    projected = effective - float(estimated_cost_pct)

    if effective <= 5.0 or projected <= 5.0:
        return {
            "allowed": action == "checkpoint",
            "state": "checkpointing",
            "effective_remaining_pct": effective,
            "reason": "At or below 5% shutdown reserve",
        }
    if effective <= 10.0:
        allowed = action in {"small_safe", "checkpoint"}
        return {
            "allowed": allowed,
            "state": "draining",
            "effective_remaining_pct": effective,
            "reason": "Drain mode (<=10% and >5%): only small_safe or checkpoint permitted",
        }
    return {
        "allowed": True,
        "state": "available",
        "effective_remaining_pct": effective,
        "reason": "Eligible within quota thresholds",
    }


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
) -> dict[str, Any]:
    if transport_kind in UNSUPPORTED_TRANSPORTS:
        return {
            "dispatched": False,
            "reason": f"Transport {transport_kind} is disabled due to unbound identity resolution",
        }

    with _state_lock(state_dir):
        state = _load_state(state_dir)
        if request_id in state["reservations"]:
            prev = state["reservations"][request_id]
            return {
                "dispatched": False,
                "reason": f"Duplicate request_id {request_id} (status={prev.get('status')}); replay denied",
            }
        decision = _evaluate_in_state(state, route_id, action, estimated_cost_pct, now_iso)
        if not decision["allowed"]:
            return {"dispatched": False, "decision": decision, "reason": decision["reason"]}

        route = state["routes"][route_id]
        if expected_session is not None and route.get("session") != expected_session:
            return {
                "dispatched": False,
                "reason": f"Session binding mismatch: expected {expected_session}, got {route.get('session')}",
            }

        route_pools = set(route.get("quota_pools") or [])
        for r in state["routes"].values():
            rpools = set(r.get("quota_pools") or [])
            if (route_pools & rpools or r["route_id"] == route_id) and r.get("in_flight_requests"):
                return {
                    "dispatched": False,
                    "reason": f"Concurrent dispatch denied: overlapping pool already in flight on {r['route_id']}",
                }

        state["reservations"][request_id] = {
            "request_id": request_id,
            "route_id": route_id,
            "action": action,
            "status": "reserved",
            "created_at": now_iso or _now_iso(),
        }
        route["in_flight_requests"].append(request_id)
        _save_state(state_dir, state)

    try:
        resp = transport_fn({"request_id": request_id, "route_id": route_id, "action": action})
        status = "completed"
        trip_reason = resp.get("trip_reason")
    except Exception as exc:
        resp = {"error": str(exc)}
        status = "uncertain"
        trip_reason = None

    with _state_lock(state_dir):
        state = _load_state(state_dir)
        route = state["routes"][route_id]
        if request_id in route["in_flight_requests"]:
            route["in_flight_requests"].remove(request_id)
        state["reservations"][request_id]["status"] = status
        state["reservations"][request_id]["outcome"] = resp
        if trip_reason in HARD_BLOCKS:
            _trip_in_state(state, "route", route_id, trip_reason, "transport_feedback", now_iso)
        _save_state(state_dir, state)

    return {"dispatched": status == "completed", "status": status, "outcome": resp}


def reactivate(
    state_dir: Path,
    route_id: str,
    mode: str,
    source: str,
    check_fn: Callable[[], bool] | None = None,
    now_iso: str | None = None,
) -> dict[str, Any]:
    if mode not in {"human_explicit", "trusted_recovery_event", "authorized_check"}:
        raise ValueError(f"Unsupported reactivation mode: {mode}")
    with _state_lock(state_dir):
        state = _load_state(state_dir)
        route = state["routes"][route_id]
        if mode == "authorized_check":
            route["single_use_auth_consumed"] = True
            route["last_auth_source"] = source
            _save_state(state_dir, state)

    if mode == "authorized_check":
        passed = False
        try:
            passed = bool(check_fn()) if check_fn is not None else False
        except Exception:
            passed = False
        with _state_lock(state_dir):
            state = _load_state(state_dir)
            route = state["routes"][route_id]
            if not passed:
                route["latched_block"] = "quota_exhausted"
                route["availability"] = "quota_exhausted"
                route["activity"] = "paused"
                _save_state(state_dir, state)
                return {"reactivated": False, "route": route}
            route["latched_block"] = None
            route["availability"] = "available"
            route["activity"] = "available"
            route["reactivated_at"] = now_iso or _now_iso()
            route["reactivation_source"] = source
            _save_state(state_dir, state)
            return {"reactivated": True, "route": route}

    with _state_lock(state_dir):
        state = _load_state(state_dir)
        route = state["routes"][route_id]
        route["latched_block"] = None
        route["availability"] = "available"
        route["activity"] = "available"
        route["reactivated_at"] = now_iso or _now_iso()
        route["reactivation_source"] = source
        _save_state(state_dir, state)
        return {"reactivated": True, "route": route}


def claim_task(
    state_dir: Path,
    task_id: str,
    owner: str,
    spec_sha256: str,
    baseline_sha: str,
    description: str,
) -> dict[str, Any]:
    with _state_lock(state_dir):
        state = _load_state(state_dir)
        if state.get("spec_sha256") and state["spec_sha256"] != spec_sha256:
            raise RuntimeError(
                f"Spec mismatch: state={state['spec_sha256']}, claim={spec_sha256}"
            )
        existing = state["tasks"].get(task_id)
        if existing and existing.get("owner") not in {None, owner} and existing.get("status") not in {"unclaimed", "integrated"}:
            raise RuntimeError(f"Task {task_id} already claimed by {existing['owner']}")
        task = {
            "task_id": task_id,
            "owner": owner,
            "spec_sha256": spec_sha256,
            "baseline_sha": baseline_sha,
            "description": description,
            "status": "claimed",
            "candidate_sha": None,
            "integration_commit": None,
            "updated_at": _now_iso(),
        }
        state["tasks"][task_id] = task
        _save_state(state_dir, state)
        return task


def transfer_task(
    state_dir: Path,
    task_id: str,
    new_owner: str,
    checkpoint_path: Path,
) -> dict[str, Any]:
    if not checkpoint_path.is_file():
        raise FileNotFoundError(f"Durable checkpoint required for transfer: {checkpoint_path}")
    cp = json.loads(checkpoint_path.read_text(encoding="utf-8"))
    if cp.get("task_id") != task_id:
        raise ValueError("Checkpoint task_id mismatch")
    with _state_lock(state_dir):
        state = _load_state(state_dir)
        task = state["tasks"][task_id]
        task["previous_owner"] = task.get("owner")
        task["owner"] = new_owner
        task["transferred_from_checkpoint"] = str(checkpoint_path)
        task["updated_at"] = _now_iso()
        _save_state(state_dir, state)
        return task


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
        "completed_requirements",
        "pending_requirements",
        "passed_validation",
        "failed_validation",
        "pending_validation",
        "pending_reviews",
        "next_actions",
        "task_ownership_status",
        "integration_ownership_status",
    }
    missing = sorted(required - set(payload.keys()))
    if missing:
        raise ValueError(f"Checkpoint missing required fields: {missing}")

    peer = str(payload["agent_identity"]).lower().replace(" ", "-")
    ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    cp_dir = state_dir / "checkpoints"
    cp_path = cp_dir / f"{peer}-{ts}.json"
    _atomic_write_json(cp_path, payload)

    with _state_lock(state_dir):
        state = _load_state(state_dir)
        state["checkpoints"][peer] = {
            "path": str(cp_path),
            "task_id": payload["task_id"],
            "recorded_at": _now_iso(),
        }
        _save_state(state_dir, state)
    return cp_path


def _primary_worktree(repo: Path) -> Path:
    wt = subprocess.run(
        ["git", "-C", str(repo), "worktree", "list", "--porcelain"],
        capture_output=True,
        text=True,
        check=True,
    )
    for line in wt.stdout.splitlines():
        if line.startswith("worktree "):
            return Path(line.split(" ", 1)[1].strip())
    raise RuntimeError("Unable to resolve primary worktree")


def integrate_candidate(
    state_dir: Path,
    repo: Path,
    candidate_sha: str,
    owner: str,
    task_id: str,
    no_ff: bool = False,
) -> dict[str, Any]:
    with _state_lock(state_dir):
        state = _load_state(state_dir)
        lock_info = state.get("integration_lock")
        if lock_info is not None and lock_info.get("owner") != owner:
            raise RuntimeError(f"Integration lock held by {lock_info.get('owner')}")
        state["integration_lock"] = {
            "owner": owner,
            "task_id": task_id,
            "candidate_sha": candidate_sha,
            "acquired_at": _now_iso(),
        }
        _save_state(state_dir, state)

    try:
        main_wt = _primary_worktree(repo)
        branch = subprocess.run(
            ["git", "-C", str(main_wt), "branch", "--show-current"],
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
        if branch != "main":
            raise RuntimeError(f"Primary worktree is on {branch!r}, expected 'main'")

        st = subprocess.run(
            ["git", "-C", str(main_wt), "status", "--porcelain"],
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
        if st:
            raise RuntimeError("Main worktree has uncommitted changes; aborting integration safely")

        anc = subprocess.run(
            ["git", "-C", str(main_wt), "merge-base", "--is-ancestor", candidate_sha, "HEAD"],
            capture_output=True,
            check=False,
        )
        if anc.returncode == 0:
            head_sha = subprocess.run(
                ["git", "-C", str(main_wt), "rev-parse", "HEAD"],
                capture_output=True,
                text=True,
                check=True,
            ).stdout.strip()
            return {"integrated": True, "already_integrated": True, "main_head": head_sha}

        cmd = ["git", "-C", str(main_wt), "merge"]
        cmd.append("--no-ff" if no_ff else "--ff-only")
        if no_ff:
            cmd.extend(["--no-edit", "-m", f"Integrate {task_id} ({candidate_sha[:9]})"])
        cmd.append(candidate_sha)
        mg = subprocess.run(cmd, capture_output=True, text=True, check=False)
        if mg.returncode != 0:
            subprocess.run(["git", "-C", str(main_wt), "merge", "--abort"], capture_output=True, check=False)
            raise RuntimeError(f"Integration merge failed safely: {mg.stderr.strip()}")

        verify = subprocess.run(
            ["git", "-C", str(main_wt), "merge-base", "--is-ancestor", candidate_sha, "HEAD"],
            capture_output=True,
            check=False,
        )
        if verify.returncode != 0:
            raise RuntimeError("Ancestry verification failed after merge")

        head_sha = subprocess.run(
            ["git", "-C", str(main_wt), "rev-parse", "HEAD"],
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()

        with _state_lock(state_dir):
            state = _load_state(state_dir)
            if task_id in state["tasks"]:
                state["tasks"][task_id]["status"] = "integrated"
                state["tasks"][task_id]["candidate_sha"] = candidate_sha
                state["tasks"][task_id]["integration_commit"] = head_sha
            _save_state(state_dir, state)

        return {"integrated": True, "already_integrated": False, "main_head": head_sha}
    finally:
        with _state_lock(state_dir):
            state = _load_state(state_dir)
            state["integration_lock"] = None
            _save_state(state_dir, state)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Shared coordination and quota guard CLI.")
    parser.add_argument("--state-dir", type=Path, default=None)
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_init = sub.add_parser("init")
    p_init.add_argument("--seed", type=Path, required=True)
    p_init.add_argument("--spec-sha256", type=str, default=None)
    p_init.add_argument("--force", action="store_true")

    p_obs = sub.add_parser("record-observation")
    p_obs.add_argument("--route", required=True)
    p_obs.add_argument("--window", required=True)
    p_obs.add_argument("--remaining-pct", type=float, required=True)
    p_obs.add_argument("--observed-at", required=True)
    p_obs.add_argument("--expires-at", required=True)
    p_obs.add_argument("--source", required=True)
    p_obs.add_argument("--reset-at", default=None)

    p_eval = sub.add_parser("evaluate-route")
    p_eval.add_argument("--route", required=True)
    p_eval.add_argument("--action", required=True)
    p_eval.add_argument("--estimated-cost-pct", type=float, default=0.0)
    p_eval.add_argument("--now", default=None)

    p_trip = sub.add_parser("trip")
    p_trip.add_argument("--scope-type", required=True)
    p_trip.add_argument("--scope-id", required=True)
    p_trip.add_argument("--reason", required=True)
    p_trip.add_argument("--source", required=True)

    p_cp = sub.add_parser("checkpoint")
    p_cp.add_argument("--json-file", type=Path, required=True)

    p_int = sub.add_parser("integrate-candidate")
    p_int.add_argument("--repo", type=Path, default=Path("."))
    p_int.add_argument("--candidate", required=True)
    p_int.add_argument("--owner", required=True)
    p_int.add_argument("--task", required=True)
    p_int.add_argument("--no-ff", action="store_true")

    args = parser.parse_args(argv)
    sdir = args.state_dir or default_state_dir()

    if args.cmd == "init":
        res = init_state(sdir, args.seed, args.spec_sha256, args.force)
        print(json.dumps({"ok": True, "routes": sorted(res["routes"].keys())}))
        return 0
    if args.cmd == "record-observation":
        res = record_observation(
            sdir, args.route, args.window, args.remaining_pct, args.observed_at, args.expires_at, args.source, args.reset_at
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
    if args.cmd == "checkpoint":
        payload = json.loads(args.json_file.read_text(encoding="utf-8"))
        cp_path = write_checkpoint(sdir, payload)
        print(json.dumps({"checkpoint": str(cp_path)}))
        return 0
    if args.cmd == "integrate-candidate":
        res = integrate_candidate(sdir, args.repo, args.candidate, args.owner, args.task, args.no_ff)
        print(json.dumps(res, indent=2))
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
