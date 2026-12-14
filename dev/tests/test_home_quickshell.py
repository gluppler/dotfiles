import json
import os
import re
import shlex
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class HomeQuickshellTests(unittest.TestCase):
    def test_items_do_not_override_the_qt_palette(self) -> None:
        directory = ROOT / "config/quickshell"
        for name in ("CommandMenu", "WorkspaceBar", "WorkspaceStatus", "HudGauges"):
            with self.subTest(name=name):
                item = (directory / f"{name}.qml").read_text()
                self.assertNotIn("property var palette", item)
                self.assertIn("required property var theme", item)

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

    def test_change_handlers_name_properties_or_framework_signals(self) -> None:
        builtin = {"running", "visible", "width", "height", "opacity", "text", "x", "y", "enabled", "focus", "status"}
        for qml in sorted((ROOT / "config/quickshell").glob("*.qml")):
            src = qml.read_text("utf-8")
            declared = set(re.findall(r"\bproperty\s+[\w.<>]+\s+(\w+)", src)) | builtin
            if "import Quickshell.Io" in src and "FileView {" in src:
                declared.add("file")
            for name in re.findall(r"\bon([A-Z]\w*)Changed\s*:", src):
                self.assertIn(name[0].lower() + name[1:], declared, f"{qml.name}: unknown on{name}Changed handler")

    def test_fresh_workspace_loads_the_wallpaper_from_the_approved_preview(self) -> None:
        from urllib.parse import unquote

        preview = (ROOT / "docs/mockups/system-b-desktop.html").read_text("utf-8")
        settings = (ROOT / "config/quickshell/default.nix").read_text("utf-8")
        niri = (ROOT / "config/niri/default.nix").read_text("utf-8")
        artwork = (ROOT / "theme/kingdom-hearts/workspace-wallpaper.nix").read_text("utf-8")
        self.assertIn("workspace-wallpaper.nix", settings)
        self.assertIn("workspace-wallpaper.nix", niri)
        self.assertIn("image = toString lockBackdrop", niri)
        preview_name = re.search(r'/Wallpapers/([^"]+\.jpg)"', preview)[1]
        stock_name = re.search(r'/Wallpapers/([^"]+\.jpg)"', artwork)[1]
        self.assertEqual(unquote(preview_name), unquote(stock_name))
        shell = (ROOT / "config/quickshell/shell.qml").read_text("utf-8")
        self.assertIn("onStatusChanged: if (status === Image.Error) useDefaultWallpaper = true", shell)
        self.assertIn("root.palette.defaultWallpaper", shell)

    def test_missing_personal_wallpaper_uses_packaged_image_on_first_load(self) -> None:
        shell = (ROOT / "config/quickshell/shell.qml").read_text("utf-8")
        wallpaper = shell.split("id: wallpaper\n", 1)[1].split("fillMode:", 1)[0]
        self.assertIn('StandardPaths.locate(StandardPaths.GenericDataLocation, "backgrounds/kingdom-hearts/active.jpg")', shell)
        self.assertIn('property bool useDefaultWallpaper: root.customWallpaper.toString() === ""', wallpaper)
        self.assertIn(": root.customWallpaper", wallpaper)

    def test_wallpaper_decodes_to_physical_output_coverage(self) -> None:
        code = r"""
const assert = require("node:assert/strict");
const vm = require("node:vm");
const text = require("node:fs").readFileSync(0, "utf8");
const expression = text.match(/sourceSize\.width:\s*([\s\S]*?)\n\s*asynchronous:/)[1];
const cache = text.match(/id: wallpaper\n[\s\S]*?\bcache:\s*([^\n]+)/)[1];
for (const useDefaultWallpaper of [false, true])
    assert.equal(vm.runInNewContext(cache, {useDefaultWallpaper}), useDefaultWallpaper);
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
    outputName: "DP-1",
    tap: {restart() {}},
    pauseRequested() { calls.push("pause"); state.adapter.toggleCommandMenu(); },
    driveFormRequested() { calls.push("drive"); },
    adapter: {
        windows: [{id}], lockOnTargetId: "", workspaceSnapshotReady: true,
        focusedOutput: "eDP-1", activeWorkspace: 6,
        activeWorkspaceOn(output) { return output === "DP-1" ? 2 : 0; },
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
state.root = state;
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
for (const name of ["select", "move", "nextWorld", "back", "activateSlot"]) {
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
assert.match(shell, /outputName: root\.commandScreen\?\.name \?\? ""/);
reopen();
state.outputName = "";
state.activateSlot(2);
const beforeDisconnect = calls.length;
state.activateSlot(1);
assert.equal(calls.length, beforeDisconnect);
assert.equal(state.errorText, "移動先なし");
assert.equal(state.open, true);
state.adapter.toggleCommandMenu();
reopen();
state.activateSlot(3);
state.activateSlot(0);
assert.equal(calls.at(-1), "pause");
reopen();
state.activateSlot(3);
state.activateSlot(1);
assert.equal(calls.at(-1), "drive");

const focus = menu.match(/focus: ([^\n]+)/)[1];
for (const open of [true, false]) {
    for (const isSelected of [true, false]) {
        assert.equal(vm.runInNewContext(focus, {root:{open}, isSelected}), open && isSelected);
    }
}
assert.match(shell, /keyboardFocus: compositorAdapter\.commandMenuOpen \? WlrKeyboardFocus\.Exclusive : WlrKeyboardFocus\.None/);
assert.match(shell, /onPauseRequested: root\.togglePauseMenu\(root\.commandScreen\)/);
assert.match(shell, /onDriveFormRequested: root\.togglePauseMenu\(root\.commandScreen, "Drive Forms"\)/);
"""
        result = subprocess.run(["node", "-e", code,
            ROOT / "config/quickshell/CommandMenu.qml",
            ROOT / "config/niri/Adapter.qml",
            ROOT / "config/quickshell/shell.qml",
        ], text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_drive_forms_select_cancel_and_restore_preferences_in_place(self) -> None:
        code = r"""
const assert = require("node:assert/strict");
const vm = require("node:vm");
const fs = require("node:fs");
const [shell, pause, niri] = process.argv.slice(1).map(path => fs.readFileSync(path, "utf8"));
const actions = [];
let dismissedTargets = 0;
const adapter = {
    focusedOutput: "DP-1", commandMenuOpen: true,
    workspaces: [
        {name: "engineering", output: "DP-1", idx: 1},
        {name: "research", output: "DP-1", idx: 2},
        {name: "focus", output: "HDMI-A-1", idx: 1},
        {name: "unrelated", output: "DP-1", idx: 3},
    ],
    targetModel: {dismiss() { dismissedTargets++; }},
    toggleCommandMenu() { this.commandMenuOpen = !this.commandMenuOpen; },
    focusWorkspaceNamed(name) {
        const workspace = this.workspaces.find(candidate => candidate.name === name);
        if (!workspace) return false;
        actions.push([workspace.output, workspace.idx]);
        return true;
    },
};
const root = {
    driveFormIndex: -1, pauseMenuOpen: false, requestedPauseSection: "",
    preferredReducedMotion: true, preferredDnd: true,
};
const state = vm.createContext({
    root, compositorAdapter: adapter, notifications: {open: true}, soundCue: {play() {}},
});
root.driveFormProfiles = vm.runInContext(shell.match(/driveFormProfiles: (\[[\s\S]+?\n    \])/)[1], state);
for (const property of ["driveForm", "reducedMotion", "dnd"]) {
    const expression = shell.match(new RegExp("readonly property \\w+ " + property + ": ([^\\n]*)"))[1];
    Object.defineProperty(root, property, {get: () => vm.runInContext(expression, state)});
}
for (const name of Object.getOwnPropertyNames(root))
    Object.defineProperty(state, name, {get: () => root[name]});
function load(source, name, context) {
    const start = source.indexOf("    function " + name + "(");
    assert.ok(start >= 0, name);
    const body = source.slice(start, source.indexOf("\n    }", start) + 6);
    return vm.runInContext("(" + body + ")", context);
}
root.applyDriveForm = load(shell, "applyDriveForm", state);
root.togglePauseMenu = load(shell, "togglePauseMenu", state);
const hud = shell.match(/\bHudGauges \{([\s\S]+?)\n\s+\}/)[1];
const hudForm = () => vm.runInContext(hud.match(/driveForm: ([^\n]+)/)[1], state);
const keys = {NoModifier: 0, KeypadModifier: 1, ShiftModifier: 2, Key_1: 49, Key_4: 52, Key_Return: 13, Key_Escape: 27};
const menu = vm.createContext({
    Qt: keys, driveSelecting: true, selectedIndex: 0, currentDriveForm: -1,
    keyMapOpen: false, pendingConfirmIndex: -1, sectionIndex: 0,
    sections: vm.runInNewContext(pause.match(/property var sections: (\[[\s\S]+?\n    \])/)[1]),
    selectSection(index) { menu.sectionIndex = index; menu.selectedIndex = 0; },
    closeRequested() { root.pauseMenuOpen = false; },
    driveFormSelected(index) { root.applyDriveForm(index); },
});
for (const name of ["dismiss", "triggerSlot", "openRequestedSection"])
    menu[name] = load(pause, name, menu);
const keyPressed = vm.runInContext("(" + pause.match(/Keys\.onPressed: ([\s\S]+?\n    })/)[1] + ")", menu);
const press = (key, modifiers = 0, isAutoRepeat = false) => {
    const event = {key, modifiers, isAutoRepeat, accepted: false};
    keyPressed(event);
    return event.accepted;
};
const ipc = shell.split('target: "driveForm"')[1].split("\n    }")[0];
const calls = Object.fromEntries(Array.from(ipc.matchAll(/function (open|cycle|reset)\(\): void \{([^}]+)\}/g),
    ([, name, body]) => [name, () => vm.runInContext(body, state)]));
for (const [key, verb] of [["D", "open"], ["Shift+D", "reset"], ["Shift+F", "cycle"]]) {
    assert.ok(niri.includes('Mod+' + key + ' repeat=false { spawn "quickshell" "ipc" "call" "driveForm" "' + verb + '"; }'));
}
assert.equal(root.driveFormIndex, -1);
assert.equal(hudForm(), "基本");
calls.open();
assert.equal(root.requestedPauseSection, "Drive Forms");
assert.equal(root.pauseMenuOpen, true);
assert.equal(adapter.commandMenuOpen, false);
assert.equal(state.notifications.open, false);
assert.equal(dismissedTargets, 1, "opening Drive dismisses the Shotlock picker");
assert.equal(press(49, 2), false, "modified number dispatches no selection");
assert.equal(press(49, 0, true), true, "repeat is consumed without applying a form");
assert.equal(root.driveFormIndex, -1);
assert.equal(press(51), true);
assert.equal(root.driveForm.name, "FOCUS");
assert.equal(root.pauseMenuOpen, false);
assert.deepEqual(actions, [["HDMI-A-1", 1]]);

calls.open();
menu.currentDriveForm = root.driveFormIndex;
menu.openRequestedSection();
assert.equal(menu.selectedIndex, 2);
menu.selectedIndex = 1;
assert.equal(press(keys.Key_Escape, 4), false);
assert.equal(press(keys.Key_Escape, 0, true), true);
assert.equal(root.pauseMenuOpen, true);
assert.equal(press(keys.Key_Escape), true);
assert.equal(root.pauseMenuOpen, false);
assert.equal(root.driveForm.name, "FOCUS");
assert.equal(actions.length, 1);
for (const name of ["engineering", "research", "focus", "presentation"])
    assert.ok(niri.includes('workspace "' + name + '"'));
assert.doesNotMatch(pause, /Keys\.on(?:Escape|Up|Down|Left|Right)Pressed:/);

calls.open();
menu.selectedIndex = 3;
press(keys.Key_Return);
assert.equal(root.driveForm.name, "PRESENTATION", "mode applies even without its workspace");
assert.deepEqual(actions.at(-1), ["HDMI-A-1", 1], "a missing named workspace must not focus an unrelated index");
assert.equal(root.reducedMotion, true);
assert.equal(root.dnd, true);
calls.open();
calls.reset();
assert.equal(root.pauseMenuOpen, false);
assert.equal(root.driveFormIndex, -1);
assert.equal(root.reducedMotion, true);
assert.equal(root.dnd, true);
assert.equal(actions.length, 1, "reset does not move the workspace");
root.preferredReducedMotion = false;
root.preferredDnd = false;
calls.cycle();
assert.equal(root.driveForm.name, "ENGINEERING");
assert.equal(hudForm(), "開発");
const setForm = ipc.match(/function setForm\(name: string\): void \{([\s\S]*?)\n        \}/)[1];
state.name = "invalid";
vm.runInContext("(() => {" + setForm + "})()", state);
assert.equal(root.driveForm.name, "ENGINEERING", "unknown public IPC names keep the selected form");
assert.equal(root.reducedMotion, false);
assert.equal(root.dnd, false);
root.applyDriveForm(2);
assert.equal(root.reducedMotion, true);
assert.equal(root.dnd, true);
root.applyDriveForm(99);
assert.equal(root.driveFormIndex, -1);
assert.equal(root.reducedMotion, false);
assert.equal(root.dnd, false);
assert.match(shell, /onDriveFormSelected: index => root\.applyDriveForm\(index\)/);

menu.driveSelecting = false;
for (const [key, label] of [[50, "Audio"], [51, "Network"], [52, "Bluetooth"], [55, "Power"]]) {
    assert.equal(press(key), true);
    assert.equal(menu.sections[menu.sectionIndex].label, label);
    assert.equal(menu.selectedIndex, 0);
}
assert.equal(press(50, 0, true), true);
assert.equal(menu.sections[menu.sectionIndex].label, "Power");
menu.keyMapOpen = true;
assert.equal(press(50), false);
assert.equal(menu.sections[menu.sectionIndex].label, "Power");
"""
        result = subprocess.run(["node", "-e", code,
            ROOT / "config/quickshell/shell.qml",
            ROOT / "config/quickshell/PauseMenu.qml",
            ROOT / "config/niri/default.nix",
        ], text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_shortcut_menu_labels_match_direct_niri_bindings(self) -> None:
        shell = (ROOT / "config/quickshell/shell.qml").read_text("utf-8")
        niri = (ROOT / "config/niri/default.nix").read_text("utf-8")
        deck = shell.split("id: shortcutWindow", 1)[1].split("    PanelWindow {", 1)[0]
        labels = json.loads(re.search(r"model: (\[[^]]+\])", deck)[1])
        commands = re.findall(r'Mod\+Alt\+([1-4]) repeat=false \{ spawn (.*?); \}', niri)
        self.assertEqual(len(labels), len(commands))
        self.assertEqual(list(zip(labels, commands)), [
            ("端末", ("1", '"foot"')),
            ("書類", ("2", '"foot" "-e" "yazi"')),
            ("閲覧", ("3", '"librewolf"')),
            ("消音切替", ("4", '"${wpctl}" "set-mute" "@DEFAULT_AUDIO_SINK@" "toggle"')),
        ])
        self.assertIn(
            'Mod+Alt+Space repeat=false { spawn "quickshell" "ipc" "call" "shortcutMenu" "toggle"; }',
            niri,
        )
        self.assertIn('target: "shortcutMenu"', shell)
        self.assertNotIn('fontMono', deck)
        self.assertEqual(deck.count('font.family: root.palette.fontUi'), 2)
        self.assertIn('WlrLayershell.keyboardFocus: WlrKeyboardFocus.None', deck)
        self.assertIn('mask: Region {}', deck)
        self.assertIn('active: shortcutWindow.visible', deck)

    def test_command_menu_tab_reveals_strip_without_changing_selection(self) -> None:
        code = r"""
const assert = require("node:assert/strict");
const vm = require("node:vm");
const fs = require("node:fs");
const [menu, shell] = process.argv.slice(1).map(path => fs.readFileSync(path, "utf8"));
const panel = shell.split("id: shortcutWindow")[1].split("    PanelWindow {")[0];
const Qt = {KeypadModifier: 1, Key_Tab: 9, Key_Backtab: 16777218, Key_Escape: 27};
const state = {
    Qt, open: true, category: 1, selectedIndex: 2, shortcutReady: true, shortcutHeld: false,
    commandScreen: {name: "DP-1"}, focusedScreen: {name: "eDP-1"},
    shortcutMenuOpen: false, shortcutMenuBlocked: true,
};
state.root = state;
state.commandMenuLoader = {item: state};
const context = vm.createContext(state);
const evaluate = expression => vm.runInContext(expression, context);
for (const name of ["held", "screen"]) {
    const binding = panel.match(new RegExp("\\b" + name + ": ([^\\n]+)"))?.[1];
    Object.defineProperty(state, name, {get: () => binding ? evaluate(binding) : false});
}
const visible = () => evaluate(panel.match(/\bvisible: ([^\n]+)/)[1]);
const press = evaluate("(" + menu.match(/Keys\.onPressed: ([\s\S]+?\n    })/)[1] + ")");
const event = (key, modifiers = 0, isAutoRepeat = false) => ({key, modifiers, isAutoRepeat, accepted: false});
press(event(Qt.Key_Tab, 2));
press(event(Qt.Key_Tab, 0, true));
assert.equal(visible(), false, "modified and repeated Tab cannot reveal the strip");
press(event(Qt.Key_Tab));
assert.equal(visible(), true, "plain Tab reveals the existing shortcut strip");
assert.equal(state.screen, state.commandScreen);
assert.equal(state.shortcutMenuOpen, false);
const release = evaluate("(" + menu.match(/Keys\.onReleased: ([\s\S]+?\n    })/)[1] + ")");
release(event(Qt.Key_Tab, 0, true));
assert.equal(visible(), true, "a synthetic repeat release keeps the strip visible");
release(event(Qt.Key_Backtab, 2));
assert.equal(visible(), false, "release hides the strip even after adding Shift");
evaluate(menu.match(/    function back\(\) \{[\s\S]+?\n    }/)[0]);
press(event(Qt.Key_Tab));
press(event(Qt.Key_Escape));
assert.equal(visible(), false);
assert.deepEqual([state.open, state.category, state.selectedIndex], [true, 1, 2]);
press(event(Qt.Key_Tab));
state.shortcutReady = false;
evaluate(menu.match(/onShortcutReadyChanged: ([^\n]+)/)[1]);
assert.equal(visible(), false, "input loss clears the hold");
state.shortcutReady = true;
assert.equal(visible(), false, "recovering input does not restore the strip");
press(event(Qt.Key_Tab));
evaluate(shell.match(/onCommandScreenChanged: ([^\n]+)/)[1]);
assert.equal(visible(), false, "the held strip cannot migrate during output loss");
"""
        result = subprocess.run(
            ["node", "-e", code, ROOT / "config/quickshell/CommandMenu.qml",
             ROOT / "config/quickshell/shell.qml"], text=True, capture_output=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_shortcut_menu_cannot_reappear_during_dock_or_inbox_changes(self) -> None:
        code = r"""
const assert = require("node:assert/strict");
const vm = require("node:vm");
const shell = require("node:fs").readFileSync(0, "utf8");
const panel = shell.split("id: shortcutWindow")[1].split("    PanelWindow {")[0];
const toggle = shell.match(/target: "shortcutMenu"\s*function toggle\(\): void \{([^}]+)\}/)[1];
const dismiss = shell.match(/onShortcutMenuBlockedChanged: ([^\n]+)/)[1];
const screens = [{name: "eDP-1"}, {name: "DP-1"}];
const compositorAdapter = {focusedOutput: "DP-1", workspaceSnapshotReady: true, targetModel: {open: false}};
const state = {
    Quickshell: {screens}, compositorAdapter, paletteReady: true, shortcutMenuOpen: false,
    held: false, shortcutMenuShown: 0, pauseShowing: false, cmdShowing: false, notifications: {open: false},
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
    if (process.argv[1] === "shotlock") compositorAdapter.targetModel.open = true;
    else state.notifications.open = true;
    assert.equal(state.shortcutMenuBlocked, true);
    evaluate(dismiss);
    assert.equal(evaluate(visible), false);
    state.notifications.open = false;
    compositorAdapter.targetModel.open = false;
    assert.equal(state.shortcutMenuBlocked, false);
    assert.equal(evaluate(visible), false, "closing the opened view must not resurrect the deck");
}
"""
        for event in ("dock", "inbox", "shotlock"):
            with self.subTest(event=event):
                result = subprocess.run(
                    ["node", "-e", code, event], text=True, capture_output=True,
                    input=(ROOT / "config/quickshell/shell.qml").read_text("utf-8"),
                )
                self.assertEqual(result.returncode, 0, result.stderr)

    def test_situation_offers_only_the_visible_default_notification_action(self) -> None:
        directory = ROOT / "config/quickshell"
        notifications = (directory / "Notifications.qml").read_text()
        self.assertRegex(notifications, r"actionsSupported:\s*true")
        code = r"""
const assert = require("node:assert/strict");
const vm = require("node:vm");
const source = require("node:fs").readFileSync(0, "utf8");
const events = [];
const banner = {
    wanted: true, open: false, latest: null,
    clearBanner() { this.latest = null; this.wanted = false; }
};
const context = vm.createContext({
    banners: banner, ready: true, screen: {}, soundCue: null, actionCommand: [],
    adapter: {spawnCommand(args) { events.push(args); }},
    ttlCountdown: {running: false, stop() { this.running = false; }, restart() { this.running = true; }}
});
context.root = context;
for (const name of ["bannerAction", "active"]) {
    const expression = source.match(new RegExp("property (?:var|bool) " + name + ": ([\\s\\S]*?)(?=\\n    \\S|\\n\\n)"))[1];
    Object.defineProperty(context, name, {get: () => vm.runInContext(expression, context)});
}
for (const name of ["push", "dismiss", "trigger"]) {
    const start = source.indexOf("    function " + name + "(");
    vm.runInContext(source.slice(start, source.indexOf("\n    }", start) + 6), context);
}
const notify = id => {
    banner.latest = {tracked: true, summary: "<b>untrusted</b>", actions: [
        {identifier: "delete", invoke() { assert.fail("secondary action"); }},
        {identifier: "default", invoke() {
            assert.equal(banner.latest, null);
            events.push(id);
            context.trigger();
        }}
    ]};
    banner.wanted = true;
};
notify(1);
assert.equal(context.active, true);
for (const [object, field, value] of [[context, "screen", null], [context, "ready", false],
    [banner, "open", true], [banner, "wanted", false], [banner.latest, "tracked", false]]) {
    const before = object[field];
    object[field] = value;
    assert.equal(context.active, false);
    context.trigger();
    object[field] = before;
}
banner.latest.actions.pop();
context.trigger();
assert.equal(context.active, false);
notify(2);
notify(3);
context.trigger();
context.trigger();
assert.deepEqual(events, [3]);
notify(4);
context.dismiss();
context.trigger();
assert.deepEqual(events, [3]);
notify(5);
context.push("Title", "Detail", ["explicit"]);
context.trigger();
context.trigger();
assert.deepEqual(events, [3, ["explicit"]]);
context.push("Deadline", "", ["expired"]);
context.ttlCountdown.stop();
context.trigger();
assert.deepEqual(events, [3, ["explicit"]]);
"""
        result = subprocess.run(["node", "-e", code], text=True, capture_output=True,
            input=(directory / "SituationCommand.qml").read_text())
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_dnd_clears_a_live_banner_and_keeps_the_explicit_inbox(self) -> None:
        code = r"""
const assert = require("node:assert/strict");
const vm = require("node:vm");
const source = require("node:fs").readFileSync(0, "utf8");
const stubTimer = () => ({running: false, restart() { this.running = true; }, stop() { this.running = false; }});
const previous = { summary: "previous" };
const privateMessage = { summary: "private" };
const context = vm.createContext({
    dnd: false, menuOpen: false, open: false, ready: true, latest: null, ttlLeft: 0,
    pending: [], limit: 12, soundCue: null, ttlCountdown: stubTimer(),
});
context.root = context;
const wanted = source.match(/property bool wanted: ([^\n]+)/)[1];
const notification = source.match(/onNotification: (message => \{[\s\S]+?\n        \})/)[1];
const notify = vm.runInContext("(" + notification + ")", context);
const shown = () => vm.runInContext(wanted, context);
notify(previous);
assert.equal(context.latest, previous);
assert.equal(shown(), true);
context.ttlLeft = 0.45;
context.dnd = true;
assert.equal(shown(), false, "presentation must immediately withhold a running banner");
const cleared = source.match(/    function clearBanner\(\) \{[\s\S]+?\n    \}/)[0];
vm.runInContext(cleared, context);
const preferenceChange = source.match(/onDndChanged: ([^\n]+)/)[1];
vm.runInContext(preferenceChange, context);
assert.equal(context.ttlLeft, 0);
assert.equal(context.ttlCountdown.running, false);
assert.equal(context.latest, null);
notify(privateMessage);
assert.equal(privateMessage.tracked, true, "the explicit inbox can still show this notification");
assert.equal(context.latest, null);
context.open = true;
assert.equal(shown(), true, "DND does not block an explicit inbox request");
context.open = false;
context.dnd = false;
assert.equal(shown(), false, "leaving DND must not replay a suppressed banner");
notify({summary: "new"});
assert.equal(shown(), true);
context.ttlCountdown.stop();
assert.equal(shown(), false, "expired banner should leave the display");
"""
        result = subprocess.run(["node", "-e", code],
            input=(ROOT / "config/quickshell/Notifications.qml").read_text("utf-8"),
            text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_inbox_ignores_modified_keys_and_repeated_delete(self) -> None:
        code = r"""
const assert = require("node:assert/strict");
const vm = require("node:vm");
const source = require("node:fs").readFileSync(0, "utf8");
const handler = source.match(/Keys\.onPressed: (event => \{[\s\S]*?\n                \})/)[1];
const Qt = { KeypadModifier: 1, Key_Delete: 2, Key_Escape: 3, Key_Up: 4, Key_Down: 5 };
const inbox = ["first", "second"];
const moves = [];
const root = {
    open: true,
    get current() { return { dismiss() { inbox.shift(); } }; },
    move(delta) { moves.push(delta); }
};
const handle = vm.runInNewContext(handler, { root, Qt });
function press(key, modifiers = 0, isAutoRepeat = false) {
    const event = { key, modifiers, isAutoRepeat, accepted: false };
    handle(event);
    return event.accepted;
}
for (const key of [Qt.Key_Up, Qt.Key_Down, Qt.Key_Escape, Qt.Key_Delete]) {
    assert.equal(press(key, 8), false);
}
assert.equal(root.open, true);
assert.deepEqual(inbox, ["first", "second"]);
assert.equal(press(Qt.Key_Down, Qt.KeypadModifier), true);
assert.equal(press(Qt.Key_Up), true);
assert.deepEqual(moves, [1, -1]);
assert.equal(press(Qt.Key_Delete), true);
assert.equal(press(Qt.Key_Delete, 0, true), true);
assert.deepEqual(inbox, ["second"], "holding Delete must leave the next notification in the inbox");
assert.equal(press(Qt.Key_Escape), true);
assert.equal(root.open, false);
assert.equal(press(Qt.Key_Delete), false);
assert.deepEqual(inbox, ["second"], "Delete must leave a passive banner alone");
"""
        result = subprocess.run(["node", "-e", code],
            input=(ROOT / "config/quickshell/Notifications.qml").read_text("utf-8"),
            text=True, capture_output=True)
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
        for component in ("pauseMenuComp", "cmdMenuComp"):
            loader = shell_src.split(f"sourceComponent: {component}", 1)[0].rsplit("Loader {", 1)[1]
            self.assertIn("focus: true", loader, component)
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
            "Accessible.role: Accessible.MenuItem",
            "Accessible.selected: isSelected",
            "Accessible.onPressAction: root.activateSlot(index)",
            "gloveCursor",
            "lightCanvas",
            "lightTextActive",
            "lightSelectBarStart",
            "指令",
            "root.theme.menuGlove",
        ):
            self.assertIn(token, menu_src)

        hud_src = (ROOT / "config/quickshell/HudGauges.qml").read_text("utf-8")
        for token in (
            "readonly property real hpRatio: metrics.battery",
            "readonly property real mpRatio: metrics.memoryRatio",
            "readonly property real focusRatio: metrics.cpu",
            "driveForm",
            "dnd",
            "gaugeHpEmerald",
            "gaugeMpCobalt",
            "gaugeDriveCyan",
            "Canvas {",
            "requestPaint()",
            "形態",
            "bevelGrad",
            "designScale: Math.min(width / 360, height / 320)",
            "ctx.scale(root.designScale, root.designScale)",
        ):
            self.assertIn(token, hud_src)
        self.assertIn('WlrLayershell.namespace: "workstation-status-rail"', shell_src)
        self.assertIn("gauges: hudComp", shell_src)
        self.assertIn("metrics: workspaceMetrics", shell_src.split("HudGauges {", 1)[1].split("}", 1)[0])
        self.assertNotIn("compositorName", hud_src)
        self.assertNotRegex(hud_src, r"font\.pixelSize:\s*\d+")
        self.assertNotIn("Timer {", hud_src)
        self.assertNotIn("Timer {", shell_src)

        pause_src = (ROOT / "config/quickshell/PauseMenu.qml").read_text("utf-8")
        for token in ("pendingConfirmIndex", "swaylock", "systemctl", "forceActiveFocus()", "Key Map", "keyMapOpen", "pauseGloveCursor"):
            self.assertIn(token, pause_src)

        for token in ("Accessible.role: Accessible.PageTab", "Accessible.role: Accessible.MenuItem",
                      "Accessible.selected: parent.selected", "focus: root.open && root.keyMapOpen"):
            self.assertIn(token, pause_src)

        hex_re = re.compile(r"#[0-9a-fA-F]{6}\b")
        for qml in (ROOT / "config/quickshell").glob("*.qml"):
            self.assertIsNone(hex_re.search(qml.read_text("utf-8")), f"hardcoded hex in {qml}")


    def test_resource_reads_follow_wayland_activity_and_the_stock_lock(self) -> None:
        metrics = (ROOT / "config/quickshell/WorkspaceMetrics.qml").read_text("utf-8")
        self.assertRegex(metrics, r"IdleMonitor \{\s*id: activity\s*enabled: root\.enabled\s+timeout: 10")
        self.assertIn("respectInhibitors: false", metrics)
        self.assertIn("sampling: unlocked && activity.enabled && !activity.isIdle", metrics)
        self.assertIn("running: root.sampling", metrics)
        self.assertEqual(metrics.count("if (!root.sampling) return"), 4)
        stop = metrics.split("onSamplingChanged: {")[1].split("}")[0]
        for command in ("if (sampling) return", "previousCpu = null", "traffic = null", "gpuMHz = -1"):
            self.assertIn(command, stop)
        self.assertIn("interval: 2000", metrics)
        self.assertIn("root.memoryRatio = Math.min(1, free / capacity)", metrics)
        self.assertIn('path: root.sampling ? "/proc/stat" : ""', metrics)
        self.assertIn('path: root.sampling ? "/proc/meminfo" : ""', metrics)
        self.assertIn('runtimeDirectory + "/workstation-screen-locked"', metrics)
        self.assertIn("watchChanges: true", metrics)
        self.assertIn("root.locked = error !== FileViewError.FileNotFound", metrics)
        niri = (ROOT / "config/niri/default.nix").read_text("utf-8")
        service = niri.split("systemd.user.services.swaylock = ", 1)[1].split("\n  };", 1)[0]
        self.assertNotIn("ExecStartPre", service)
        self.assertIn('Type = "forking";', service)
        self.assertIn('ExecStart = "${lib.getExe config.programs.swaylock.package} --daemonize";', service)
        self.assertRegex(service, r'ExecStartPost = "-[^\n]*install[^\n]*/dev/null %t/workstation-screen-locked"')
        self.assertRegex(service, r'ExecStopPost = "-[^\n]*rm[^\n]*workstation-screen-locked"')

    @unittest.skipUnless(sys.platform == "linux", "requires GNU coreutils")
    def test_lock_unit_creates_and_removes_its_marker(self) -> None:
        unit = (ROOT / "config/niri/default.nix").read_text("utf-8")
        with tempfile.TemporaryDirectory() as runtime:
            marker = Path(runtime) / "workstation-screen-locked"
            def run(directive: str) -> None:
                command = re.search(rf'{directive} = "-\$\{{[^\n]*?"(\w+)"\}} ([^\n]+)"', unit)
                self.assertIsNotNone(command)
                arguments = shlex.split(command[2].replace("%t/", runtime + "/"))
                subprocess.run([command[1], *arguments], check=True)

            self.assertFalse(marker.exists())
            run("ExecStartPost")
            self.assertEqual(marker.read_bytes(), b"")
            self.assertEqual(marker.stat().st_mode & 0o777, 0o600)
            run("ExecStopPost")
            self.assertFalse(marker.exists())

            target = Path(runtime) / "other-file"
            target.write_bytes(b"keep")
            marker.symlink_to(target)
            run("ExecStartPost")
            self.assertFalse(marker.is_symlink())
            self.assertEqual(marker.read_bytes(), b"")
            self.assertEqual(target.read_bytes(), b"keep")

    def test_late_resource_reads_cannot_update_idle_gauges(self) -> None:
        metrics = ROOT / "config/quickshell/WorkspaceMetrics.qml"
        code = r"""
const assert = require("node:assert/strict");
const source = require("node:fs").readFileSync(process.argv[1], "utf8");
const sampleHandler = path => {
    const file = source.split(`"${path}"`)[1];
    return new Function("root", "text", file.split("onLoaded: {")[1].split("\n        }")[0]);
};
const cpu = sampleHandler("/proc/stat");
const memory = sampleHandler("/proc/meminfo");
const metrics = { unlocked: true, sampling: false, previousCpu: null, cpu: -1, memoryRatio: -1 };
cpu(metrics, () => "cpu 20 0 10 70 0 0 0 0\n");
memory(metrics, () => "MemTotal: 2097152 kB\nMemAvailable: 524288 kB\n");
assert.equal(metrics.previousCpu, null);
assert.equal(metrics.memoryRatio, -1);
metrics.sampling = true;
cpu(metrics, () => "cpu 20 0 10 70 0 0 0 0\n");
assert.equal(metrics.cpu, -1);
cpu(metrics, () => "cpu 40 0 15 95 0 0 0 0\n");
memory(metrics, () => "MemTotal: 2097152 kB\nMemAvailable: 524288 kB\n");
assert.equal(metrics.cpu, 0.5);
assert.equal(metrics.memoryRatio, 0.25);
"""
        subprocess.run(["node", "-e", code, str(metrics)], check=True)

    def test_every_surface_moves_and_honours_reduced_motion(self) -> None:
        sys.path.insert(0, str(ROOT / "tools"))
        import check_design
        for name in ("shell", "CommandMenu", "HudGauges", "Notifications", "PauseMenu", "SituationCommand", "WorldTravel"):
            qml = (ROOT / f"config/quickshell/{name}.qml").read_text("utf-8")
            self.assertEqual(check_design.qml_violations(name, qml), [], name)
        shell = (ROOT / "config/quickshell/shell.qml").read_text("utf-8")
        self.assertEqual(shell.count("reducedMotion: root.reducedMotion"), 9)
        self.assertIn("root.preferredReducedMotion = root.palette.reducedMotion === true", shell)
        self.assertIn('target: "motion"', shell)
        nix = (ROOT / "config/quickshell/default.nix").read_text("utf-8")
        self.assertIn("options.workstation.quickshell.reducedMotion", nix)
        self.assertIn("inherit (cfg) reducedMotion", nix)

    def test_panels_outlive_their_exit_and_exit_faster(self) -> None:
        shell = (ROOT / "config/quickshell/shell.qml").read_text("utf-8")
        self.assertRegex(shell, r"onHidden: \{\s*root\.cmdShowing = false\s*root\.requestedCommandScreen = null")
        self.assertRegex(shell, r"onHidden: \{\s*root\.pauseShowing = false")
        for name in ("CommandMenu", "PauseMenu", "Notifications", "SituationCommand", "WorldTravel"):
            qml = (ROOT / f"config/quickshell/{name}.qml").read_text("utf-8")
            entry, exit_ = re.search(r"\? \(root\.reducedMotion \? 120 : (\d+)\) : \(root\.reducedMotion \? 90 : (\d+)\)", qml).groups()
            self.assertLess(int(exit_), int(entry), name)
        for name in ("CommandMenu", "PauseMenu"):
            qml = (ROOT / f"config/quickshell/{name}.qml").read_text("utf-8")
            self.assertIn("onShownChanged: if (shown === 0 && !open) hidden()", qml)
            self.assertIn("Behavior on y", qml)

    def test_overlay_visibility_uses_the_requested_screen(self) -> None:
        shell = (ROOT / "config/quickshell/shell.qml").read_text("utf-8")
        for screen, condition in (
            ("commandScreen", "root.paletteReady && root.cmdShowing"),
            ("pauseScreen", "root.paletteReady && root.pauseShowing"),
            ("interactionScreen", "compositorAdapter.targetModel?.open === true"),
        ):
            self.assertIn(
                f"screen: root.{screen}\n        visible: root.{screen} !== null && {condition}",
                shell,
                f"{condition} must avoid reentering visible when its window announces a screen",
            )

    def test_commands_follow_the_pressed_bar_until_its_output_is_removed(self) -> None:
        shell = (ROOT / "config/quickshell/shell.qml").read_text()
        self.assertIn("function toggle(): void { root.toggleCommandMenu() }", shell)
        self.assertIn("commandScreen: availableScreen(requestedCommandScreen)", shell)
        self.assertIn("implicitWidth: Math.round(268 * root.commandScale)", shell)
        handlers = re.findall(r"    function (?:toggleCommandMenu|availableScreen|screenScale)\(.*?\n    \}", shell, re.S)
        self.assertEqual(len(handlers), 3)
        code = r"""
const assert = require("node:assert/strict")
const interactionScreen = {width: 2560, height: 1440}
const dock = {width: 2048, height: 1152}
const Quickshell = {screens: [interactionScreen, dock]}
const root = {}, notifications = {open: true}, soundCue = {play() {}}
const compositorAdapter = {
    targetModel: {dismiss() {}}, commandMenuOpen: false,
    toggleCommandMenu() { this.commandMenuOpen = !this.commandMenuOpen }
}
const display = () => availableScreen(root.requestedCommandScreen)
toggleCommandMenu(dock)
assert.equal(display(), dock)
assert.equal(screenScale(display()), 0.8)
assert.equal(notifications.open, false)
Quickshell.screens.pop()
assert.equal(display(), interactionScreen)
assert.equal(screenScale(display()), 1)
Quickshell.screens.push(dock)
toggleCommandMenu()
assert.equal(display(), dock)
toggleCommandMenu()
assert.equal(display(), interactionScreen)
"""
        subprocess.run(["node", "-e", "\n".join(handlers) + code], check=True)

    def test_fullscreen_keeps_command_menu_and_inbox_keyboard_reachable(self) -> None:
        shell = (ROOT / "config/quickshell/shell.qml").read_text("utf-8")
        notifications = (ROOT / "config/quickshell/Notifications.qml").read_text("utf-8")
        for text, anchor, layer, opened in (
            (shell, "id: commandMenuLoader", "WlrLayer.Overlay", "compositorAdapter.commandMenuOpen"),
            (notifications, "active: notificationWindow.visible", "root.open ? WlrLayer.Overlay : WlrLayer.Top", "root.open"),
        ):
            with self.subTest(anchor=anchor):
                panel = text.split(anchor, 1)[0].rsplit("PanelWindow {", 1)[1]
                self.assertIn(f"WlrLayershell.layer: {layer}\n", panel)
                self.assertIn(f"WlrLayershell.keyboardFocus: {opened} ? WlrKeyboardFocus.Exclusive : WlrKeyboardFocus.None", panel)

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
