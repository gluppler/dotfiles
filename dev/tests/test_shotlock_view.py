import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class ShotlockViewTests(unittest.TestCase):
    def test_picker_accepts_plain_and_keypad_keys_only(self):
        view = (ROOT / "config/quickshell/Shotlock.qml").read_text("utf-8")
        result = subprocess.run(["node", "-e", r"""
const assert = require("node:assert/strict");
const vm = require("node:vm");
const qml = require("node:fs").readFileSync(0, "utf8");
const keys = {KeypadModifier: 1, Key_Space: 32, Key_Return: 13, Key_Enter: 14, Key_Escape: 27};
const actions = [];
const handler = vm.runInNewContext("(" + qml.match(/Keys\.onPressed: (event => \{[\s\S]+?\n    \})/)[1] + ")", {
    Qt: keys, cursorId: "42", targets: {
        mark(id) { actions.push(["mark", id]); },
        advance() { actions.push(["advance"]); },
        dismiss() { actions.push(["dismiss"]); },
    },
});
const press = (key, modifiers, isAutoRepeat = false) => {
    const event = {key, modifiers, isAutoRepeat, accepted: false};
    handler(event);
    return event.accepted;
};
assert.equal(press(keys.Key_Space, 2), false, "modified Space must not mark");
assert.equal(press(keys.Key_Return, 2), false, "modified Enter must not commit");
assert.deepEqual(actions, []);
assert.equal(press(keys.Key_Space, 0), true);
assert.equal(press(keys.Key_Return, 0, true), true);
assert.equal(press(keys.Key_Enter, keys.KeypadModifier), true);
assert.equal(press(keys.Key_Escape, 0), true);
assert.deepEqual(actions, [["mark", "42"], ["advance"], ["dismiss"]]);
"""], input=view, text=True, capture_output=True, timeout=15)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_stock_chord_opens_the_lazy_picker_and_routes_its_keys(self):
        niri = (ROOT / "config/niri/default.nix").read_text("utf-8")
        shell = (ROOT / "config/quickshell/shell.qml").read_text("utf-8")
        home = (ROOT / "config/quickshell/default.nix").read_text("utf-8")
        view = (ROOT / "config/quickshell/Shotlock.qml").read_text("utf-8")
        self.assertIn('Mod+Shift+T repeat=false { spawn "quickshell" "ipc" "call" "shotlock" "toggle"; }', niri)
        self.assertIn('target: "shotlock"', shell)
        self.assertIn('xdg.configFile."quickshell/Shotlock.qml".source', home)
        panel = shell.split('id: shotlockWindow', 1)[1]
        self.assertIn("active: shotlockWindow.visible", panel)
        self.assertIn("WlrKeyboardFocus.Exclusive : WlrKeyboardFocus.None", panel)
        self.assertIn("targets: compositorAdapter.targetModel", panel)
        self.assertIn("case Qt.Key_Space: if (!event.isAutoRepeat) targets.mark(cursorId)", view)
        self.assertIn("case Qt.Key_Enter: if (!event.isAutoRepeat) targets.advance()", view)
        self.assertIn("case Qt.Key_Escape: targets.dismiss()", view)

    def test_assistive_selection_and_execution_hint_match_the_picker(self):
        view = (ROOT / "config/quickshell/Shotlock.qml").read_text("utf-8")
        self.assertIn("Accessible.role: Accessible.CheckBox", view)
        self.assertIn("Accessible.checked: mark >= 0", view)
        self.assertIn("Accessible.focused: root.activeFocus && index === root.cursor", view)
        self.assertIn("Accessible.onToggleAction: root.targets.mark(modelData.id)", view)
        self.assertIn('root.targets.phase === "executing" ? "Esc 残りの移動を停止"', view)

    def test_workspace_labels_reuse_the_drive_form_titles(self):
        view = (ROOT / "config/quickshell/Shotlock.qml").read_text("utf-8")
        shell = (ROOT / "config/quickshell/shell.qml").read_text("utf-8")
        panel = shell.split("id: shotlockWindow", 1)[1]
        self.assertIn("driveForms: root.driveFormProfiles", panel)
        self.assertEqual(view.count("root.workspaceLabel(place)"), 2)
        result = subprocess.run(["node", "-e", r"""
const assert = require("node:assert/strict");
const vm = require("node:vm");
const fs = require("node:fs");
const view = fs.readFileSync(0, "utf8");
const shell = fs.readFileSync(process.argv[1], "utf8");
const driveForms = vm.runInNewContext(shell.match(/driveFormProfiles: (\[[\s\S]+?\n    \])/)[1]);
const workspaceLabel = vm.runInNewContext("(" + view.match(/function workspaceLabel\(workspace\) \{[\s\S]+?\n    \}/)[0] + ")", {driveForms});
assert.equal(workspaceLabel({name: "engineering"}), "開発");
assert.equal(workspaceLabel({name: "research"}), "調査");
assert.equal(workspaceLabel({name: "focus"}), "集中");
assert.equal(workspaceLabel({name: "presentation"}), "発表");
assert.equal(workspaceLabel({name: "Custom name"}), "Custom name");
assert.equal(workspaceLabel({name: null, idx: 7}), "世界 7");
""", str(ROOT / "config/quickshell/shell.qml")], input=view, text=True, capture_output=True, timeout=15)
        self.assertEqual(result.returncode, 0, result.stderr)
