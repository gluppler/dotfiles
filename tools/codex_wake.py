import argparse
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
from hashlib import sha256
import json
import os
from pathlib import Path
import plistlib
import subprocess
import sys
import time
from uuid import UUID

import coord


ROUTE = "codex:current-codex-session"
QUOTA_BLOCKS = {"quota_exhausted", "paused_due_to_low_quota"}
WAKE_GRACE = 900


@contextmanager
def app_server():
    try:
        info = json.loads(subprocess.check_output(
            ["codex", "app-server", "daemon", "version"], timeout=5
        ))
    except subprocess.SubprocessError as error:
        raise RuntimeError("The existing Codex App Server could not be located") from error
    if not isinstance(info, dict) or info.get("status") != "running":
        raise RuntimeError("The existing Codex App Server is offline")
    socket_path = info.get("socketPath")
    if not isinstance(socket_path, str) or not socket_path:
        raise ValueError("The Codex App Server reported an invalid socket path")

    from websockets.exceptions import WebSocketException
    from websockets.sync.client import unix_connect

    def session(socket):
        request_id = 0

        def request(method, params):
            nonlocal request_id
            request_id += 1
            socket.send(json.dumps({"id": request_id, "method": method, "params": params}))
            deadline = time.monotonic() + 5
            while time.monotonic() < deadline:
                message = json.loads(socket.recv(timeout=max(0, deadline - time.monotonic())))
                if not isinstance(message, dict):
                    raise ValueError(f"App Server returned an invalid message for {method}")
                reply_id = message.get("id")
                if reply_id == request_id:
                    if type(reply_id) is not int:
                        raise ValueError(f"App Server returned an invalid reply identifier for {method}")
                    if "error" in message:
                        raise RuntimeError(f"App Server rejected {method}")
                    result = message.get("result")
                    if not isinstance(result, dict):
                        raise ValueError(f"App Server returned an invalid result for {method}")
                    return result
            raise TimeoutError(method)

        request("initialize", {
            "clientInfo": {"name": "daily-driver-codex-wake", "version": "1"},
            "capabilities": {"experimentalApi": True},
        })
        socket.send('{"method":"initialized"}')
        return request

    try:
        with unix_connect(socket_path, open_timeout=5, close_timeout=2) as socket:
            yield session(socket)
    except WebSocketException as error:
        raise RuntimeError("The existing Codex App Server connection failed") from error


def quota(request, now):
    limits = request("account/rateLimits/read", {
        "excludeResetCreditDetails": True, "supportsLunaReserve": False,
    })
    if not isinstance(limits, dict):
        raise ValueError("Codex account quota is unavailable")
    account = limits.get("accountId")
    buckets = limits.get("rateLimitsByLimitId") or {}
    bucket = (buckets.get("codex") or limits.get("rateLimits")) if isinstance(buckets, dict) else None
    if not isinstance(account, str) or not account or not isinstance(bucket, dict) or bucket.get("limitId") != "codex":
        raise ValueError("Codex account or allowance bucket is unavailable")
    remaining = {}
    resets = {}
    for name in ("primary", "secondary"):
        window = bucket.get(name)
        if window is None:
            continue
        if not isinstance(window, dict):
            raise ValueError(f"Codex {name} quota is malformed")
        used = window.get("usedPercent")
        reset = window.get("resetsAt")
        if type(used) is not int or not 0 <= used <= 100 or type(reset) is not int or reset <= now:
            raise ValueError(f"Codex {name} quota is incomplete or stale")
        remaining[name] = 100 - used
        resets[name] = reset
    if (
        limits.get("ordinaryUsageAllowed") is not True
        or bucket.get("rateLimitReachedType")
        or bucket.get("spendControlReached") is True
        or not remaining
        or min(remaining.values()) <= coord.work_quota_floor(datetime.fromtimestamp(now, timezone.utc))
    ):
        raise ValueError("Included Codex usage does not pass the project work threshold")
    return sha256(account.encode()).hexdigest(), remaining, resets


def thread_goal(request, timer, required_status, require_idle=False):
    params = {"threadId": timer["thread"]}
    reply = request("thread/read", {**params, "includeTurns": False})
    thread = reply.get("thread") if isinstance(reply, dict) else None
    if not isinstance(thread, dict):
        raise ValueError("The App Server did not return the designated thread")
    reply = request("thread/goal/get", params)
    goal = reply.get("goal") if isinstance(reply, dict) else None
    status = thread.get("status")
    if (
        thread.get("id") != timer["thread"] or thread.get("cwd") != timer["worktree"]
        or thread.get("modelProvider") != "openai" or not isinstance(goal, dict)
        or goal.get("threadId") != timer["thread"] or goal.get("status") != required_status
        or not isinstance(goal.get("objective"), str)
        or (require_idle and (not isinstance(status, dict) or status.get("type") != "idle"))
    ):
        raise ValueError(f"The saved goal must be {required_status} in the designated Codex thread")
    return goal


