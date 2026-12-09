import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class HomeQuickshellTests(unittest.TestCase):
    def test_workspace_chrome_waits_for_the_palette(self) -> None:
        shell = (ROOT / "config/quickshell/shell.qml").read_text("utf-8")
        model = re.search(r"Variants \{\s+model: ([^\n]+)\s+Scope \{", shell)[1]
        code = r"""
const assert = require("node:assert/strict");
const vm = require("node:vm");
const root = {paletteReady: false};
const screens = [{name: "eDP-1"}, {name: "DP-1"}];
const evaluate = () => vm.runInNewContext(process.argv[1], {root, Quickshell: {screens}});
assert.equal(evaluate().length, 0, "chrome must not be instantiated with an empty palette");
root.paletteReady = true;
assert.equal(evaluate(), screens);
screens.shift();
assert.equal(evaluate()[0].name, "DP-1");
"""
        result = subprocess.run(["node", "-e", code, model], text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_every_change_handler_names_a_real_property(self) -> None:
        builtin = {"running", "visible", "width", "height", "opacity", "text", "x", "y", "enabled", "focus", "status"}
        for qml in sorted((ROOT / "config/quickshell").glob("*.qml")):
            src = qml.read_text("utf-8")
            declared = set(re.findall(r"\bproperty\s+[\w.<>]+\s+(\w+)", src)) | builtin
            for name in re.findall(r"\bon([A-Z]\w*)Changed\s*:", src):
                self.assertIn(name[0].lower() + name[1:], declared, f"{qml.name}: on{name}Changed has no property")

    def test_fresh_workspace_loads_the_wallpaper_from_the_approved_preview(self) -> None:
        from urllib.parse import unquote

        preview = (ROOT / "docs/mockups/system-b-desktop.html").read_text("utf-8")
        settings = (ROOT / "modules/home/quickshell/default.nix").read_text("utf-8")
        niri = (ROOT / "modules/home/compositor/niri/default.nix").read_text("utf-8")
        artwork = (ROOT / "theme/kingdom-hearts/workspace-wallpaper.nix").read_text("utf-8")
        self.assertIn("workspace-wallpaper.nix", settings)
        self.assertIn("workspace-wallpaper.nix", niri)
        self.assertIn("image = toString wallpaper", niri)
        preview_name = re.search(r'/Wallpapers/([^"]+\.jpg)"', preview)[1]
        stock_name = re.search(r'/Wallpapers/([^"]+\.jpg)"', artwork)[1]
        self.assertEqual(unquote(preview_name), unquote(stock_name))
        shell = (ROOT / "config/quickshell/shell.qml").read_text("utf-8")
        self.assertIn("onStatusChanged: if (status === Image.Error) useDefaultWallpaper = true", shell)
        self.assertIn("root.palette.defaultWallpaper", shell)

    def test_wallpaper_decodes_to_physical_output_coverage(self) -> None:
        code = r"""
const assert = require("node:assert/strict");
const vm = require("node:vm");
const text = require("node:fs").readFileSync(0, "utf8");
const expression = text.match(/sourceSize\.width:\s*([\s\S]*?)\n\s*asynchronous:/)[1];
const decode = (width, height, devicePixelRatio, useDefaultWallpaper = true) =>
    vm.runInNewContext(expression, {width, height, wallpaperWindow: {devicePixelRatio}, useDefaultWallpaper});
assert.equal(decode(960, 540, 2), 1920, "a 2x 1080p output must not load half-width wallpaper");
assert.equal(decode(1707, 960, 1.5), 2561);
assert.equal(decode(900, 1600, 1), 2667);
assert.equal(decode(960, 540, 2, false), 0);
"""
        result = subprocess.run(
            ["node", "-e", code], text=True, capture_output=True,
            input=(ROOT / "config/quickshell/shell.qml").read_text("utf-8"),
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_command_menu_categories_execute_and_release_focus(self) -> None:
        code = r"""
const assert = require("node:assert/strict");
const vm = require("node:vm");
const fs = require("node:fs");
const [menu, adapter, shell] = process.argv.slice(1).map(path => fs.readFileSync(path, "utf8"));
const calls = [];
const id = "18446744073709551615";
const state = {
    open: true, category: -1, selectedIndex: 0, errorText: "", soundCue: null,
    tap: {restart() {}},
    pauseRequested() { calls.push("pause"); state.adapter.toggleCommandMenu(); },
    driveFormRequested() { calls.push("drive"); },
    adapter: {
        windows: [{id}], lockOnTargetId: "", workspaceSnapshotReady: true,
        focusedOutput: "DP-1", activeWorkspace: 2,
        spawnCommand(command) { calls.push(Array.from(command)); return true; },
        cycleTarget() { return false; },
        focusTarget() {
            if (!this.lockOnTargetId) return false;
            calls.push(this.lockOnTargetId);
            return true;
        },
        focusWorkspaceOn(output, index) { calls.push([output, index]); return true; },
        toggleCommandMenu() { state.open = !state.open; },
    },
    _stream: {connected: true},
    _exec(action) { calls.push(JSON.parse(action)); return true; },
};
const context = vm.createContext(state);
const readFunction = (source, name) => {
    const start = source.indexOf("    function " + name + "(");
    assert.ok(start >= 0, name);
    return source.slice(start, source.indexOf("\n    }", start) + 6);
};
const categories = menu.match(/categories: (\[[\s\S]+?\n    \])/)[1];
state.categories = vm.runInContext(categories, context);
Object.defineProperty(state, "slots", {
    get() { return state.category < 0 ? state.categories : state.categories[state.category].entries; },
});
for (const name of ["select", "move", "back", "activateSlot"]) {
    vm.runInContext(readFunction(menu, name), context);
}
state.adapter.openOverview = vm.runInContext("(" + readFunction(adapter, "openOverview") + ")", context);

const reopen = () => {
    assert.equal(state.open, false);
    state.open = true;
    state.select(-1, 0);
};
assert.deepEqual(Array.from(state.categories, row => row.label), ["起動", "窓", "世界", "設定"]);
state.move(-1);
assert.equal(state.selectedIndex, 3);
state.activateSlot(1);
state.activateSlot(0);
assert.equal(state.errorText, "対象なし", "empty active workspace reports unavailable cycle");
assert.equal(state.open, true);
state.activateSlot(2);
assert.equal(state.selectedIndex, 2);
assert.equal(state.errorText, "対象なし");
assert.equal(state.open, true);
assert.deepEqual(calls, []);
state.back();
assert.equal(state.selectedIndex, 1);
state.activateSlot(1);
state.adapter.lockOnTargetId = id;
state.activateSlot(2);
assert.equal(calls.at(-1), id);

reopen();
state.activateSlot(0);
state.adapter.workspaceSnapshotReady = false;
state.activateSlot(1);
assert.equal(state.errorText, "接続なし");
assert.equal(state.open, true);
state.adapter.workspaceSnapshotReady = true;
state.activateSlot(1);
assert.deepEqual(calls.at(-1), ["foot", "-e", "yazi"]);

reopen();
state.activateSlot(2);
state.activateSlot(0);
assert.deepEqual(calls.at(-1), {OpenOverview: {}});
reopen();
state.activateSlot(2);
state.activateSlot(1);
assert.deepEqual(calls.at(-1), ["DP-1", 3]);
reopen();
state.activateSlot(3);
state.activateSlot(0);
assert.equal(calls.at(-1), "pause");
reopen();
state.activateSlot(3);
state.activateSlot(1);
assert.equal(calls.at(-1), "drive");

assert.match(menu, /focus: open/);
assert.match(shell, /keyboardFocus: compositorAdapter\.commandMenuOpen \? WlrKeyboardFocus\.Exclusive : WlrKeyboardFocus\.None/);
assert.match(shell, /onPauseRequested: root\.togglePauseMenu\(\)/);
assert.match(shell, /onDriveFormRequested: root\.applyDriveForm\(root\.driveFormIndex \+ 1\)/);
"""
        result = subprocess.run(["node", "-e", code,
            ROOT / "config/quickshell/CommandMenu.qml",
            ROOT / "modules/home/compositor/niri/Adapter.qml",
            ROOT / "config/quickshell/shell.qml",
        ], text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_shortcut_menu_labels_match_direct_niri_bindings(self) -> None:
        shell = (ROOT / "config/quickshell/shell.qml").read_text("utf-8")
        niri = (ROOT / "modules/home/compositor/niri/default.nix").read_text("utf-8")
        deck = shell.split("id: shortcutWindow", 1)[1].split("    PanelWindow {", 1)[0]
        labels = json.loads(re.search(r"model: (\[[^]]+\])", deck)[1])
        commands = re.findall(r'Mod\+Alt\+([1-4]) repeat=false \{ spawn (.*?); \}', niri)
        self.assertEqual(len(labels), len(commands))
        self.assertEqual(list(zip(labels, commands)), [
            ("foot", ("1", '"foot"')),
            ("Yazi", ("2", '"foot" "-e" "yazi"')),
            ("LibreWolf", ("3", '"librewolf"')),
            ("Audio mute", ("4", '"${wpctl}" "set-mute" "@DEFAULT_AUDIO_SINK@" "toggle"')),
        ])
        self.assertIn(
            'Mod+Alt+Space repeat=false { spawn "quickshell" "ipc" "call" "shortcutMenu" "toggle"; }',
            niri,
        )
        self.assertIn('target: "shortcutMenu"', shell)
        self.assertIn('WlrLayershell.keyboardFocus: WlrKeyboardFocus.None', deck)
        self.assertIn('mask: Region {}', deck)
        self.assertIn('active: shortcutWindow.visible', deck)

    def test_shortcut_menu_cannot_reappear_during_dock_or_inbox_changes(self) -> None:
        code = r"""
const assert = require("node:assert/strict");
const vm = require("node:vm");
const shell = require("node:fs").readFileSync(0, "utf8");
const panel = shell.split("id: shortcutWindow")[1].split("    PanelWindow {")[0];
const toggle = shell.match(/target: "shortcutMenu"\s*function toggle\(\): void \{([^}]+)\}/)[1];
const dismiss = shell.match(/onShortcutMenuBlockedChanged: ([^\n]+)/)[1];
const screens = [{name: "eDP-1"}, {name: "DP-1"}];
const compositorAdapter = {focusedOutput: "DP-1", workspaceSnapshotReady: true};
const state = {
    Quickshell: {screens}, compositorAdapter, paletteReady: true, shortcutMenuOpen: false,
    shortcutMenuShown: 0, pauseShowing: false, cmdShowing: false, notifications: {open: false},
};
state.root = state;
const context = vm.createContext(state);
const evaluate = expression => vm.runInContext(expression, context);
for (const name of ["focusedScreen", "interactionScreen", "shortcutMenuBlocked"]) {
    const match = shell.match(new RegExp("readonly property (?:ShellScreen|bool) " + name +
        ":([^]*?)\\n    (?:readonly )?property "));
    if (match) Object.defineProperty(state, name, {get: () => evaluate(match[1])});
}
const screen = panel.match(/\bscreen: ([^\n]+)/)[1];
const visible = panel.match(/\bvisible: ([^]*?)\n        implicitWidth:/)[1];
Object.defineProperty(state, "screen", {get: () => evaluate(screen)});

if (process.argv[1] === "dock") {
    evaluate(toggle);
    assert.equal(state.screen, screens[1]);
    compositorAdapter.workspaceSnapshotReady = false;
    evaluate(dismiss);
    assert.equal(evaluate(visible), false, "losing the snapshot must hide the deck");
    compositorAdapter.focusedOutput = "";
    evaluate(toggle);
    assert.equal(evaluate(visible), false, "the deck must wait for a workspace snapshot");
    compositorAdapter.workspaceSnapshotReady = true;
    evaluate(toggle);
    assert.equal(evaluate(visible), false, "an unmatched output must never show the deck");
    compositorAdapter.focusedOutput = "DP-1";
    assert.equal(evaluate(visible), false, "recovering focus must not reopen the deck");
} else {
    evaluate(toggle);
    assert.equal(evaluate(visible), true);
    state.shortcutMenuShown = 0.5;
    state.notifications.open = true;
    evaluate(dismiss);
    assert.equal(evaluate(visible), false);
    state.notifications.open = false;
    assert.equal(evaluate(visible), false, "closing the inbox must not resurrect the deck");
}
"""
        for event in ("dock", "inbox"):
            with self.subTest(event=event):
                result = subprocess.run(
                    ["node", "-e", code, event], text=True, capture_output=True,
                    input=(ROOT / "config/quickshell/shell.qml").read_text("utf-8"),
                )
                self.assertEqual(result.returncode, 0, result.stderr)

    def test_pause_menu_suspend_requires_successful_lock(self) -> None:
        pause = (ROOT / "config/quickshell/PauseMenu.qml").read_text("utf-8")
        command = json.loads(re.search(r'label: "Suspend".*?command: (\[[^]]+\])', pause, re.S)[1])
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            systemctl = root / "systemctl"
            systemctl.write_text(
                '#!/bin/sh\nprintf "%s\\n" "$*" >> trace\n'
                'if [ "$1" = --user ]; then exit "$LOCK_STATUS"; fi\n'
            )
            systemctl.chmod(0o700)
            trace = root / "trace"
            for status in (1, 0):
                with self.subTest(lock_status=status):
                    trace.write_text("")
                    result = subprocess.run(command, cwd=root, env={
                        **os.environ, "PATH": f"{root}:{os.environ['PATH']}", "LOCK_STATUS": str(status),
                    })
                    expected = ["--user start swaylock.service"]
                    if status == 0:
                        expected.append("suspend")
                    self.assertEqual(trace.read_text().splitlines(), expected)
                    self.assertEqual(result.returncode, status)

    def test_quickshell_loader_components_focus_and_no_hex(self) -> None:
        shell_src = (ROOT / "config/quickshell/shell.qml").read_text("utf-8")
        for token in (
            "IpcHandler",
            'target: "commandMenu"',
            'target: "pauseMenu"',
            'target: "notifications"',
            'target: "lockOn"',
            'target: "situation"',
            'target: "dnd"',
            'target: "driveForm"',
            "driveFormProfiles",
            "applyDriveForm",
            "focusWorkspace",
            "setForm",
            "paletteReady",
            "pauseMenuOpen",
            "Component {",
            "WlrLayershell.keyboardFocus",
            "active: root.paletteReady && root.cmdShowing",
            "active: root.paletteReady && root.pauseShowing",
            "backgrounds/kingdom-hearts/active.jpg",
        ):
            self.assertIn(token, shell_src)

        notif_src = (ROOT / "config/quickshell/Notifications.qml").read_text("utf-8")
        for token in ("NotificationServer", "workstation-notifications", "trackedNotifications", "dnd", "soundCue"):
            self.assertIn(token, notif_src)

        sound_src = (ROOT / "config/quickshell/SoundCue.qml").read_text("utf-8")
        for token in ("canberra-gtk-play", "muted", "function play"):
            self.assertIn(token, sound_src)

        sit_src = (ROOT / "config/quickshell/SituationCommand.qml").read_text("utf-8")
        for token in ("workstation-situation", "Loader {", "function trigger()", "function dismiss()", "function push("):
            self.assertIn(token, sit_src)

        menu_src = (ROOT / "config/quickshell/CommandMenu.qml").read_text("utf-8")
        for token in (
            '["foot", "-e", "yazi"]',
            '["foot", "-e", "tmux", "new-session", "-A", "-s", "workstation"]',
            "forceActiveFocus()",
            "gloveCursor",
            "lightCanvas",
            "lightTextActive",
            "lightSelectBarStart",
            "指令",
            "root.palette.menuGlove",
        ):
            self.assertIn(token, menu_src)

        hud_src = (ROOT / "config/quickshell/HudGauges.qml").read_text("utf-8")
        for token in (
            "Quickshell.Services.UPower",
            "Quickshell.Services.Pipewire",
            "PwObjectTracker",
            "adapter.driveGauge",
            "driveForm",
            "dnd",
            "gaugeHpEmerald",
            "gaugeMpCobalt",
            "gaugeDriveCyan",
            "Canvas {",
            "requestPaint()",
            "形態",
            "bevelGrad",
            "designScale: width / 360",
            "ctx.scale(root.designScale, root.designScale)",
        ):
            self.assertIn(token, hud_src)
        self.assertIn('WlrLayershell.namespace: "workstation-status-rail"', shell_src)
        self.assertIn("gauges: hudComp", shell_src)
        self.assertNotIn("compositorName", hud_src)
        self.assertNotRegex(hud_src, r"font\.pixelSize:\s*\d+")
        self.assertNotIn("Timer {", hud_src)
        self.assertNotIn("Timer {", shell_src)

        pause_src = (ROOT / "config/quickshell/PauseMenu.qml").read_text("utf-8")
        for token in ("pendingConfirmIndex", "swaylock", "systemctl", "forceActiveFocus()", "Key Map", "keyMapOpen", "pauseGloveCursor"):
            self.assertIn(token, pause_src)

        hex_re = re.compile(r"#[0-9a-fA-F]{6}\b")
        for qml in (ROOT / "config/quickshell").glob("*.qml"):
            self.assertIsNone(hex_re.search(qml.read_text("utf-8")), f"hardcoded hex in {qml}")


    def test_every_surface_moves_and_honours_reduced_motion(self) -> None:
        sys.path.insert(0, str(ROOT / "tools"))
        import check_design
        for name in ("shell", "CommandMenu", "HudGauges", "Notifications", "PauseMenu", "SituationCommand"):
            qml = (ROOT / f"config/quickshell/{name}.qml").read_text("utf-8")
            self.assertEqual(check_design.qml_violations(name, qml), [], name)
        shell = (ROOT / "config/quickshell/shell.qml").read_text("utf-8")
        self.assertEqual(shell.count("reducedMotion: root.reducedMotion"), 7)
        self.assertIn("root.reducedMotion = root.palette.reducedMotion === true", shell)
        self.assertIn('target: "motion"', shell)
        nix = (ROOT / "modules/home/quickshell/default.nix").read_text("utf-8")
        self.assertIn("options.workstation.quickshell.reducedMotion", nix)
        self.assertIn("inherit (cfg) reducedMotion", nix)

    def test_panels_outlive_their_exit_and_exit_faster(self) -> None:
        shell = (ROOT / "config/quickshell/shell.qml").read_text("utf-8")
        self.assertIn("onHidden: root.cmdShowing = false", shell)
        self.assertRegex(shell, r"onHidden: \{\s*root\.pauseShowing = false")
        for name in ("CommandMenu", "PauseMenu", "Notifications", "SituationCommand"):
            qml = (ROOT / f"config/quickshell/{name}.qml").read_text("utf-8")
            entry, exit_ = re.search(r"\? \(root\.reducedMotion \? 120 : (\d+)\) : \(root\.reducedMotion \? 90 : (\d+)\)", qml).groups()
            self.assertLess(int(exit_), int(entry), name)
        for name in ("CommandMenu", "PauseMenu"):
            qml = (ROOT / f"config/quickshell/{name}.qml").read_text("utf-8")
            self.assertIn("onShownChanged: if (shown === 0 && !open) hidden()", qml)
            self.assertIn("Behavior on y", qml)

    def test_hp_drains_with_a_trailing_damage_segment(self) -> None:
        hud = (ROOT / "config/quickshell/HudGauges.qml").read_text("utf-8")
        self.assertRegex(hud, r"Behavior on hpTrail \{\s*SequentialAnimation \{\s*PauseAnimation \{ duration: root\.reducedMotion \? 0 : 450 \}")
        self.assertIn("if (trailClamp > hpClamp)", hud)
        self.assertIn("running: root.visible && root.lowHp && !root.reducedMotion", hud)

    def test_power_confirmation_expires(self) -> None:
        pause = (ROOT / "config/quickshell/PauseMenu.qml").read_text("utf-8")
        self.assertRegex(pause, r"id: confirmCountdown[^}]*duration: 3000\s*onFinished: root\.pendingConfirmIndex = -1")
        self.assertIn('action: "motion"', pause)


if __name__ == "__main__":
    unittest.main()
