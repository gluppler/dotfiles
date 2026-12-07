from __future__ import annotations

import json
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import coord
import peer_ping as pp

NOW = datetime(2026, 12, 7, 4, 0, tzinfo=timezone.utc)
CLAUDE_ID = "55c51b1a-a9af-4fe6-8456-29ec1f24ed69"


class FakeHerdr:
    def __init__(self, agents: list[dict]) -> None:
        self.agents = agents
        self.prompts: list[tuple[str, str]] = []

    def __call__(self, args: list[str]) -> dict:
        if args[:2] == ["agent", "list"]:
            return {"result": {"agents": self.agents}}
        if args[:2] == ["agent", "prompt"]:
            self.prompts.append((args[2], args[3]))
            return {"result": {}}
        raise AssertionError(args)


class PeerPingTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.trees = {name: (self.root / name).resolve() for name in ("claude", "codex", "agy")}
        self.state_dir = self.seed()

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def seed(self, gemini: str = "available", claude: str = "available") -> Path:
        state_dir = self.root / f"state-{gemini}-{claude}"
        seed = self.root / "seed.json"
        seed.write_text(json.dumps({"version": 1, "routes": [
            {"peer": "Claude", "harness": "claude code", "availability": claude},
            {"peer": "Codex", "harness": "current codex session", "availability": "available"},
            {"peer": "Gemini", "harness": "antigravity cli", "session": pp.AGY_ROUTE.rsplit(":", 1)[1],
             "availability": gemini},
        ]}))
        state_dir.mkdir()
        coord.init_state(state_dir, seed)
        for route in ("claude:claude-code", pp.CODEX_ROUTE, pp.AGY_ROUTE):
            if route == pp.AGY_ROUTE and gemini != "available":
                continue
            coord.record_observation(state_dir, route, "5h", 80.0, (NOW - timedelta(minutes=1)).isoformat(),
                                     (NOW + timedelta(hours=1)).isoformat(), "test", reliability="verified_local")
        return state_dir

    def agent(self, kind: str, folder: str, status: str = "idle", session: str | None = None, pane: str = "") -> dict:
        found = {"agent": kind, "agent_status": status, "pane_id": pane or f"{folder}:p1",
                 "foreground_cwd": str(self.trees[folder])}
        if session:
            found["agent_session"] = {"kind": "id", "value": session}
        return found

    def herdr(self, *extra: dict) -> FakeHerdr:
        return FakeHerdr([
            self.agent("claude", "claude", session=CLAUDE_ID),
            self.agent("agy", "agy", session=pp.AGY_ROUTE.rsplit(":", 1)[1]),
            self.agent("codex", "codex"),
            *extra,
        ])

    def send(self, herdr: FakeHerdr, sender: str = "claude", to: str = "gemini", text: str = "Ready for review?",
             reply_to: str = "", state_dir: Path | None = None, at: datetime = NOW) -> dict:
        return pp.send(state_dir or self.state_dir, sender, to, text, "phase-24a", reply_to, at, herdr, self.trees)

    def test_idle_bound_peer_is_woken_and_the_message_is_kept(self) -> None:
        h = self.herdr()
        msg = self.send(h)
        self.assertEqual(msg["live"], "delivered")
        self.assertEqual(h.prompts[0][0], "agy:p1")
        self.assertIn(msg["id"], h.prompts[0][1])
        self.assertIn("inbox --peer gemini --ack", h.prompts[0][1])
        unread = pp.inbox(self.state_dir, "gemini", ack=True)
        self.assertEqual([m["text"] for m in unread], ["Ready for review?"])
        self.assertEqual(pp.inbox(self.state_dir, "gemini"), [])

    def test_unbound_codex_is_queued_not_prompted(self) -> None:
        h = self.herdr()
        msg = self.send(h, to="codex")
        self.assertEqual(msg["live"], "queued: unbound identity")
        self.assertEqual(h.prompts, [])
        self.assertEqual(len(pp.inbox(self.state_dir, "codex")), 1)

    def test_codex_binds_by_folder_whatever_branch_it_is_on(self) -> None:
        h = FakeHerdr([self.agent("codex", "codex", session="019a-codex-thread")])
        self.assertEqual(self.send(h, to="codex")["live"], "delivered")

    def test_latched_or_blocked_route_is_never_prompted(self) -> None:
        h = self.herdr()
        state_dir = self.seed(gemini="quota_exhausted")
        msg = self.send(h, state_dir=state_dir)
        self.assertTrue(msg["live"].startswith("queued: Latched block"), msg["live"])
        self.assertEqual(h.prompts, [])
        self.assertEqual(pp.deliver(state_dir, NOW, h, self.trees)["gemini"], msg["live"])
        self.assertEqual(h.prompts, [])

    def test_a_peer_below_the_drain_line_is_not_woken(self) -> None:
        coord.record_observation(self.state_dir, pp.AGY_ROUTE, "5h", 6.0, NOW.isoformat(),
                                 (NOW + timedelta(hours=1)).isoformat(), "test", reliability="verified_local")
        h = self.herdr()
        self.assertTrue(self.send(h)["live"].startswith("queued: "))
        self.assertEqual(h.prompts, [])

    def test_busy_peer_is_queued_then_woken_once_when_idle(self) -> None:
        h = FakeHerdr([self.agent("agy", "agy", status="working", session=pp.AGY_ROUTE.rsplit(":", 1)[1])])
        self.assertEqual(self.send(h)["live"], "queued: target is working")
        self.assertEqual(self.send(h, text="Second note")["live"], "queued: target is working")
        h.agents[0]["agent_status"] = "done"
        self.assertEqual(pp.deliver(self.state_dir, NOW, h, self.trees), {"gemini": "delivered"})
        self.assertEqual(len(h.prompts), 1)
        self.assertIn("2 unread peer messages from claude", h.prompts[0][1])
        self.assertEqual(pp.deliver(self.state_dir, NOW + timedelta(minutes=5), h, self.trees), {})

    def test_cooldown_limits_live_wakes(self) -> None:
        h = self.herdr()
        self.assertEqual(self.send(h)["live"], "delivered")
        self.assertEqual(self.send(h, at=NOW + timedelta(seconds=30))["live"], "queued: cooldown")
        self.assertEqual(self.send(h, at=NOW + timedelta(minutes=3))["live"], "delivered")

    def test_reply_chains_stop_waking_at_the_hop_limit(self) -> None:
        h = self.herdr()
        at, sender, to, reply = NOW, "claude", "gemini", ""
        lives = []
        for _ in range(pp.MAX_HOPS + 1):
            msg = self.send(h, sender, to, "ping", reply, at=at)
            lives.append(msg["live"])
            at += timedelta(minutes=3)
            sender, to, reply = to, sender, msg["id"]
        self.assertEqual(lives[:pp.MAX_HOPS], ["delivered"] * pp.MAX_HOPS)
        self.assertEqual(lives[-1], "queued: hop limit")

    def test_ambiguous_or_mismatched_panes_are_refused(self) -> None:
        extra = self.agent("agy", "agy", session=pp.AGY_ROUTE.rsplit(":", 1)[1], pane="agy:p2")
        self.assertEqual(self.send(self.herdr(extra))["live"], "queued: 2 matching panes")
        h = FakeHerdr([self.agent("agy", "agy", session="someone-else")])
        self.assertEqual(self.send(h, at=NOW + timedelta(minutes=3))["live"], "queued: session mismatch")
        self.assertEqual(h.prompts, [])

    def test_text_is_one_bounded_line_and_inputs_are_checked(self) -> None:
        h = self.herdr()
        msg = self.send(h, text="line one\nline two\x1b[31m" + "x" * 2000)
        self.assertNotIn("\n", h.prompts[0][1])
        self.assertNotIn("\x1b", h.prompts[0][1])
        self.assertLessEqual(len(msg["text"]), pp.MAX_TEXT)
        for sender, to, text in (("claude", "claude", "x"), ("claude", "nobody", "x"), ("claude", "codex", " \n ")):
            with self.assertRaises(ValueError):
                pp.send(self.state_dir, sender, to, text, now=NOW, herdr=h, trees=self.trees)

    def test_herdr_failure_keeps_the_message_queued(self) -> None:
        def broken(args: list[str]) -> dict:
            raise pp.subprocess.TimeoutExpired("herdr", 20)
        msg = pp.send(self.state_dir, "codex", "claude", "hello", now=NOW, herdr=broken, trees=self.trees)
        self.assertEqual(msg["live"], "queued: herdr unavailable (TimeoutExpired)")
        self.assertEqual(len(pp.inbox(self.state_dir, "claude")), 1)


if __name__ == "__main__":
    unittest.main()