def goal_identity(goal):
    created = goal.get("createdAt")
    token_budget = goal.get("tokenBudget")
    if type(created) is not int or (token_budget is not None and type(token_budget) is not int):
        raise ValueError("The saved Codex goal identity is malformed")
    return {
        "created": created,
        "objective_sha256": sha256(goal["objective"].encode()).hexdigest(),
        "token_budget": token_budget,
    }


def matching_block(state_dir, state, timer):
    route = state["routes"][ROUTE]
    if state["spec_sha256"] != timer["spec_sha256"]:
        raise ValueError("The project specification changed")
    if (
        route.get("latched_block") not in QUOTA_BLOCKS or route.get("context_exhausted")
        or not route.get("block_generation")
        or coord._parse_iso(route["blocked_at"]).timestamp() < timer["armed_at"]
    ):
        raise ValueError("The saved route has no matching quota shutdown")
    if any(
        peer.get("latched_block") and coord._correlates_fail_closed(route, peer)
        for key, peer in state["routes"].items() if key != ROUTE
    ):
        raise ValueError("A correlated quota scope is still blocked")
    busy = coord._in_flight_route(state["routes"], route)
    if busy:
        raise ValueError(f"A dispatch is already in flight on {busy}")
    checkpoint = state["checkpoints"].get("codex")
    if not checkpoint:
        raise ValueError("There is no saved Codex quota checkpoint")
    path = Path(checkpoint["path"]).resolve()
    if path.parent != (state_dir / "checkpoints").resolve():
        raise ValueError("The quota checkpoint is outside the project state")
    proof = json.loads(path.read_text())
    if (
        proof.get("quota_scope") != ROUTE or proof.get("worktree") != timer["worktree"]
        or proof.get("wake_thread") != timer["thread"]
        or proof.get("wake_block_generation") != route["block_generation"]
    ):
        raise ValueError("The saved quota checkpoint does not match this wake")
    return route


