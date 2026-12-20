import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from qml_text import qml_source

ROOT = Path(__file__).resolve().parents[2]


class HomePauseMenuTests(unittest.TestCase):
    def test_pause_control_center_has_actionable_sections_and_an_on_demand_inspector(self) -> None:
        pause = qml_source(ROOT / "config/quickshell/PauseMenu.qml")
        sections = re.findall(r'label: "([^"]+)", title: "[^"]+", slots:', pause)
        self.assertEqual(sections, ["Status", "Audio", "Network", "Bluetooth", "Display", "Save Point", "Power", "Dashboard"])
        for feature in ("Qt.Key_Tab", "Qt.Key_Backtab", "Qt.Key_PageDown", "Pipewire.defaultAudioSink",
                        '["timeout", seconds].concat(command)', 'root.queryKey === root.selectionKey'):
            self.assertIn(feature, pause)
        listener = pause.split("id: outputPorts", 1)[1].split("function readOutputPorts", 1)[0]
        self.assertIn("active: wanted && !failed", listener)
        self.assertRegex(listener, r"Timer\s*\{\s*id: handshake; running: true; interval: 3000; onTriggered: outputPorts.lost\(ports\)\s*\}")
        self.assertIn('running: handshake.running; onTriggered: hello.running = true', listener)
        self.assertIn('["timeout", "2s", root.theme.pactl, "info"]', listener)
        self.assertNotRegex(pause, r"handshake\.(?:(?:start|restart)\(|(?:repeat|running)\s*=)")
        self.assertNotIn("--list-generations", pause)
        self.assertIn('"--no-pager", "--legend=no"', pause)
        for command in ('["foot", "--hold", "-e", "vpn-switch", "menu"]',
                        '["foot", "--hold", "-e", "kh-boot-usb"]',
                        '["niri", "msg", "outputs"]'):
            self.assertIn(command, pause)
        shell = qml_source(ROOT / "config/quickshell/shell.qml")
        panel = shell.split('WlrLayershell.namespace: "workstation-pause"', 1)[1].split("    PanelWindow {", 1)[0]
        loader = panel.split("Loader {", 1)[1]
        self.assertIn("anchors.fill: parent", loader)
        self.assertIn("sourceComponent: pauseMenuComp", loader)

    def test_switch_toggles_probe_the_real_state_and_flip_it(self) -> None:
        pause = qml_source(ROOT / "config/quickshell/PauseMenu.qml")
        switches = {m[0]: m for m in re.findall(
            r'label: "([^"]+)", title: "[^"]+", desc: "[^"]+", action: "switch",\s*'
            r'probe: (\[[^\]]*\]),\s*on: (\[[^\]]*\]), off: (\[[^\]]*\])', pause)}
        self.assertEqual(sorted(switches), ["Airplane mode", "Keep awake", "Screen recording", "VPN switch", "Wi-Fi radio"])
        self.assertEqual(json.loads(switches["Screen recording"][2]), ["setsid", "-f", "screen-record"])
        self.assertEqual(json.loads(switches["Screen recording"][3]), ["screen-record", "stop"])
        self.assertEqual(json.loads(switches["VPN switch"][2])[-2:], ["vpn-switch", "on"])
        vpn = (ROOT / "modules/system/vpn.nix").read_text("utf-8")
        self.assertIn('command = "${vpnSwitch}/bin/vpn-switch ${choice}"; options = [ "NOPASSWD" ];', vpn)
        self.assertIn('[ "on" "off" ];', vpn)
        self.assertIn('command: ["wifi-now"]', pause)
        self.assertIn('label: "Do Not Disturb", title: "通知停止"', pause)
        self.assertIn('case "dnd": dndToggled(); break', pause)
        self.assertIn("onDndToggled: root.preferredDnd = !root.preferredDnd",
                      qml_source(ROOT / "config/quickshell/shell.qml"))
        self.assertEqual(json.loads(switches["Keep awake"][2]), ["workstation-keep-awake"])
        with tempfile.TemporaryDirectory() as directory:
            rfkill = Path(directory) / "rfkill"
            def probe(label, wlan, bluetooth):
                rfkill.write_text(f"#!/bin/sh\ncase \"$*\" in *wlan) echo {wlan};; *) echo {bluetooth}; echo {wlan};; esac\n")
                rfkill.chmod(0o755)
                command = json.loads(switches[label][1])
                env = {"PATH": f"{directory}:{os.environ['PATH']}"}
                return subprocess.run(command, env=env, check=False).returncode == 0
            self.assertTrue(probe("Wi-Fi radio", "unblocked", "blocked"))
            self.assertFalse(probe("Wi-Fi radio", "blocked", "unblocked"))
            self.assertTrue(probe("Airplane mode", "blocked", "blocked"))
            self.assertFalse(probe("Airplane mode", "blocked", "unblocked"))
        self.assertEqual(json.loads(switches["Airplane mode"][2]), ["rfkill", "block", "all"])
        self.assertEqual(json.loads(switches["Wi-Fi radio"][3]), ["rfkill", "block", "wlan"])

    def test_pause_key_map_shows_the_configured_fullscreen_shortcut(self) -> None:
        config = (ROOT / "config/niri/default.nix").read_text("utf-8")
        fullscreen = re.search(r"^[ \t]*(\S+) [^\n]*\{\s*fullscreen-window;", config, re.MULTILINE)
        self.assertIsNotNone(fullscreen, "Niri fullscreen needs a keyboard binding")
        pause = qml_source(ROOT / "config/quickshell/PauseMenu.qml")
        key_map = pause.split("readonly property var keyPages: ", 1)[1]
        self.assertRegex(key_map, rf'\["{re.escape(fullscreen[1])}", "[^"]+"\]')

    def test_direct_key_map_cycles_topics_without_moving_the_pause_selection(self) -> None:
        niri = (ROOT / "config/niri/default.nix").read_text()
        shell = qml_source(ROOT / "config/quickshell/shell.qml")
        self.assertIn('Mod+F1 repeat=false { spawn "quickshell" "ipc" "call" "pauseMenu" "keyMap"; }', niri)
        self.assertIn('function keyMap(): void', shell)
        code = r"""
const assert = require("node:assert/strict")
const vm = require("node:vm")
const src = require("node:fs").readFileSync(0, "utf8")
const pageBinding = src.match(/property var keyPages: ([\s\S]+?\n    \])/)[1]
assert.equal(vm.runInNewContext(pageBinding, {keyMapOpen:false}).length, 0)
const pages = vm.runInNewContext(pageBinding, {keyMapOpen:true})
for (const term of ["Print", "Ctrl+c", "Mod+Ctrl+F", "Mod+Alt+I", "Bluetooth",
    "VPN", "Wi-Fi", "Neovim", "Yazi", "LibreWolf", "tmux", "Zsh", "Foot"]) {
    assert.ok(pages.some(page => page.flat().some(value => value.includes(term))), term)
}
const state = vm.createContext({
    Qt: {NoModifier:0, ShiftModifier:1, KeypadModifier:4, Key_Tab:9, Key_Backtab:10, Key_1:49,
        Key_Left:11, Key_Right:12, Key_Up:13, Key_Down:14, Key_Escape:15, Key_Return:16, Key_H:17},
    driveSelecting:false, requestedSection:"Audio", sections:undefined, keyPages:pages, soundCue:null,
    keyMapOpen:false, keyPage:0, selectedIndex:2, sectionIndex:5, pendingConfirmIndex:2,
    work:{contentY:18, height:100, contentHeight:302}, action:{action:"keymap"},
    closed:false, closeRequested() { state.closed = true }
})
for (const name of ["openRequestedSection","dismiss","triggerSlot","selectSection","clearSelectionFeedback",
                    "changeKeyPage","adjustSelection","moveSelection"]) {
    const start = src.indexOf("    function " + name + "(")
    assert.ok(start >= 0, name)
    state[name] = vm.runInContext("(" + src.slice(start, src.indexOf("\n    }", start) + 6) + ")", state)
}
const press = vm.runInContext("(" + src.match(/Keys\.onPressed: ([\s\S]+?\n    })/)[1] + ")", state)
state.openRequestedSection()
assert.equal(state.sectionIndex,5)
state.sections = [{label:"Status"}, {label:"Audio"}]
state.openRequestedSection()
assert.equal(state.sectionIndex,1)
state.requestedSection = "Key Map"
state.openRequestedSection()
assert.ok(state.keyMapOpen)
assert.equal(state.pendingConfirmIndex,-1)
assert.deepEqual([state.sectionIndex,state.selectedIndex,state.keyPage,state.work.contentY], [0,0,0,0])
state.work.contentY=35
for (const modifiers of [1,2]) {
    for (const key of [11,12,13,14,15]) {
        press({key,modifiers})
        assert.deepEqual([state.keyPage,state.work.contentY,state.closed], [0,35,false])
    }
}
press({key:state.Qt.Key_Left,modifiers:0})
assert.equal(state.keyPage,pages.length-1)
assert.equal(state.work.contentY,0)
press({key:9,modifiers:0})
assert.equal(state.keyPage,0)
press({key:10,modifiers:1})
assert.equal(state.keyPage,pages.length-1)
press({key:state.Qt.Key_Down,modifiers:0})
assert.equal(state.work.contentY,20)
press({key:state.Qt.Key_Up,modifiers:0})
assert.equal(state.work.contentY,0)
press({key:state.Qt.Key_Right,modifiers:state.Qt.KeypadModifier})
assert.equal(state.keyPage,0)
assert.deepEqual([state.sectionIndex,state.selectedIndex], [0,0])
press({key:state.Qt.Key_Escape,modifiers:0,isAutoRepeat:true})
assert.equal(state.closed,false)
press({key:state.Qt.Key_Escape,modifiers:0})
assert.equal(state.closed,true)
state.closed=false
state.requestedSection="Status"
state.selectSection(0)
press({key:state.Qt.Key_Return,modifiers:0})
for (const back of [state.Qt.Key_Escape, state.Qt.Key_H]) {
    press({key:state.Qt.Key_Tab,modifiers:0})
    assert.equal(state.keyPage,1)
    press({key:state.Qt.Key_Down,modifiers:0})
    press({key:back,modifiers:0})
    assert.deepEqual([state.keyMapOpen,state.closed,state.work.contentY], [false,false,0])
    press({key:state.Qt.Key_Return,modifiers:0})
    assert.deepEqual([state.keyMapOpen,state.keyPage], [true,0])
}
"""
        subprocess.run(["node", "-e", code], input=qml_source(ROOT / "config/quickshell/PauseMenu.qml"),
                       text=True, check=True)

    def test_slash_searches_every_key_map_page(self) -> None:
        code = r"""
const assert = require("node:assert/strict")
const vm = require("node:vm")
const src = require("node:fs").readFileSync(0, "utf8")
const binding = name => src.match(new RegExp("readonly property var " + name + ": ([\\s\\S]+?\\n    [\\]}])"))[1]
const pages = vm.runInNewContext(binding("keyPages"), {keyMapOpen: true, Lang: {t: text => text}})
const sounds = []
const state = vm.createContext({
    Qt: {NoModifier: 0, ShiftModifier: 1, ControlModifier: 2, KeypadModifier: 4, Key_Tab: 9, Key_Backtab: 10, Key_1: 49,
        Key_Left: 11, Key_Right: 12, Key_Up: 13, Key_Down: 14, Key_Escape: 15, Key_Return: 16, Key_H: 17, Key_L: 18,
        Key_Slash: 19, Key_Backspace: 20, Key_PageUp: 21, Key_PageDown: 22, Key_W: 23},
    Lang: {t: text => text}, keyPages: pages, keyMapOpen: true, keyPage: 0, keySearching: false, keyQuery: "",
    driveSelecting: false, requestedSection: "Key Map", sections: [], selectedIndex: 0, sectionIndex: 0,
    action: {action: "keymap"}, work: {contentY: 40, height: 100, contentHeight: 900},
    soundCue: {play(id) { sounds.push(id) }}, closed: false, closeRequested() { state.closed = true },
})
Object.defineProperty(state, "keyMatches", {get: () => vm.runInContext("(function () " + binding("keyMatches") + ")()", state)})
for (const name of ["clearSelectionFeedback", "dismiss", "changeKeyPage", "moveSelection", "adjustSelection", "selectSection", "stepSection", "triggerSlot"]) {
    const start = src.indexOf("    function " + name + "(")
    if (start >= 0) state[name] = vm.runInContext("(" + src.slice(start, src.indexOf("\n    }", start) + 6) + ")", state)
}
const press = vm.runInContext("(" + src.match(/Keys\.onPressed: ([\s\S]+?\n    })/)[1] + ")", state)
const key = (key, text = "", modifiers = 0) => { const event = {key, text, modifiers, accepted: false}; press(event); return event.accepted }
const type = text => [...text].forEach(ch => key(0, ch, ch === ch.toUpperCase() && ch !== ch.toLowerCase() ? 1 : 0))

key(state.Qt.Key_Slash, "/")
assert.ok(state.keySearching)
assert.deepEqual(sounds, ["menu-move"])
type("wi")
assert.equal(state.keyQuery, "wi")
type("-F")
key(state.Qt.Key_Backspace)
key(state.Qt.Key_Backspace)
key(state.Qt.Key_Backspace)
assert.equal(state.keyQuery, "w")
key(24, "\x7f")
assert.equal(state.keyQuery, "w", "Delete sends DEL, which is not typed into the search")
type("i-fi")
const rows = state.keyMatches.slice(1)
assert.ok(rows.length >= 1, "Wi-Fi is on a later page and still matches")
assert.ok(rows.every(row => row.some(cell => cell.toLowerCase().includes("wi-fi"))))
assert.match(state.keyMatches[0], /\/wi-fi   \(\d+\)$/)
state.keyQuery = "zzzz-no-such-key"
assert.equal(state.keyMatches.length, 1, "no match leaves only the title")
state.keyQuery = "hjkl"
assert.equal(key(0, "w", state.Qt.ControlModifier), false, "Ctrl shortcuts are not typed into the search")
assert.equal(state.keyQuery, "hjkl")
state.work.contentY = 0
key(state.Qt.Key_Down)
assert.equal(state.work.contentY, 20, "Up and Down still scroll the results")
key(state.Qt.Key_Escape)
assert.deepEqual([state.keySearching, state.keyQuery, state.keyMapOpen, state.closed], [false, "", true, false])
key(state.Qt.Key_Slash, "/")
key(state.Qt.Key_Escape)
key(state.Qt.Key_Escape)
assert.equal(state.closed, true, "a second Escape leaves the Key Map as before")
"""
        subprocess.run(["node", "-e", code], input=qml_source(ROOT / "config/quickshell/PauseMenu.qml"),
                       text=True, check=True)

    def test_left_right_and_shift_tab_move_between_tabs_both_ways(self) -> None:
        code = r"""
const assert = require("node:assert/strict")
const vm = require("node:vm")
const src = require("node:fs").readFileSync(0, "utf8")
const sounds = []
const state = vm.createContext({
    Qt: {NoModifier:0, ShiftModifier:1, KeypadModifier:4, Key_Tab:9, Key_Backtab:10, Key_1:49,
        Key_Left:11, Key_Right:12, Key_Up:13, Key_Down:14, Key_Escape:15, Key_Return:16, Key_H:17, Key_L:18},
    sections: ["Status", "Audio", "Network", "Power"].map(label => ({label})),
    closeRequested() { state.closed = true },
    sectionIndex: 0, selectedIndex: 3, keyMapOpen: false, keyPage: 0, driveSelecting: false,
    action: {action: "lock"}, audio: {volume: 0.5}, bluetoothAdapter: {enabled: false},
    inspect: {running: false}, work: {contentY: 0}, wifiNetworks: [], selectedWifi: null, nextDevice: () => null, soundCue: {play(id) { sounds.push(id) }},
})
for (const name of ["clearSelectionFeedback", "selectSection", "stepSection", "changeKeyPage", "adjustSelection", "dismiss"]) {
    const start = src.indexOf("    function " + name + "(")
    assert.ok(start >= 0, name)
    state[name] = vm.runInContext("(" + src.slice(start, src.indexOf("\n    }", start) + 6) + ")", state)
}
const press = vm.runInContext("(" + src.match(/Keys\.onPressed: ([\s\S]+?\n    })/)[1] + ")", state)
const key = (key, modifiers = 0) => press({key, modifiers})
key(state.Qt.Key_Left)
assert.equal(state.sectionIndex, 3, "Left from the first tab wraps to the last")
assert.equal(state.selectedIndex, 0)
key(state.Qt.Key_Right)
key(state.Qt.Key_Right)
assert.equal(state.sectionIndex, 1)
key(state.Qt.Key_Backtab, state.Qt.ShiftModifier)
assert.equal(state.sectionIndex, 0, "Shift+Tab goes back a tab")
key(state.Qt.Key_Tab)
assert.equal(state.sectionIndex, 1)
assert.deepEqual(sounds, ["menu-move", "menu-move", "menu-move", "menu-move", "menu-move"])
for (const [action, check] of [
    ["volume", () => assert.equal(state.audio.volume, 0.55)],
    ["bluetooth-device", () => {}],
    ["wifi", () => {}],
]) {
    state.action = {action}
    key(state.Qt.Key_Right)
    assert.equal(state.sectionIndex, 1, action + " keeps Left/Right for its value")
    check()
}
state.action = {action: "lock"}
state.driveSelecting = true
key(state.Qt.Key_Right)
assert.equal(state.sectionIndex, 1, "choosing a Drive Form keeps the tab")
state.driveSelecting = false
sounds.length = 0
state.selectSection(0)
assert.deepEqual(sounds, [], "opening a section programmatically stays quiet")
state.selectSection(2, true)
assert.deepEqual(sounds, ["button-pressed"])
assert.equal(state.sectionIndex, 2)
sounds.length = 0
key(state.Qt.Key_1)
assert.equal(state.sectionIndex, 0)
key(state.Qt.Key_Escape)
assert.equal(state.closed, true)
assert.deepEqual(sounds, ["button-pressed", "button-pressed"])
"""
        subprocess.run(["node", "-e", code], input=qml_source(ROOT / "config/quickshell/PauseMenu.qml"),
                       text=True, check=True)

    def test_long_mode_lists_preserve_all_display_scales(self) -> None:
        code = r"""
const assert = require("node:assert/strict");
const vm = require("node:vm");
const source = require("node:fs").readFileSync(0, "utf8");
const state = {
    open: true, selectionKey: "4:1", soundCue: null, keyMapOpen: false,
    driveSelecting: false, inspect: {}, stdout: {}, stderr: {},
};
state.root = state;
const context = vm.createContext(state);
state.action = vm.runInContext("(" + source.match(/\{ label: "Outputs",[^}]+\}/)[0] + ")", context);
for (const name of ["triggerSlot", "runInspection"]) {
    const start = source.indexOf("    function " + name + "(");
    vm.runInContext(source.slice(start, source.indexOf("\n    }", start) + 6), context);
}
const handler = source.split("id: inspect\n")[1].match(/onExited: (function\(code\) \{[^]*?\n        \})/)[1];
const exit = vm.runInContext("(" + handler + ")", context);
function query(text, code = 0) {
    state.triggerSlot();
    assert.equal(state.inspect.running, true);
    state.stdout.text = text;
    state.stderr.text = "Output unavailable";
    state.operation = state.inspect.operation;
    state.inspect.running = false;
    exit(code);
    return state.result;
}
const modes = Array.from({length: 100}, (_, i) => "    2560x1440@" + (50 + i) + ".000\n").join("");
const external = name => 'Output "External" (' + name + ')\n  Scale: 1.25\n  Available modes:\n' + modes;
const panel = 'Output "Internal" (eDP-1)\n  Scale: 1\n  Available modes:\n    1920x1080@60.000 (current)';
const result = query(external("DP-1") + external("DP-2") + panel);
for (const key of ["DP-1", "DP-2", "eDP-1"]) assert.ok(result.includes("(" + key + ")"), "missing " + key);
assert.equal(result.match(/Scale: 1\.25/g).length, 2);
assert.ok(result.includes("Scale: 1\n"));
assert.ok(result.length <= 4096);
assert.equal(query(panel), panel);
assert.equal(query(panel, 1), "Output unavailable");
"""
        result = subprocess.run(
            ["node", "-e", code], text=True, capture_output=True,
            input=qml_source(ROOT / "config/quickshell/PauseMenu.qml"),
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_pause_details_use_the_same_display_font_as_the_clock(self) -> None:
        pause = qml_source(ROOT / "config/quickshell/PauseMenu.qml")
        details = pause.split("id: details", 1)[1].split("font.pixelSize:", 1)[0]
        shortcuts = pause.split("id: shortcuts", 1)[1].split("id: details", 1)[0]
        self.assertIn("font: details.font", shortcuts)
        self.assertIn("Accessible.name: root.keyMapText", shortcuts)
        pages = json.loads(re.search(r"property var keyPages: [^\n]*(\[\n[\s\S]+?\n    \])", pause)[1])
        self.assertGreaterEqual(len(pages), 10)
        for page in pages:
            self.assertGreater(len(page), 1)
            self.assertTrue(isinstance(page[0], str) and page[0].strip(), page)
            for row in page[1:]:
                self.assertIsInstance(row, list)
                self.assertEqual(len(row), 2, row)
                self.assertTrue(all(isinstance(value, str) and value.strip() for value in row), row)
        self.assertRegex(pause, r"component MenuLabel: Text \{\s*font.family: root.menuFont")
        self.assertRegex(pause, r"MenuLabel \{\s*id: details")
        self.assertRegex(pause, r"MenuLabel \{\s*anchors.centerIn: parent\s*text: Qt.formatTime")
        self.assertNotIn("font.family:", details)

    def test_save_point_reuses_bounded_read_only_inspection(self) -> None:
        pause = qml_source(ROOT / "config/quickshell/PauseMenu.qml")
        save = pause.split('label: "Save Point"', 1)[1].split('label: "Power"', 1)[0]
        self.assertIn('["nixos-version", "--json"]', save)
        self.assertIn('restic snapshots --no-lock --json latest', save)
        self.assertIn('timeout: "15s"', save)
        self.assertIn('["Mod+Alt+Space", "ショートカット"]', pause)
        self.assertNotIn("--list-generations", save)
        self.assertNotIn("nixos-rebuild", save)
        self.assertRegex(pause, r"onOpenChanged: \{\s+pendingConfirmIndex = -1\s+if \(open\) \{\s+openRequestedSection\(\)")
        niri = (ROOT / "config/niri/default.nix").read_text("utf-8")
        self.assertIn('Mod+S repeat=false { spawn "quickshell" "ipc" "call" "pauseMenu" "savePoint"; }', niri)
        shell = qml_source(ROOT / "config/quickshell/shell.qml")
        self.assertIn('function savePoint(): void', shell)
        self.assertIn('root.togglePauseMenu(null, "Save Point")', shell)

    @unittest.skipUnless(shutil.which("restic") and shutil.which("jq"), "requires Restic and jq")
    def test_save_point_selects_latest_instant_across_hosts(self) -> None:
        pause = qml_source(ROOT / "config/quickshell/PauseMenu.qml")
        entry = pause.split('label: "Last backup"', 1)[1].split("} ]", 1)[0]
        query = json.loads('["' + entry.split('command: ["', 1)[1].split('"] }', 1)[0] + '"]')
        with tempfile.TemporaryDirectory() as scratch:
            folder = Path(scratch)
            work = folder / "work"
            work.mkdir()
            (work / "note.txt").write_text("snapshot fixture", encoding="utf-8")
            env = dict(os.environ, RESTIC_REPOSITORY=str(folder / "repository"),
                       RESTIC_PASSWORD="disposable-test", RESTIC_CACHE_DIR=str(folder / "cache"))
            def restic(*args, zone="UTC"):
                return subprocess.run(["restic", *args], cwd=work, env=dict(env, TZ=zone),
                                      text=True, capture_output=True, timeout=20, check=True)
            restic("init")
            restic("backup", "--host", "first", "--time", "2024-12-09 12:00:00", "note.txt",
                   zone="Asia/Kuala_Lumpur")
            restic("backup", "--host", "second", "--time", "2024-12-09 09:00:00", "note.txt")
            (folder / "repository" / "locks").chmod(0o500)
            status = subprocess.run(query, env=env, text=True, capture_output=True, timeout=15, check=True)
            self.assertEqual(status.stdout.strip(), "2024-12-09T09:00:00Z")


    def test_usb_preview_refreshes_after_monitor_subscription_and_hotplug(self) -> None:
        result = subprocess.run(
            ["node", "-e", r"""
const assert = require("node:assert/strict");
const vm = require("node:vm");
const source = require("node:fs").readFileSync(0, "utf8");
const probe = { running: false, pending: false };
const fingerprint = "a".repeat(64);
const replacement = "b".repeat(64);
const media = (name, identity) => ({ name, fingerprint: identity });
const launches = [];
let closed = false;
const later = [];
const state = { usbSelected: true, usbProbe: probe, usbMedia: null, usbNameOutput: { text: "" },
    keyMapOpen: false, driveSelecting: false, soundCue: null, pendingConfirmIndex: -1,
    Qt: { callLater: callback => later.push(callback) },
    action: { action: "usb-boot", command: ["foot", "--hold", "-e", "kh-boot-usb"] },
    adapter: { spawnCommand: command => launches.push(Array.from(command)) },
    closeRequested: () => { closed = true; }
};
state.root = state;
Object.defineProperty(state, "pending", { get: () => probe.pending, set: value => { probe.pending = value; } });
const context = vm.createContext(state);
for (const name of ["refreshUsbName", "triggerSlot"]) {
    const start = source.indexOf("    function " + name + "(");
    const end = source.indexOf("\n    }", start) + 6;
    vm.runInContext(source.slice(start, end), context);
}
state.triggerSlot();
assert.deepEqual(launches, [], "no confirmation before a USB device is detected");
assert.equal(closed, false);
assert.equal(probe.running, true, "Enter retries a failed probe");
state.triggerSlot();
assert.equal(probe.pending, false, "Enter cannot queue a retry while a probe is running");
const decode = source.match(/function readUsbMedia\(payload\) \{[\s\S]+?\n    \}/)[0];
vm.runInContext(decode, context);
const handler = source.match(/onRead: (line => \{[\s\S]+?\n            \})/)[1];
const readMonitor = vm.runInContext(handler, context);
const finish = source.match(/id: usbProbe[\s\S]+?onExited: (function\(code\) \{[\s\S]+?\n        \})/)[1];
const finishProbe = vm.runInContext("(" + finish + ")", context);
probe.running = false;
finishProbe(124);
state.triggerSlot();
assert.deepEqual(launches, [], "timeout never launches the picker");
assert.equal(probe.running, true);
probe.running = false;
readMonitor("monitor will print the received events for:");
assert.equal(probe.running, false);
readMonitor("UDEV - the event which udev sends out after rule processing");
assert.equal(probe.running, true, "rescan after subscribing to block events");
probe.running = false;
state.usbNameOutput.text = JSON.stringify(media("Kali Live", fingerprint));
finishProbe(0);
assert.equal(state.usbMedia.name, "Kali Live");
state.refreshUsbName();
readMonitor("UDEV  [100.000000] remove /devices/virtual/block/sda (block)");
assert.equal(state.usbMedia, null, "a hotplug must invalidate the previous preview immediately");
assert.equal(probe.pending, true);
state.triggerSlot();
assert.deepEqual(launches, []);
probe.running = false;
finishProbe(0);
assert.equal(state.usbMedia, null, "ignore a probe superseded by a hotplug");
later.shift()();
assert.equal(probe.running, true);
probe.running = false;
state.usbNameOutput.text = JSON.stringify(media("New Live Device", replacement));
finishProbe(0);
state.triggerSlot();
assert.deepEqual(launches, [["foot", "--hold", "-e", "kh-boot-usb", "--select", replacement]]);
assert.equal(closed, true);
assert.equal(state.readUsbMedia('{"name":"Kali","fingerprint":"garbage"}'), null);
assert.equal(state.readUsbMedia("invalid JSON"), null);
state.usbSelected = false;
readMonitor("UDEV  [101.000000] add /devices/virtual/block/sdb (block)");
assert.equal(probe.running, false);
"""],
            input=qml_source(ROOT / "config/quickshell/PauseMenu.qml"),
            text=True,
            capture_output=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_network_links_use_the_configured_manager(self) -> None:
        result = subprocess.run(
            ["node", "-e", r"""
const assert = require("node:assert/strict");
const vm = require("node:vm");
const source = require("node:fs").readFileSync(0, "utf8");
const item = source.match(/\{ label: "Network links",[^}]+\}/)[0];
function command(networkManager) {
    const context = {theme: {networkManager}};
    return Array.from(vm.runInNewContext("(" + item + ")", context).command);
}
assert.deepEqual(command(false), ["networkctl", "list", "--no-pager"]);
assert.deepEqual(command(true), ["nmcli", "-c", "no", "-f", "DEVICE,TYPE,STATE", "device", "status"]);
"""],
            input=qml_source(ROOT / "config/quickshell/PauseMenu.qml"), text=True, capture_output=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_disappeared_devices_require_a_new_selection(self) -> None:
        result = subprocess.run(
            ["node", "-e", r"""
const assert = require("node:assert/strict");
const vm = require("node:vm");
const source = require("node:fs").readFileSync(0, "utf8");
const sections = vm.runInNewContext(source.match(/property var sections: (\[[\s\S]+?\n    \])/)[1], {UI: {DashboardState: {}}, theme: {}});
const controls = sections.find(section => section.label === "Audio").slots;
assert.deepEqual(Array.from(controls, item => item.label), [
    "Output device", "Output volume", "Mute output", "Input device", "Input volume", "Mute input"
]);
const PwNodeType = {AudioSource:9, AudioSink:17, AudioDuplex:25};
const node = (name, isSink) => ({name, isSink, isStream:false, ready:true,
    type:isSink ? PwNodeType.AudioSink : PwNodeType.AudioSource, audio:{volume:0.5, muted:false}});
const speakers = node("speakers", true);
const headphones = node("headphones", true);
const internal = node("internal", false);
let usb = node("usb", false);
const nodes = { values: [speakers, internal, {...usb, isStream:true}, { name:"camera", isSink:false }, headphones, usb] };
const state = { section:{label:"Audio"}, action: controls[0], open: true, selectedDeviceKey: "", soundCue: null, PwNodeType,
    Pipewire: { ready:true, nodes, defaultAudioSink:speakers, defaultAudioSource:internal,
        preferredDefaultAudioSink:speakers, preferredDefaultAudioSource:internal },
    BluetoothDeviceState: { Connected: 1, Disconnected: 0 },
    BluetoothAdapterState: { Enabled: 1, Disabled: 0 },
    keyMapOpen: false, driveSelecting: false, wifiNetworks: [], inspect: { running: false }, selectionKey: "network:2",
    work: {contentY:0}, audioChoice: null, theme: {}, outputAvailability: null,
    outputPorts: {active:true, failed:false, item:{get busy() { return probe.running; }}},
};
const context = vm.createContext(state);
for (const name of ["inputMode", "inputNode", "audioNode", "sharedInput", "audio", "audioDevices", "selectedAudioDevice",
    "selectedBluetoothDevice", "selectedWifi"]) {
    const binding = source.match(new RegExp("property (?:var|bool) " + name + ":([\\s\\S]+?)\\n    (?:readonly|required) property"))[1];
    Object.defineProperty(state, name, { get: () => vm.runInContext(binding, context) });
}
for (const name of ["nextDevice", "adjustSelection", "triggerSlot", "deviceSummary", "audioEndpoint", "readOutputPorts", "nmWifiNetworks", "readWifiNetworks",
    "runInspection", "listWifiNetworks", "dismiss", "clearSelectionFeedback"]) {
    const start = source.indexOf("    function " + name + "(");
    const end = source.indexOf("\n    }", start) + 6;
    vm.runInContext(source.slice(start, end), context);
}
const phantom = node("missing-hdmi", true);
nodes.values.unshift(phantom);
assert.equal(state.audioDevices.length, 0, "wait for the first port inventory before choosing an output");
assert.equal(state.deviceSummary(), "読込中");
const ports = state.outputPorts.item;
const probe = vm.createContext({root: state, outputPorts:state.outputPorts, ports, running:false, pending:false,
    sinks:{text:""}, Lang:{parse:JSON.parse}});
const inventory = source.slice(source.indexOf("id: outputPorts"), source.indexOf("function readOutputPorts"));
const loader = vm.createContext(state.outputPorts);
loader.root = state;
vm.runInContext(inventory.match(/function lost\(session\) \{[\s\S]*?\n +\}/)[0], loader);
vm.runInContext(inventory.match(/function refresh\(\) \{[\s\S]*?\n +\}/)[0], probe);
const finish = vm.runInContext(inventory.match(/^( +)onExited: (code => \{[\s\S]*?\n\1\})/m)[2], probe);
function report(ports) {
    assert.equal(probe.running, true);
    probe.sinks.text = JSON.stringify(ports);
    probe.running = false;
    finish(0);
}
const off = {availability: "not available"};
const availablePort = {availability: "available"};
for (const invalid of [[null], [{ports:[off]}], [{name:"x", ports:[null]}]]) {
    state.readOutputPorts(invalid);
    assert.equal(Array.from(state.outputAvailability.values()).includes(false), false);
}
assert.doesNotMatch(inventory, /onStarted:\s*probe\.refresh/, "spawning the listener does not confirm subscription");
const handshake = {running:true, stop() {this.running = false;}};
const event = vm.runInNewContext(inventory.match(/^( +)onRead: (line => \{[\s\S]*?\n\1\})/m)[2], {probe, handshake});
event("Event 'change' on client #7");
assert.equal(handshake.running, false);
assert.equal(probe.running, true);
event("Event 'new' on client #8");
assert.equal(probe.pending, false, "the inventory client must not trigger another probe");
report([{name:headphones.name, ports:[off]}]);
assert.ok(!state.audioDevices.includes(headphones), "disconnect before listener registration must reach the first list");
event("Event 'new' on sink #9");
report([{name:headphones.name, ports:[availablePort]}]);
assert.ok(state.audioDevices.includes(headphones));
const devices = [
    {name: phantom.name, ports:[off]},
    {name: speakers.name, ports:[{availability:"availability unknown"}]},
    {name: headphones.name, ports:[off, availablePort]},
    {name:"virtual", ports:[]},
    {name:"loopback"}
];
state.readOutputPorts(devices);
assert.equal(state.outputAvailability.get(phantom.name), false);
assert.deepEqual(Array.from(state.audioDevices), [speakers, headphones], "exclude disconnected ports even when the sink survives");
state.adjustSelection(1);
assert.equal(state.selectedAudioDevice, headphones);
const nativeOnly = node("native-only", true);
nodes.values.push(nativeOnly);
state.readOutputPorts(devices.filter(sink => sink.name === speakers.name));
assert.deepEqual(Array.from(state.audioDevices), [speakers, nativeOnly], "an omitted sink may linger in PipeWire");
state.triggerSlot();
assert.equal(state.Pipewire.preferredDefaultAudioSink, speakers);
assert.match(state.deviceSummary(), /再選択/);
nodes.values.pop();
state.readOutputPorts(devices);
state.triggerSlot();
assert.equal(state.Pipewire.preferredDefaultAudioSink, speakers, "reappearing ports need a new choice");
state.clearSelectionFeedback();
state.adjustSelection(1);
probe.refresh();
probe.refresh();
report([{name:headphones.name, ports:[off]}]);
report(devices);
state.triggerSlot();
assert.equal(state.Pipewire.preferredDefaultAudioSink, speakers, "a queued replug cannot erase an observed disconnect");
assert.match(state.deviceSummary(), /再選択/);
state.clearSelectionFeedback();
state.adjustSelection(1);
probe.refresh();
probe.refresh();
state.triggerSlot();
assert.equal(state.Pipewire.preferredDefaultAudioSink, speakers, "wait for the port refresh before committing");
report(devices);
state.adjustSelection(1);
assert.equal(state.selectedAudioDevice, undefined, "ignore arrows while another report is pending");
report(devices);
state.triggerSlot();
assert.equal(state.Pipewire.preferredDefaultAudioSink, speakers, "a quick replug can yield two connected reports");
assert.match(state.deviceSummary(), /再選択/);
state.adjustSelection(1);
state.adjustSelection(1);
state.triggerSlot();
assert.equal(state.Pipewire.preferredDefaultAudioSink, headphones);
state.Pipewire.preferredDefaultAudioSink = speakers;
const lost = inventory.slice(inventory.indexOf('"subscribe"')).match(/onExited: (.*)/)[1];
for (const failure of ["offline", "timeout", "invalid"]) {
    state.clearSelectionFeedback();
    state.adjustSelection(1);
    assert.equal(state.selectedAudioDevice, headphones);
    probe.refresh();
    if (failure === "offline") vm.runInContext(lost, probe);
    else {
        probe.sinks.text = "null";
        probe.running = false;
        finish(failure === "timeout" ? 124 : 0);
    }
    assert.equal(loader.failed, true);
    loader.active = false;
    loader.item = null;
    vm.runInContext(inventory.match(/onActiveChanged: (.*)/)[1], loader);
    state.Pipewire.ready = false;
    assert.match(state.deviceSummary(), /Enter/, "show retry even when PipeWire is offline");
    state.Pipewire.ready = true;
    assert.match(state.deviceSummary(), /Enter/);
    state.triggerSlot();
    assert.equal(loader.failed, false);
    loader.active = true;
    loader.item = {get busy() { return probe.running; }};
    probe.sinks.text = JSON.stringify(devices);
    probe.running = false;
    finish(15);
    finish(0);
    vm.runInContext(lost, probe);
    assert.equal(loader.failed, false, "late exits cannot disconnect the new monitor");
    assert.equal(state.audioDevices.length, 0, "a canceled query cannot publish after retry");
    state.adjustSelection(1);
    state.triggerSlot();
    assert.equal(state.Pipewire.preferredDefaultAudioSink, speakers);
    probe.ports = loader.item;
    probe.refresh();
    report(devices);
    state.triggerSlot();
    assert.equal(state.Pipewire.preferredDefaultAudioSink, speakers, "retry never confirms the old choice");
}
state.clearSelectionFeedback();
state.adjustSelection(1);
assert.equal(state.selectedAudioDevice, headphones);
nodes.values = nodes.values.filter(n => n !== headphones && n !== phantom);
state.readOutputPorts(devices.filter(sink => sink.name === speakers.name));
assert.equal(state.selectedAudioDevice, undefined);
state.Pipewire.preferredDefaultAudioSink = null;
state.triggerSlot();
assert.equal(state.Pipewire.preferredDefaultAudioSink, null);
nodes.values.push({...headphones});
state.triggerSlot();
assert.equal(state.Pipewire.preferredDefaultAudioSink, null, "a reconnected output needs a fresh selection");
assert.match(state.deviceSummary(), /再選択/);
state.adjustSelection(1);
state.triggerSlot();
assert.equal(state.Pipewire.preferredDefaultAudioSink, speakers);
assert.equal(state.inputNode, null);
state.clearSelectionFeedback();
state.action = controls[3];
const available = nodes.values;
const pair = [17, 21].map(id => ({...node("mic-" + id, false), id, description:"USB microphone"}));
nodes.values = pair;
assert.equal(state.deviceSummary(), "  USB microphone [17]\n  USB microphone [21]");
state.adjustSelection(1);
state.adjustSelection(1);
assert.match(state.deviceSummary(), /^> USB microphone \[21\]$/m);
assert.equal(state.selectedAudioDevice, pair[1]);
nodes.values = [pair[1]];
assert.equal(state.deviceSummary(), "> USB microphone");
state.clearSelectionFeedback();
state.Pipewire.defaultAudioSource = speakers;
nodes.values = [usb];
assert.doesNotMatch(state.deviceSummary(), /^>|再選択/m);
nodes.values = [];
assert.equal(state.deviceSummary(), "音声入力なし");
nodes.values = [node("usb", false)];
state.triggerSlot();
assert.equal(state.Pipewire.preferredDefaultAudioSource, internal, "confirm requires a directional selection");
assert.doesNotMatch(state.deviceSummary(), /^>|再選択/m);
nodes.values = available;
state.Pipewire.defaultAudioSource = internal;
assert.deepEqual(Array.from(state.audioDevices), [internal,usb]);
assert.equal(state.selectedAudioDevice, null);
assert.match(state.deviceSummary(), /internal · 使用中/);
state.adjustSelection(-1);
assert.equal(state.selectedAudioDevice, usb);
assert.equal(state.Pipewire.preferredDefaultAudioSource, internal);
nodes.values = nodes.values.filter(n => n !== usb);
assert.match(state.deviceSummary(), /再選択/);
const withoutUsb = nodes.values;
nodes.values = [];
state.adjustSelection(1);
assert.match(state.deviceSummary(), /再選択/);
nodes.values = withoutUsb;
state.Pipewire.preferredDefaultAudioSource = null;
state.triggerSlot();
assert.equal(state.Pipewire.preferredDefaultAudioSource, null);
usb = node("usb", false);
nodes.values.push(usb);
state.triggerSlot();
assert.equal(state.Pipewire.preferredDefaultAudioSource, null, "a reused input name must not confirm its replacement");
assert.match(state.deviceSummary(), /再選択/);
state.adjustSelection(1);
assert.equal(state.selectedAudioDevice, internal);
state.adjustSelection(1);
state.triggerSlot();
assert.equal(state.Pipewire.preferredDefaultAudioSource, usb);
assert.equal(state.Pipewire.preferredDefaultAudioSink, speakers);
assert.match(state.deviceSummary(), /usb · 選択済み/);
state.Pipewire.defaultAudioSource = usb;
usb.ready = false;
state.action = controls[5];
state.triggerSlot();
state.action = controls[4];
assert.equal(state.audioDevices.length, 0);
state.adjustSelection(1);
assert.deepEqual(usb.audio, {volume:0.5, muted:false});
usb.ready = true;
state.adjustSelection(1);
assert.equal(usb.audio.volume, 0.55);
state.action = controls[5];
state.triggerSlot();
assert.equal(usb.audio.muted, true);
assert.deepEqual(internal.audio, {volume:0.5, muted:false});
assert.deepEqual(speakers.audio, {volume:0.5, muted:false});
state.open = false;
assert.equal(state.inputNode, null);
state.open = true;
function checkNoInputWrites(source) {
    state.Pipewire.defaultAudioSource = source;
    state.action = controls[5];
    state.triggerSlot();
    state.action = controls[4];
    state.adjustSelection(-1);
    assert.deepEqual(state.Pipewire.defaultAudioSink.audio, {volume:0.5, muted:false});
}
checkNoInputWrites(null);
checkNoInputWrites(speakers);
assert.equal(state.inputNode, null);
const duplex = {...node("headset",true), type:PwNodeType.AudioDuplex};
nodes.values.push(duplex);
state.action = controls[3];
assert.ok(state.audioDevices.includes(duplex));
state.action = controls[0];
assert.ok(state.audioDevices.includes(duplex));
state.Pipewire.defaultAudioSink = duplex;
checkNoInputWrites(duplex);
assert.match(state.deviceSummary(), /入出力共通/);
state.Pipewire.defaultAudioSink = speakers;
checkNoInputWrites(duplex);
assert.equal(state.inputNode, null);
assert.deepEqual(duplex.audio, {volume:0.5, muted:false});
state.Pipewire.defaultAudioSource = internal;
state.adjustSelection(1);
assert.equal(internal.audio.volume,0.55);
state.action = controls[1];
state.adjustSelection(-1);
assert.equal(speakers.audio.volume, 0.45);
state.action = controls[2];
state.triggerSlot();
assert.equal(speakers.audio.muted, true);

let connected = null;
const controller = { dbusPath: "/device/1", state: 0, connect() { connected = this; } };
const keyboard = { dbusPath: "/device/2", state: 0, connect() { connected = this; } };
state.action = { action: "bluetooth-device" };
state.selectedDeviceKey = "";
state.pairedDevices = [controller, keyboard];
state.bluetoothAdapter = { enabled: true, state: 1 };
state.adjustSelection(1);
assert.equal(state.selectedBluetoothDevice, keyboard);
state.pairedDevices = [controller];
state.triggerSlot();
assert.equal(connected, null);
state.adjustSelection(1);
state.triggerSlot();
assert.equal(connected, controller);

state.action = { action: "bluetooth-power", confirm: true };
state.pendingConfirmIndex = -1;
state.selectedIndex = 0;
state.triggerSlot();
assert.equal(state.bluetoothAdapter.enabled, true);
state.triggerSlot();
assert.equal(state.bluetoothAdapter.enabled, false);
assert.equal(state.pendingConfirmIndex, -1);

const networkObject = "/net/connman/iwd/0/57_psk";
const previousObject = "/net/connman/iwd/0/59_psk";
const network = {
    KnownNetwork: { type: "o", data: "/net/connman/iwd/57_psk" },
    Name: { type: "s", data: "Saved AP" },
    Connected: { type: "b", data: false },
};
const networkList = (connected, includeTarget = true) => JSON.stringify({ type: "a{oa{sa{sv}}}", data: [{
    [previousObject]: { "net.connman.iwd.Network": { ...network, Name: { type: "s", data: "Previous" },
        Connected: { type: "b", data: connected === previousObject } } },
    [networkObject]: includeTarget ? { "net.connman.iwd.Network": { ...network,
        Connected: { type: "b", data: connected === networkObject } } } : {},
    "/net/connman/iwd/0/unknown_open": { "net.connman.iwd.Network": { ...network, KnownNetwork: { type: "o", data: "/" } } },
    "/other/service/1": { "net.connman.iwd.Network": network },
}] });
const handler = source.split("id: inspect\n")[1].match(/onExited: (function\(code\) \{[^]*?\n        \})/)[1];
const exit = vm.runInContext("(" + handler + ")", context);
state.root = state;
state.open = true;
function finishWifi(text, code = 0) {
    assert.equal(state.inspect.running, true);
    state.operation = state.inspect.operation;
    state.inspect.running = false;
    state.stdout = { text };
    state.stderr = { text: "failed" };
    exit(code);
}
state.action = { action: "wifi" };
state.selectedDeviceKey = "";
state.triggerSlot();
assert.equal(state.inspect.command.at(-1), "GetManagedObjects");
finishWifi(networkList(previousObject));
assert.equal(state.wifiNetworks.length, 2);
assert.equal(state.selectedWifi, undefined);
assert.deepEqual(Array.from(state.wifiNetworks, row => row.connected), [true, false]);
state.adjustSelection(1);
state.adjustSelection(1);
state.triggerSlot();
assert.deepEqual(Array.from(state.inspect.command), ["timeout", "25s", "busctl", "--system", "call",
    "net.connman.iwd", networkObject, "net.connman.iwd.Network", "Connect"]);
finishWifi("");
assert.equal(state.inspect.command.at(-1), "GetManagedObjects");
assert.equal(state.queryKey, state.selectionKey);
finishWifi(networkList(networkObject));
assert.deepEqual(Array.from(state.wifiNetworks, row => row.connected), [false, true]);
assert.equal(state.selectedWifi.path, networkObject);
assert.equal(state.inspect.running, false);
state.triggerSlot();
finishWifi("", 1);
assert.equal(state.inspect.running, false);
assert.equal(state.result, "failed");
state.triggerSlot();
finishWifi("");
finishWifi(networkList(previousObject, false));
assert.equal(state.selectedWifi, undefined);
assert.equal(state.selectedDeviceKey, "");
state.adjustSelection(1);
state.triggerSlot();
finishWifi("");
state.selectionKey = "network:3";
state.result = "new selection";
finishWifi(networkList(networkObject));
assert.equal(state.result, "new selection");
assert.equal(state.wifiNetworks.length, 0);
state.readWifiNetworks(networkList(previousObject));
state.adjustSelection(1);
state.triggerSlot();
state.open = false;
finishWifi("");
assert.equal(state.inspect.running, false);
assert.equal(state.queryKey, "");
state.open = true;
state.readWifiNetworks("not JSON");
assert.equal(state.selectedWifi, undefined);

const keys = source.match(/Keys\.onPressed: (function\(event\) \{[\s\S]+?\n    \})/)[1];
const pressKey = vm.runInContext("(" + keys + ")", context);
state.Qt = { Key_Return: 1, Key_Enter: 2, Key_Tab: 3, Key_Backtab: 4,
    Key_K: 5, Key_J: 6, Key_H: 7, Key_L: 8, Key_R: 9, Key_PageUp: 10, Key_PageDown: 11,
    NoModifier: 0, ShiftModifier: 1, KeypadModifier: 2 };
const spawn = [];
state.adapter = { spawnCommand(command) { spawn.push(command); } };
state.closeRequested = () => {};
state.work = { contentY: 80 };
const reloadWifi = () => pressKey({ key: state.Qt.Key_R, modifiers: 0, isAutoRepeat: false });
for (const [response, code] of [["", 124], ["not JSON", 0], ['{"type":"a{oa{sa{sv}}}","data":[[]]}', 0]]) {
    state.readWifiNetworks(networkList(previousObject));
    state.adjustSelection(1);
    state.adjustSelection(1);
    state.triggerSlot();
    finishWifi("");
    assert.equal(state.inspect.command.at(-1), "GetManagedObjects");
    finishWifi(response, code);
    assert.match(state.result, /接続完了.*一覧.*失敗.*R/);
    assert.equal(state.wifiNetworks.length, 0);
    assert.equal(state.selectedDeviceKey, "");
    reloadWifi();
    assert.equal(state.inspect.command.at(-1), "GetManagedObjects");
    finishWifi(networkList(networkObject));
    assert.deepEqual(Array.from(state.wifiNetworks, row => row.connected), [false, true]);
    assert.doesNotMatch(state.result, /失敗/);
}
reloadWifi();
finishWifi("", 1);
assert.equal(state.result, "failed");
state.theme = { networkManager: true };
const nmList = active => [
    "Wired connection 1:0ea8092a-adaa-3a82-8348-58feba0b6939:802-3-ethernet:yes",
    "Cafe\\: 5G:0b6f2e7a-1111-2222-3333-444455556666:802-11-wireless:" + (active ? "yes" : "no"),
    "Home:9a8b7c6d-aaaa-bbbb-cccc-ddddeeeeffff:802-11-wireless:no", ""].join("\n");
reloadWifi();
assert.deepEqual(Array.from(state.inspect.command), ["timeout", "4s", "nmcli", "-t", "-e", "yes",
    "-f", "NAME,UUID,TYPE,ACTIVE", "connection", "show"]);
finishWifi(nmList(false));
assert.deepEqual(Array.from(state.wifiNetworks, row => row.name), ["Cafe: 5G", "Home"]);
state.adjustSelection(1);
state.triggerSlot();
assert.deepEqual(Array.from(state.inspect.command), ["timeout", "25s", "nmcli", "connection", "up", "uuid",
    "0b6f2e7a-1111-2222-3333-444455556666"]);
finishWifi("");
assert.equal(state.inspect.command.at(-1), "show");
finishWifi(nmList(true));
assert.deepEqual(Array.from(state.wifiNetworks, row => row.connected), [true, false]);
state.theme = {};
for (const command of [["systemctl", "reboot"], ["systemctl", "poweroff"]]) {
    state.action = { confirm: true, command };
    const press = (key, isAutoRepeat = false) => pressKey({ key, isAutoRepeat, modifiers: 0 });
    press(state.Qt.Key_Return);
    assert.equal(state.pendingConfirmIndex, 0);
    press(state.Qt.Key_Return, true);
    press(state.Qt.Key_L, true);
    assert.ok(!spawn.includes(command));
    press(state.Qt.Key_H);
    assert.equal(state.pendingConfirmIndex, -1);
    press(state.Qt.Key_L);
    press(state.Qt.Key_Return);
    assert.equal(spawn.at(-1), command);
}
"""],
            input=qml_source(ROOT / "config/quickshell/PauseMenu.qml"),
            text=True,
            capture_output=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()
