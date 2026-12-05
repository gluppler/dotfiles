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


class CompositorNiriTests(unittest.TestCase):
    def test_window_identity_and_queued_action_follow_live_snapshots(self) -> None:
        source = ROOT / "modules/home/compositor/niri/Adapter.qml"
        result = subprocess.run(
            ["node", "-e", r"""
const assert = require("node:assert/strict");
const vm = require("node:vm");
const source = require("node:fs").readFileSync(0, "utf8");
const state = {
    windows: [], workspaces: [], lockOnTargetId: "", focusedWindowTitle: "",
    _actionQueue: [], _actionProc: {running: true}, _reconnectTimer: {restart() {}},
    _windowsReady: false, _workspacesReady: false,
};
state.root = state;
const context = vm.createContext(state);
for (const name of ["_parseEvent", "_hasWindow", "_disconnect", "_drainQueue", "_exec", "focusWindow"]) {
    const start = source.indexOf("    function " + name + "(");
    const end = source.indexOf("\n    }", start) + 6;
    assert.ok(start >= 0 && end > start, name);
    vm.runInContext(source.slice(start, end), context);
}
const start = source.indexOf("function(line) {");
const end = source.indexOf("\n        }\n    }", start);
const onRead = vm.runInContext("(" + source.slice(start, end).trimEnd() + ")", context);
const ids = ["9007199254740992", "9007199254740993", "18446744073709551615"];
const title = 'metadata "id":123, and a backslash \\';
const windows = ids.map(id => '{"id":' + id + ',"title":' + JSON.stringify(title) + '}');
onRead('{"WindowsChanged":{"windows":[' + windows.join(",") + ']}}');
assert.deepEqual(Array.from(state.windows, window => window.id), ids);
assert.equal(state.windows[2].title, title);
state.focusWindow(ids[2]);
assert.equal(state._actionQueue.length, 0);
onRead('{"WorkspacesChanged":{"workspaces":[{"id":34,"idx":2,"is_active":true},{"id":35,"idx":7,"is_focused":true}]}}');
assert.equal(state.activeWorkspace, 7);
state.focusWindow(ids[1]);
state.focusWindow(ids[2]);
onRead('{"WindowClosed":{"id":' + ids[1] + '}}');
assert.deepEqual(Array.from(state.windows, window => window.id), [ids[0], ids[2]]);
state._actionProc.running = false;
state._drainQueue();
assert.equal(state._actionProc.command.at(-1), ids[2]);
state.lockOnTargetId = ids[2];
onRead('{"WindowsChanged":{"windows":[' + windows[0] + ']}}');
assert.equal(state.lockOnTargetId, "");
state._disconnect();
assert.equal(state.windows.length, 0);
assert.equal(state.activeWorkspace, 0);
assert.equal(state._actionQueue.length, 0);
assert.equal(state._actionProc.running, false);
"""],
            input=source.read_text("utf-8"),
            text=True,
            capture_output=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_niri_adapter_matches_contract_events_queue_and_no_hex(self) -> None:
        src = (ROOT / "modules/home/compositor/niri/Adapter.qml").read_text("utf-8")
        self.assertIn('compositorName: "niri"', src)
        for prop in ADAPTER_PROPERTIES:
            self.assertRegex(src, rf"\bproperty\s+\S+\s+{prop}:")
        for method in ADAPTER_METHODS:
            self.assertRegex(src, rf"\bfunction\s+{method}\s*\(")
        for token in ("WindowOpenedOrChanged", "WindowClosed", "_actionQueue", "_reconnectTimer"):
            self.assertIn(token, src)
        self.assertIsNone(re.search(r"#[0-9a-fA-F]{6}\b", src))

        niri_src = (ROOT / "modules/home/compositor/niri/default.nix").read_text("utf-8")
        for token in (
            "lxqt-policykit",
            "QT_QPA_PLATFORMTHEME=generic",
            'spawn-at-startup "env" "QT_QPA_PLATFORMTHEME=generic" "quickshell"',
            "Mod+R",
            "Mod+Shift+R",
            "Mod+Shift+N",
            "Mod+Shift+F",
        ):
            self.assertIn(token, niri_src)
        self.assertNotIn("services.polkit-gnome.enable = true", niri_src)


if __name__ == "__main__":
    unittest.main()