def wake(path, state_dir, connect=app_server, clock=time.time, verify_spec=None):
    with coord._state_lock(state_dir):
        timer = json.loads(path.read_text())
        now = clock()
        if timer["status"] != "armed" or now < timer["due"]:
            return None
        timer["status"] = "consumed"
        coord._atomic_write_json(path, timer)
    try:
        if now > timer["due"] + WAKE_GRACE:
            raise ValueError("The wake window expired")
        if verify_spec is not None and verify_spec() != timer["spec_sha256"]:
            raise ValueError("The canonical constitution changed after this timer was armed")
        with coord._state_lock(state_dir):
            state = coord._load_state(state_dir)
            generation = matching_block(state_dir, state, timer)["block_generation"]
        with connect() as request:
            goal = thread_goal(request, timer, "usageLimited", require_idle=True)
            if goal_identity(goal) != timer["goal"]:
                raise ValueError("The saved goal changed")
            started = time.monotonic()
            requested_at = clock()
            account, remaining, resets = quota(request, int(requested_at))
            if account != timer["account"] or resets.get(timer["window"], 0) <= timer["reset"]:
                raise ValueError("Quota recovery did not match the armed account and window")
            observed = datetime.fromtimestamp(requested_at, timezone.utc)
            next_reset = min(resets.values())
            earliest_expiry = min(observed + timedelta(seconds=60),
                                  datetime.fromtimestamp(next_reset, timezone.utc))
            elapsed_deadline = started + min(60, next_reset - requested_at)

            def recovery_fresh(at):
                return at < earliest_expiry and time.monotonic() < elapsed_deadline

            def eligible_at(state, at):
                nonlocal earliest_expiry, elapsed_deadline
                floor = datetime.fromtimestamp(requested_at + time.monotonic() - started, timezone.utc)
                for when in {at, max(at, floor)}:
                    decision = coord._evaluate_in_state(state, ROUTE, "work", now_iso=when.isoformat())
                    if not decision["allowed"]:
                        return False
                    reviewed_expiry = coord._parse_iso(decision["fresh_until"])
                    earliest_expiry = min(earliest_expiry, reviewed_expiry)
                    elapsed_deadline = min(elapsed_deadline, started + reviewed_expiry.timestamp() - requested_at)
                return True

            with coord._state_lock(state_dir):
                state = coord._load_state(state_dir)
                route = state["routes"][ROUTE]
                if route["block_generation"] != generation:
                    raise ValueError("The quota block changed while checking recovery")
                matching_block(state_dir, state, timer)
                checked_at = datetime.fromtimestamp(clock(), timezone.utc)
                if not recovery_fresh(checked_at):
                    raise ValueError("The account-bound quota sample expired")
                trusted = [sample for sample in route.get("observations", [])
                           if sample.get("reliability") in coord.TRUSTED_RELIABILITIES]
                reset_dates = {window: datetime.fromtimestamp(reset, timezone.utc) for window, reset in resets.items()}
                shared_samples = (sample for peer in coord._shared_quota_routes(state["routes"], route)
                                  for sample in peer.get("observations", [])
                                  if sample.get("reliability") in coord.TRUSTED_RELIABILITIES)
                for sample in shared_samples:
                    window = sample["window"]
                    if (window not in reset_dates or not sample.get("observed_at")
                            or coord._parse_iso(sample["observed_at"]) >= observed):
                        continue
                    previous_reset = coord._parse_iso(sample["reset_at"]) if sample.get("reset_at") else None
                    if previous_reset is not None and reset_dates[window] < previous_reset:
                        raise ValueError(f"The recovery reset for {window} is older than the trusted reset")
                    if remaining[window] > sample["remaining_pct"] and (
                        previous_reset is None or observed < previous_reset or reset_dates[window] == previous_reset
                    ):
                        raise ValueError(f"Remaining rose without a verified new reset for {window}")
                observations = [
                    {
                        "window": window, "remaining_pct": percent, "reliability": "verified",
                        "observed_at": observed.isoformat(),
                        "expires_at": min(observed + timedelta(seconds=60), reset_dates[window]).isoformat(),
                        "reset_at": reset_dates[window].isoformat(),
                        "source": "Codex App Server included-usage recovery",
                    }
                    for window, percent in remaining.items()
                ]
                retained = [
                    sample for sample in trusted
                    if (sample["window"] not in remaining
                        or (sample.get("observed_at") and coord._parse_iso(sample["observed_at"]) >= observed))
                ]
                route["observations"] = observations + retained
                coord._unblock_route(route, f"One-shot wake {path.stem}", observed.isoformat())
                if not eligible_at(state, checked_at):
                    raise ValueError("The recovery sample does not establish eligible quota")
                latest_goal = thread_goal(request, timer, "usageLimited", require_idle=True)
                if goal_identity(latest_goal) != timer["goal"] or latest_goal != goal:
                    raise ValueError("The saved goal changed before activation")
                if verify_spec is not None and verify_spec() != timer["spec_sha256"]:
                    raise ValueError("The canonical constitution changed before activation")
                activating_at = datetime.fromtimestamp(clock(), timezone.utc)
                if not recovery_fresh(activating_at):
                    raise ValueError("The account-bound quota sample expired")
                if not eligible_at(state, activating_at):
                    raise ValueError("Quota is no longer available for activation")
                if not recovery_fresh(datetime.fromtimestamp(clock(), timezone.utc)):
                    raise ValueError("The account-bound quota sample expired")
                result = request("thread/goal/set", {
                    "threadId": timer["thread"], "status": "active", "origin": "automatic",
                })
                active = result.get("goal") if isinstance(result, dict) else None
                if (not isinstance(active, dict) or active.get("status") != "active"
                        or active.get("threadId") != timer["thread"] or not isinstance(active.get("objective"), str)
                        or goal_identity(active) != timer["goal"]):
                    raise ValueError("Goal activation was declined or could not be verified")
                completed_at = datetime.fromtimestamp(clock(), timezone.utc)
                if not recovery_fresh(completed_at):
                    raise ValueError("The goal reported active after quota verification expired. The local quota block remains.")
                expiry = completed_at + timedelta(seconds=elapsed_deadline - time.monotonic())
                for sample in observations:
                    sample["expires_at"] = min(expiry, coord._parse_iso(sample["expires_at"])).isoformat()
                if not eligible_at(state, completed_at):
                    raise ValueError("The goal reported active after quota eligibility changed. The local quota block remains.")
                if not recovery_fresh(datetime.fromtimestamp(clock(), timezone.utc)):
                    raise ValueError("The goal reported active after quota verification expired. The local quota block remains.")
                coord._save_state(state_dir, state)
        outcome = "The saved Codex goal was reactivated."
    except (AttributeError, ImportError, KeyError, OSError, OverflowError, RuntimeError, TypeError, ValueError) as error:
        outcome = f"Codex wake needs attention. {error}"
    with coord._state_lock(state_dir):
        timer["status"] = "finished"
        timer["outcome"] = outcome
        coord._atomic_write_json(path, timer)
    return outcome


