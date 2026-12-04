import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

ADAPTER_PROPERTIES = (
    "compositorName",
    "activeWorkspace",
    "workspaces",
    "focusedWindowTitle",
    "windows",
    "driveGauge",
    "commandMenuOpen",
    "lockOnTargetId",
)

ADAPTER_METHODS = (
    "focusWorkspace",
    "focusWindow",
    "spawnCommand",
    "toggleCommandMenu",
    "cycleTarget",
)


class CompositorMangowmTests(unittest.TestCase):
    def test_configuration_uses_the_locked_mangowm_option_names(self) -> None:
        config = (ROOT / "modules/home/compositor/mangowm/default.nix").read_text("utf-8")
        for key in (
            "gap_inner_horizontal", "gap_inner_vertical", "gap_outer_horizontal",
            "gap_outer_vertical", "border_px", "focus_color", "border_color",
        ):
            self.assertIn(f"    {key}=", config)
        self.assertIn("    exec_once=quickshell", config)
        self.assertNotRegex(config, r"(?m)^\s*(gappih|gappiv|gappoh|gappov|borderpx|focuscolor|bordercolor|exec-once)=")

    def test_monitor_selection_and_queued_actions_follow_live_snapshots(self) -> None:
        source = ROOT / "modules/home/compositor/mangowm/Adapter.qml"
        result = subprocess.run(
            ["node", "-e", r"""
const assert = require("node:assert/strict");
const vm = require("node:vm");
const source = require("node:fs").readFileSync(0, "utf8");
const state = {
    windows: [], workspaces: [], lockOnTargetId: "", focusedWindowTitle: "", activeWorkspace: 0,
    _actionQueue: [], _actionProc: {running: true}, _reconnectTimer: {restart() {}},
    _clientStreamProc: {running: true}, _monitorStreamProc: {running: true},
    _clientsReady: false, _monitorsReady: false,
};
const context = vm.createContext(state);
for (const name of ["_acceptClients", "_acceptMonitors", "_hasWindow", "_disconnect",
                    "_drainQueue", "_exec", "focusWindow"]) {
    const start = source.indexOf("    function " + name + "(");
    const end = source.indexOf("\n    }", start) + 6;
    assert.ok(start >= 0 && end > start, name);
    vm.runInContext(source.slice(start, end), context);
}
const secondary = {name: "DP-2", active: false, tags: [{index: 8, is_active: true}]};
const primary = {name: "DP-1", active: true, tags: [{index: 4, is_active: false}, {index: 3, is_active: true}]};
const clients = [
    {id: 10, title: "One", monitor: "DP-1", tags: [3, 4]},
    {id: 20, appid: "Two", monitor: "DP-2", tags: [8], is_focused: true},
    {title: "missing id"},
];
state._acceptMonitors({monitors: [secondary, primary]});
assert.equal(state.activeWorkspace, 3);
assert.deepEqual(Array.from(state.workspaces, tag => tag.index), [4, 3]);
state.focusWindow("20");
assert.equal(state._actionQueue.length, 0);
state._acceptClients({clients});
assert.equal(state.focusedWindowTitle, "Two");
assert.deepEqual(Array.from(state.windows, window => window.id), ["10", "20"]);
assert.deepEqual(Array.from(state.windows[0].tags), [3, 4]);
state.focusWindow("10");
state.focusWindow("20");
state.lockOnTargetId = "10";
state._acceptClients({clients: clients.slice(1)});
assert.equal(state.lockOnTargetId, "");
state._actionProc.running = false;
state._drainQueue();
assert.equal(state._actionProc.command.at(-1), "client,20");
state._acceptMonitors({monitors: [{...secondary, active: true}, {...primary, active: false}]});
assert.equal(state.activeWorkspace, 8);
state._disconnect();
assert.equal(state.windows.length, 0);
assert.equal(state.workspaces.length, 0);
assert.equal(state.activeWorkspace, 0);
assert.equal(state._clientStreamProc.running, false);
assert.equal(state._monitorStreamProc.running, false);
"""],
            input=source.read_text("utf-8"),
            text=True,
            capture_output=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_mangowm_adapter_matches_contract_ipc_queue_and_no_hex(self) -> None:
        src = (ROOT / "modules/home/compositor/mangowm/Adapter.qml").read_text("utf-8")
        self.assertIn('compositorName: "mangowm"', src)
        for prop in ADAPTER_PROPERTIES:
            self.assertRegex(src, rf"\bproperty\s+\S+\s+{prop}:")
        for method in ADAPTER_METHODS:
            self.assertRegex(src, rf"\bfunction\s+{method}\s*\(")
        for token in (
            '"watch", "all-clients"',
            '"watch", "all-monitors"',
            '"dispatch", "focusid"',
            "_actionQueue",
            "_reconnectTimer",
        ):
            self.assertIn(token, src)
        self.assertIsNone(re.search(r"#[0-9a-fA-F]{6}\b", src))


if __name__ == "__main__":
    unittest.main()
