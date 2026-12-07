#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Callable

sys.path.insert(0, str(Path(__file__).resolve().parent))
import coord
from peer_telemetry import AGY_ROUTE, CODEX_ROUTE

PEERS = {
    "claude": ("claude", "claude", "claude:claude-code"),
    "codex": ("codex", "codex", CODEX_ROUTE),
    "gemini": ("agy", "agy", AGY_ROUTE),
}
MAX_HOPS = 3
MAX_TEXT = 800
COOLDOWN = timedelta(seconds=120)
READY = {"idle", "done"}
CMD = "python3 -B tools/peer_ping.py"

Herdr = Callable[[list[str]], dict[str, Any]]


def _iso(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).isoformat()


def _box(state_dir: Path, peer: str) -> Path:
    return state_dir / "messages" / f"{peer}.json"


def _load(state_dir: Path, peer: str) -> list[dict[str, Any]]:
    try:
        data = json.loads(_box(state_dir, peer).read_text("utf-8"))
    except (OSError, ValueError):
        return []
    return data if isinstance(data, list) else []


def _save(state_dir: Path, peer: str, box: list[dict[str, Any]]) -> None:
    coord._atomic_write_json(_box(state_dir, peer), box)


def _clean(text: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[\x00-\x1f\x7f]", " ", text)).strip()[:MAX_TEXT]


def run_herdr(args: list[str]) -> dict[str, Any]:
    proc = subprocess.run(["herdr", *args], capture_output=True, text=True, timeout=20, check=True)
    return json.loads(proc.stdout or "{}")


def worktrees(repo: Path | None = None) -> dict[str, Path]:
    cmd = ["git"] + (["-C", str(repo)] if repo else []) + ["worktree", "list", "--porcelain"]
    out = subprocess.run(cmd, capture_output=True, text=True, check=True).stdout
    found: dict[str, list[Path]] = {}
    for line in out.splitlines():
        if line.startswith("worktree "):
            path = Path(line[9:]).resolve()
            found.setdefault(path.name, []).append(path)
    return {name: paths[0] for name, paths in found.items() if len(paths) == 1}


def _bound_pane(peer: str, agents: list[dict[str, Any]], trees: dict[str, Path], route: dict[str, Any]) -> str | dict:
    kind, folder, _ = PEERS[peer]
    tree = trees.get(folder)
    if tree is None:
        return "no worktree"
    hits = [a for a in agents if a.get("agent") == kind
            and Path(a.get("foreground_cwd") or a.get("cwd") or "/").resolve() == tree]
    if len(hits) != 1:
        return f"{len(hits)} matching panes"
    session = hits[0].get("agent_session") or {}
    if session.get("kind") != "id" or not session.get("value"):
        return "unbound identity"
    if route.get("session") and route["session"] != session["value"]:
        return "session mismatch"
    return hits[0]


def wake(state_dir: Path, peer: str, text: str, hops: int, now: datetime,
         herdr: Herdr = run_herdr, trees: dict[str, Path] | None = None) -> str:
    if hops >= MAX_HOPS:
        return "queued: hop limit"
    route_id = PEERS[peer][2]
    decision = coord.evaluate_route(state_dir, route_id, "work", now_iso=_iso(now))
    if not decision.get("allowed"):
        return f"queued: {decision.get('reason')}"
    last = max((m.get("woke_at") or "" for m in _load(state_dir, peer)), default="")
    if last and now - datetime.fromisoformat(last) < COOLDOWN:
        return "queued: cooldown"
    try:
        trees = worktrees() if trees is None else trees
        with coord._state_lock(state_dir):
            route = dict(coord._load_state(state_dir)["routes"].get(route_id) or {})
        agents = herdr(["agent", "list"]).get("result", {}).get("agents", [])
        pane = _bound_pane(peer, agents, trees, route)
        if isinstance(pane, str):
            return f"queued: {pane}"
        status = pane.get("agent_status")
        if status not in READY:
            return f"queued: target is {status}"
        herdr(["agent", "prompt", pane["pane_id"], text])
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        return f"queued: herdr unavailable ({type(exc).__name__})"
    return "delivered"


def _mark_woke(state_dir: Path, peer: str, ids: set[str], status: str, now: datetime) -> None:
    with coord._state_lock(state_dir):
        box = _load(state_dir, peer)
        for m in box:
            if m["id"] in ids:
                m["live"] = status
                if status == "delivered":
                    m["woke_at"] = _iso(now)
        _save(state_dir, peer, box)


def send(state_dir: Path, sender: str, to: str, text: str, task: str = "", reply_to: str = "",
         now: datetime | None = None, herdr: Herdr = run_herdr, trees: dict[str, Path] | None = None) -> dict[str, Any]:
    if sender not in PEERS or to not in PEERS or sender == to:
        raise ValueError("sender and recipient must be two different peers: " + ", ".join(PEERS))
    body = _clean(text)
    if not body:
        raise ValueError("empty message")
    now = now or datetime.now(timezone.utc)
    parent = next((m for m in _load(state_dir, sender) if m["id"] == reply_to), None) if reply_to else None
    msg = {"id": uuid.uuid4().hex[:10], "from": sender, "to": to, "task": _clean(task)[:80], "text": body,
           "reply_to": reply_to or None, "hops": parent["hops"] + 1 if parent else 0,
           "at": _iso(now), "read": False, "live": "queued"}
    with coord._state_lock(state_dir):
        box = _load(state_dir, to)
        box.append(msg)
        _save(state_dir, to, box)
    prompt = (f"Peer message {msg['id']} from {sender}" + (f" on {msg['task']}" if msg["task"] else "") + f": {body} "
              f"| Check your own route first. Read and acknowledge: {CMD} inbox --peer {to} --ack "
              f"| Reply: {CMD} send --from {to} --to {sender} --reply-to {msg['id']} \"...\"")
    msg["live"] = wake(state_dir, to, prompt, msg["hops"], now, herdr, trees)
    _mark_woke(state_dir, to, {msg["id"]}, msg["live"], now)
    return msg


def inbox(state_dir: Path, peer: str, ack: bool = False) -> list[dict[str, Any]]:
    with coord._state_lock(state_dir):
        box = _load(state_dir, peer)
        unread = [dict(m) for m in box if not m.get("read")]
        if ack and unread:
            for m in box:
                m["read"] = True
            _save(state_dir, peer, box)
    return unread


def deliver(state_dir: Path, now: datetime | None = None, herdr: Herdr = run_herdr,
            trees: dict[str, Path] | None = None) -> dict[str, str]:
    now = now or datetime.now(timezone.utc)
    report = {}
    for peer in PEERS:
        waiting = [m for m in _load(state_dir, peer)
                   if not m.get("read") and m.get("live") != "delivered" and m.get("hops", 0) < MAX_HOPS]
        if not waiting:
            continue
        senders = ", ".join(sorted({m["from"] for m in waiting}))
        prompt = (f"{len(waiting)} unread peer messages from {senders}. Check your own route first, then read and "
                  f"acknowledge: {CMD} inbox --peer {peer} --ack")
        report[peer] = wake(state_dir, peer, prompt, 0, now, herdr, trees)
        _mark_woke(state_dir, peer, {m["id"] for m in waiting}, report[peer], now)
    return report


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="Ping a peer agent: queued in shared state, woken through Herdr when safe")
    ap.add_argument("--state-dir", type=Path)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("send")
    s.add_argument("--from", dest="sender", required=True, choices=sorted(PEERS))
    s.add_argument("--to", required=True, choices=sorted(PEERS))
    s.add_argument("--task", default="")
    s.add_argument("--reply-to", default="")
    s.add_argument("text")
    i = sub.add_parser("inbox")
    i.add_argument("--peer", required=True, choices=sorted(PEERS))
    i.add_argument("--ack", action="store_true")
    sub.add_parser("deliver")
    args = ap.parse_args(argv)
    state_dir = args.state_dir or coord.default_state_dir()
    if args.cmd == "send":
        out: Any = send(state_dir, args.sender, args.to, args.text, args.task, args.reply_to)
    elif args.cmd == "inbox":
        out = inbox(state_dir, args.peer, args.ack)
    else:
        out = deliver(state_dir)
    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
