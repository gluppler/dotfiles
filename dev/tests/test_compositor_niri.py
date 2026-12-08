import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

ADAPTER_PROPERTIES = (
    "compositorName",
    "activeWorkspace",
    "focusedOutput",
    "workspaceSnapshotReady",
    "workspaces",
    "focusedWindowTitle",
    "windows",
    "driveGauge",
    "commandMenuOpen",
    "lockOnTargetId",
)

ADAPTER_METHODS = (
    "focusWorkspace",
    "focusWorkspaceOn",
    "activeWorkspaceOn",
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
    windows: [], workspaces: [], lockOnTargetId: "", _focusedWindowId: "",
    _actionQueue: [], _actionPending: false, _stream: {connected: true},
    _commands: {connected: true, write(request) { this.request = request; }, flush() {}},
    _reconnectTimer: {restart() {}}, _windowsReady: false, _workspacesReady: false,
};
state.root = state;
Object.defineProperty(state, "lockOnTarget", {
    get: () => state.windows.find(window => window.id === state.lockOnTargetId),
});
const context = vm.createContext(state);
for (const name of ["_parseEvent", "_hasWindow", "_activateWorkspace", "activeWorkspaceOn",
                    "workspaceOn", "_dropCommands", "_disconnect", "_drainQueue", "_exec",
                    "focusWindow", "focusWorkspace", "focusWorkspaceOn", "spawnCommand",
                    "toggleTarget", "cycleTarget", "focusTarget"]) {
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
const windows = ids.map((id, index) =>
    '{"id":' + id + ',"title":' + JSON.stringify(title) + ',"is_focused":' + (index === 1) + '}');
onRead('{"WindowsChanged":{"windows":[' + windows.join(",") + ']}}');
assert.deepEqual(Array.from(state.windows, window => window.id), ids);
assert.equal(state.windows[2].title, title);
assert.equal(state.focusWindow(ids[2]), false);
assert.equal(state._actionQueue.length, 0);
state.toggleTarget();
assert.equal(state.lockOnTargetId, "", "both snapshots are required");
onRead('{"WorkspacesChanged":{"workspaces":[{"id":34,"idx":2,"output":"DP-1","is_active":true},{"id":35,"idx":7,"output":"eDP-1","is_focused":true}]}}');
state.toggleTarget();
assert.equal(state.lockOnTargetId, ids[1], "lock the focused window");
assert.equal(state._commands.request, undefined, "locking must not move focus");
onRead('{"WindowFocusChanged":{"id":' + ids[2] + '}}');
onRead('{"WindowOpenedOrChanged":{"window":{"id":' + ids[1] + ',"title":"Renamed","app_id":"editor","is_focused":false}}}');
assert.equal(state.lockOnTargetId, ids[1], "focus changes must not retarget");
assert.equal(state.lockOnTarget.app_id, "editor");
state.focusTarget();
assert.equal(state._commands.request, '{"Action":{"FocusWindow":{"id":' + ids[1] + '}}}\n');
state._actionPending = false;
assert.equal(state.cycleTarget(1), true);
assert.equal(state.lockOnTargetId, ids[2]);
state.cycleTarget(1);
assert.equal(state.lockOnTargetId, ids[0], "next wraps");
state.cycleTarget(-1);
assert.equal(state.lockOnTargetId, ids[2], "previous wraps");
state.toggleTarget();
assert.equal(state.lockOnTargetId, "", "release without retargeting");
onRead('{"WindowFocusChanged":{"id":null}}');
state.toggleTarget();
assert.equal(state.cycleTarget(1), false);
assert.equal(state.focusTarget(), false);
assert.equal(state.lockOnTargetId, "", "no focused window means no lock or cycle");
state._dropCommands();
assert.equal(state.activeWorkspaceOn("DP-1"), 2);
assert.equal(state.activeWorkspaceOn("eDP-1"), 0);
onRead('{"WorkspaceActivated":{"id":35,"focused":false}}');
assert.equal(state.activeWorkspaceOn("DP-1"), 2);
assert.equal(state.activeWorkspaceOn("eDP-1"), 7);
onRead('{"WorkspaceActivated":{"id":34,"focused":true}}');
assert.equal(state.workspaces.find(workspace => workspace.is_focused).output, "DP-1");
assert.equal(state.activeWorkspaceOn("eDP-1"), 7);
state.focusWorkspaceOn("eDP-1", 7);
assert.deepEqual(JSON.parse(state._commands.request), {Action: {FocusWorkspace: {reference: {Id: 35}}}});
assert.equal(state.focusWorkspaceOn("DP-1", 7), false);
assert.equal(state._actionQueue.length, 0);
onRead('{"WindowFocusChanged":{"id":' + ids[1] + '}}');
state.toggleTarget();
state.focusTarget();
state.focusWindow(ids[2]);
onRead('{"WindowClosed":{"id":' + ids[1] + '}}');
assert.deepEqual(Array.from(state.windows, window => window.id), [ids[0], ids[2]]);
assert.equal(state.lockOnTargetId, "", "closing the target releases the lock immediately");
state.toggleTarget();
assert.equal(state.lockOnTargetId, "", "closing the focused window clears stale focus");
state._actionPending = false;
state._drainQueue();
assert.equal(state._commands.request, '{"Action":{"FocusWindow":{"id":' + ids[2] + '}}}\n');
state._actionPending = false;
state.spawnCommand(["foot", "-e", "yazi"]);
assert.deepEqual(JSON.parse(state._commands.request), {Action: {Spawn: {command: ["foot", "-e", "yazi"]}}});
onRead('{"WindowFocusChanged":{"id":' + ids[2] + '}}');
state.toggleTarget();
assert.equal(state.lockOnTargetId, ids[2]);
onRead('{"WindowsChanged":{"windows":[' + windows[0] + ']}}');
assert.equal(state.lockOnTargetId, "");
onRead('{"WindowOpenedOrChanged":{"window":' + windows[1] + '}}');
state.toggleTarget();
state.focusTarget();
assert.equal(state.lockOnTargetId, ids[1]);
assert.equal(state._actionQueue.length, 1);
state._stream.connected = false;
state._disconnect();
assert.equal(state.lockOnTargetId, "", "disconnect releases the lock");
assert.equal(state.windows.length, 0);
assert.equal(state.activeWorkspaceOn("eDP-1"), 0);
assert.equal(state._actionQueue.length, 0);
assert.equal(state._commands.connected, false);
assert.equal(state._actionPending, false);
state._stream.connected = true;
onRead('{"WindowsChanged":{"windows":[' + windows[1] + ']}}');
onRead('{"WorkspacesChanged":{"workspaces":[]}}');
assert.equal(state.lockOnTargetId, "", "a reused ID must not restore an old lock");
assert.equal(state.focusTarget(), false);
assert.equal(state.spawnCommand(["foot"]), true);
state._stream.connected = false;
state._disconnect();
assert.equal(state.spawnCommand(["foot"]), false);
assert.equal(state._actionQueue.length, 0);
"""],
            input=source.read_text("utf-8"),
            text=True,
            capture_output=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_lock_on_keys_reach_the_shell_handler(self) -> None:
        niri = (ROOT / "modules/home/compositor/niri/default.nix").read_text("utf-8")
        shell = (ROOT / "config/quickshell/shell.qml").read_text("utf-8")
        handler = shell.split('target: "lockOn"', 1)[1].split("IpcHandler", 1)[0]
        for key, verb, action in (
            ("T", "toggle", "toggleTarget()"),
            ("bracketright", "cycle", "cycleTarget(1)"),
            ("bracketleft", "previous", "cycleTarget(-1)"),
        ):
            with self.subTest(key=key):
                self.assertIn(
                    f'Mod+{key} repeat=false {{ spawn "quickshell" "ipc" "call" "lockOn" "{verb}"; }}',
                    niri,
                )
                self.assertIn(f"function {verb}(): void {{ compositorAdapter.{action} }}", handler)
        self.assertIn("function focus(): void { compositorAdapter.focusTarget() }", handler)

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
            'include optional=true ${builtins.toJSON (config.xdg.configHome + "/niri/outputs.kdl")}',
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