def accepted_spec(root):
    if root.resolve() != coord._primary_worktree(root).resolve():
        raise ValueError("Run tools/codex_wake.py from the primary worktree path")
    for relative in ("tools/codex_wake.py", "tools/coord.py"):
        accepted = subprocess.check_output(["git", "show", f"main:{relative}"], cwd=root)
        if (root / relative).read_bytes() != accepted:
            raise ValueError("Use the integrated Codex wake implementation from main")
    spec = subprocess.check_output(["git", "show", "main:docs/CONSTITUTION.md"], cwd=root)
    return sha256(spec).hexdigest()


def launch_job(label, root, timer_path, when):
    return {
        "Label": label,
        "ProgramArguments": [sys.executable, "-B", str(root / "tools" / "codex_wake.py"), "fire", str(timer_path)],
        "WorkingDirectory": str(root),
        "StartCalendarInterval": {
            "Month": when.month, "Day": when.day, "Hour": when.hour, "Minute": when.minute,
        },
        "EnvironmentVariables": {"PATH": os.environ["PATH"]},
    }


def arm(root, state_dir):
    spec = accepted_spec(root)
    worktree = Path(subprocess.check_output(
        ["git", "rev-parse", "--show-toplevel"], text=True
    ).strip()).resolve()
    if coord.default_state_dir(worktree) != state_dir:
        raise ValueError("Arm the wake from a worktree of this repository")
    thread = str(UUID(os.environ["CODEX_THREAD_ID"]))
    now = int(time.time())
    with coord._state_lock(state_dir):
        state = coord._load_state(state_dir)
        if (
            state["spec_sha256"] != spec or state["routes"][ROUTE].get("latched_block")
            or state["routes"][ROUTE].get("context_exhausted")
        ):
            raise ValueError("Arm the wake from the explicitly reactivated interactive session")
        timer = {"thread": thread, "worktree": str(worktree), "spec_sha256": state["spec_sha256"]}
    with app_server() as request:
        timer["goal"] = goal_identity(thread_goal(request, timer, "active"))
        account, _, resets = quota(request, now)
    window = min(resets, key=resets.get)
    reset = resets[window]
    due = (reset // 60 + 1) * 60
    timer.update(account=account, window=window, reset=reset, due=due, armed_at=now, status="armed")
    label = f"local.dotfiles.codex-wake.{thread}.{reset}"
    path = state_dir / "codex-wakes" / f"{label}.json"
    when = datetime.fromtimestamp(due)
    job = plistlib.dumps(launch_job(label, root, path, when))
    if len(job) > 65536:
        raise ValueError("The generated launchd job exceeds 65,536 bytes")
    plist = path.with_suffix(".plist")
    with coord._state_lock(state_dir):
        if path.exists() and json.loads(path.read_text())["status"] != "registration_failed":
            raise ValueError("A wake already exists for this thread and quota window")
        coord._atomic_write_json(path, timer)
        plist.write_bytes(job)
        try:
            subprocess.run(
                ["/bin/launchctl", "bootstrap", f"gui/{os.getuid()}", str(plist)], check=True, timeout=5
            )
        except (OSError, subprocess.SubprocessError):
            timer["status"] = "registration_failed"
            coord._atomic_write_json(path, timer)
            raise
    return path, when


def fire_job(path, state_dir, root):
    if path.parent != state_dir / "codex-wakes":
        raise ValueError("Timer must be in the shared project state")
    timer = json.loads(path.read_text())
    label = f"local.dotfiles.codex-wake.{UUID(timer['thread'])}.{int(timer['reset'])}"
    if path.name != f"{label}.json":
        raise ValueError("Timer filename does not match its registered launchd job")
    try:
        message = wake(path, state_dir, verify_spec=lambda: accepted_spec(root))
        if message:
            subprocess.run([
                "/usr/bin/osascript", "-e", "on run argv",
                "-e", 'display notification (item 1 of argv) with title "Codex quota reset"',
                "-e", "end run", message,
            ], check=True, timeout=5)
    finally:
        if json.loads(path.read_text())["status"] == "finished":
            subprocess.run([
                "/bin/launchctl", "bootout", f"gui/{os.getuid()}/{label}",
            ], check=True, timeout=5)


def main():
    parser = argparse.ArgumentParser(description="Arm one guarded Codex wake and macOS notification.")
    subcommands = parser.add_subparsers(dest="command", required=True)
    subcommands.add_parser("arm")
    fire = subcommands.add_parser("fire")
    fire.add_argument("timer", type=Path)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    state_dir = coord.default_state_dir(root)
    if args.command == "arm":
        path, when = arm(root, state_dir)
        print(f"{when.astimezone().isoformat()} {path}")
    else:
        fire_job(args.timer.resolve(), state_dir, root)


if __name__ == "__main__":
    main()
