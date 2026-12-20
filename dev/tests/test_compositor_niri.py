import json
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from qml_text import qml_source

ROOT = Path(__file__).resolve().parents[2]

ADAPTER_PROPERTIES = (
    "compositorName",
    "activeWorkspace",
    "focusedOutput",
    "workspaceSnapshotReady",
    "overviewOpen",
    "workspaces",
    "focusedWindowTitle",
    "windows",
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
    def test_focused_window_uses_the_world_pill_gold_on_every_edge(self):
        bar = (ROOT / "config/quickshell/WorkspaceBar.qml").read_text()
        world = bar.split("id: worldTriggerHover", 1)[0].rsplit("Plate {", 1)[1]
        self.assertIn("border.color: root.theme.accentMutedGold", world)
        config = (ROOT / "config/niri/default.nix").read_text()
        ring = config.split("focus-ring {", 1)[1].split("\n      }", 1)[0]
        settings = [line.strip() for line in ring.splitlines()]
        self.assertIn('active-color "${khPalette.accentMutedGold}"', settings)
        self.assertIn('inactive-color "${khPalette.border}"', settings)
        self.assertNotIn("active-gradient", ring)

    def test_sharing_requires_an_explicit_choice_in_the_keyboard_picker(self):
        config = (ROOT / "config/niri/default.nix").read_text()
        portal = config.split('"xdg-desktop-portal-wlr/config".text = ', 1)
        self.assertEqual(len(portal), 2, "the default monitor picker only accepts pointer input")
        section = portal[1].split("'';")[0]
        self.assertIn("[screencast]", section)
        self.assertIn("chooser_type=dmenu", section)
        self.assertIn("chooser_cmd=${lib.getExe pkgs.fuzzel} --dmenu --config=", section)
        self.assertNotIn("output_name=", section)
        picker = config.split('"xdg-desktop-portal-wlr/picker.ini".text = ', 1)[1].split("'';")[0]
        for setting in ("auto-select=no", "keyboard-focus=exclusive", "layer=overlay",
                        "namespace=workstation-share", "icons-enabled=no"):
            self.assertIn(setting, picker.split())
        self.assertNotIn("auto-select=yes", picker)

    def test_activation_seeds_the_optional_layout_without_overwriting_it(self) -> None:
        config = (ROOT / "config/niri/default.nix").read_text("utf-8")
        self.assertIn('home.activation.niriLayout = lib.hm.dag.entryAfter [ "linkGeneration" ]', config)
        self.assertIn('outputLayout = config.xdg.configHome + "/niri/outputs.kdl";', config)
        line = next(line.strip() for line in config.splitlines() if "run ${pkgs.coreutils}/bin/cp" in line)
        self.assertTrue(line.endswith(" /dev/null ${lib.escapeShellArg outputLayout}"))
        if sys.platform != "linux":
            self.skipTest("needs the GNU cp from the installed desktop")
        options = shlex.split(line.split(" /dev/null ", 1)[0])[2:]
        with tempfile.TemporaryDirectory() as folder:
            layout = Path(folder) / "external monitor.kdl"
            command = ["cp", *options, "/dev/null", str(layout)]
            subprocess.run(command, check=True)
            self.assertEqual(layout.read_bytes(), b"")
            custom = 'output "DP-1" { scale 1.25; }\n'
            layout.write_text(custom)
            subprocess.run(command, check=True)
            self.assertEqual(layout.read_text(), custom)
            link = Path(folder) / "outputs.kdl"
            link.symlink_to(layout)
            subprocess.run([*command[:-1], str(link)], check=True)
            self.assertTrue(link.is_symlink())
            self.assertEqual(layout.read_text(), custom)

    def test_touchpad_allows_taps_with_and_without_an_external_mouse(self) -> None:
        config = (ROOT / "config/niri/default.nix").read_text("utf-8")
        devices = config.split("    input {", 1)[1].split("\n    }", 1)[0]
        touchpad = re.search(r"\btouchpad\s*\{([^}]*)\}", devices)
        options = re.findall(r"[a-z-]+", touchpad[1]) if touchpad else []
        self.assertIn("tap", options)
        self.assertNotIn("off", options)
        self.assertNotIn("disabled-on-external-mouse", options)

    def test_keyboard_crop_resize_and_media_keys(self) -> None:
        config = (ROOT / "config/niri/default.nix").read_text()
        for modifier, action in [("", "set-column-width"), ("Shift+", "set-window-height")]:
            for key, step in (("Minus", "-10%"), ("Equal", "+10%")):
                self.assertIn(f'Mod+Ctrl+{modifier}{key} repeat=false {{ {action} "{step}"; }}', config)
        for function, keys in [
            ("toggle", ("XF86AudioPlay", "Mod+Alt+P")),
            ("previous", ("XF86AudioPrev", "Mod+Alt+bracketleft")),
            ("next", ("XF86AudioNext", "Mod+Alt+bracketright")),
        ]:
            for key in keys:
                self.assertIn(f'{key} repeat=false {{ spawn "quickshell" "ipc" "call" "workspaceStatus" "media" "{function}"; }}', config)

    def test_local_lock_and_keyboard_control_remain_reachable(self) -> None:
        config = (ROOT / "config/niri/default.nix").read_text("utf-8")
        bindings = config.split("    binds {\n", 1)[1].split("\n    }", 1)[0]
        lock = [line.strip() for line in bindings.splitlines() if "allow-inhibiting=false" in line]
        self.assertEqual(lock, ['Mod+Alt+L allow-inhibiting=false repeat=false { spawn-sh "${lockSession}"; }'])
        self.assertIn("Mod+Shift+Escape repeat=false { toggle-keyboard-shortcuts-inhibit; }", bindings)
        menu = qml_source(ROOT / "config/quickshell/PauseMenu.qml")
        self.assertIn('["Mod+Shift+Esc", "キー入力先を切替"]', menu)

    def test_keep_awake_gates_only_the_idle_timeout(self) -> None:
        config = (ROOT / "config/niri/default.nix").read_text("utf-8")
        self.assertIn('Mod+Alt+C repeat=false { spawn "${lib.getExe keepAwake}"; }', config)
        self.assertIn('["Mod+Alt+C", "起動維持切替"]', qml_source(ROOT / "config/quickshell/PauseMenu.qml"))
        awake = config.split("systemd.user.services.workstation-awake = {", 1)[1].split("\n  };", 1)[0]
        self.assertNotIn("Conflicts", awake)
        self.assertNotIn("WantedBy", awake)
        self.assertIn('PartOf = [ "graphical-session.target" ];', awake)
        self.assertIn('Requisite = [ "graphical-session.target" ];', awake)
        self.assertIn('Type = "oneshot";', awake)
        self.assertIn("RemainAfterExit = true;", awake)
        self.assertNotIn("swayidle", awake)
        idle = config.split("services.swayidle = {", 1)[1].split("\n  };", 1)[0]
        self.assertIn("timeout = 300;", idle)
        self.assertIn("before-sleep = lockSession;", idle)
        self.assertIn("lock = lockSession;", idle)
        command = re.search(r'command = "([^"]+)";', idle)[1]
        command = command.replace("${pkgs.systemd}/bin/systemctl", "probe").replace("${lockSession}", "echo lock")
        for status, expected in [(0, ""), (3, "lock"), (1, "lock")]:
            probe = 'probe() { test "$*" = "--user is-active --quiet workstation-awake.service" || exit 99; return %d; }\n'
            result = subprocess.run(["sh", "-c", probe % status + command], check=True, capture_output=True, text=True)
            self.assertEqual(result.stdout.strip(), expected)

    def test_keep_awake_reports_only_successful_changes(self) -> None:
        config = (ROOT / "config/niri/default.nix").read_text("utf-8")
        toggle = config.split('keepAwake = pkgs.writeShellScriptBin "workstation-keep-awake"', 1)[1].split("''", 1)[1].split("\n  '';", 1)[0]
        toggle = toggle.replace('${pkgs.systemd}/bin/systemctl', 'check_unit')
        toggle = toggle.replace('${lib.getExe pkgs.libnotify}', 'echo')
        toggle = re.sub(r'\$\{lib.escapeShellArg \(say (".*?")\)\}', r'\1', toggle)
        mock = """
check_unit() {
    case "$*" in
        "--user is-active --quiet workstation-awake.service") return "$status" ;;
        "--user start workstation-awake.service") echo start; return "$change" ;;
        "--user stop workstation-awake.service") echo stop; return "$change" ;;
        *) exit 99 ;;
    esac
}
"""
        for state, action in [(0, "stop"), (3, "start")]:
            for change in (0, 1):
                result = subprocess.run(["bash", "-c", f"status={state}; change={change}\n" + mock + toggle],
                                        capture_output=True, text=True)
                self.assertEqual(result.returncode, change, result.stderr)
                self.assertEqual(result.stdout.splitlines()[0], action)
                self.assertEqual("--app-name=Workstation" in result.stdout, change == 0)

    def test_screenshots_have_letter_keys_for_keyboards_without_print(self) -> None:
        config = (ROOT / "config/niri/default.nix").read_text("utf-8")
        for keys, action in (("Shift", "screenshot"), ("Ctrl", "screenshot-screen"), ("Alt", "screenshot-window")):
            self.assertIn(f"Mod+{keys}+S repeat=false {{ {action}; }}", config)
        menu = qml_source(ROOT / "config/quickshell/PauseMenu.qml")
        self.assertIn('["Ctrl+Print · Mod+Ctrl+S", "全画面"]', menu)

    def test_screen_recording_toggles_saves_and_reports_status(self) -> None:
        config = (ROOT / "config/niri/default.nix").read_text("utf-8")
        self.assertIn('Mod+Alt+R repeat=false { spawn "${lib.getExe screenRecord}"; }', config)
        self.assertIn('Mod+Alt+Shift+R repeat=false { spawn "${lib.getExe screenRecord}" "region"; }', config)
        script = config.split('screenRecord = pkgs.writeShellScriptBin "screen-record"', 1)[1].split("\n  '';", 1)[0]
        for token in ("status) recording; exit ;;", 'kill -INT "$(cat "$pidfile")"', '--audio --audio-device "$sink.monitor"',
                      '$HOME/Videos/Recordings', "${lib.getExe pkgs.wl-screenrec}", "${lib.getExe pkgs.slurp}"):
            self.assertIn(token, script)
        menu = qml_source(ROOT / "config/quickshell/PauseMenu.qml")
        self.assertIn('["Mod+Alt+R", "画面録画の開始・停止"]', menu)
        base = (ROOT / "modules/system/base.nix").read_text("utf-8")
        self.assertIn("hardware.graphics.extraPackages = lib.mkIf config.workstation.intelMedia.enable [ pkgs.intel-media-driver ];", base)

    def test_microphone_keys_use_the_same_capture_only_action(self) -> None:
        config = (ROOT / "config/niri/default.nix").read_text("utf-8")
        for key in ("XF86AudioMicMute allow-when-locked=true", "Mod+Alt+M"):
            self.assertIn(key + " repeat=false { spawn ${micMute}; }", config)
        self.assertNotIn("@DEFAULT_AUDIO_SOURCE@", config)
        self.assertIn('"${pkgs.wireplumber}/bin/wpexec" "${./mic-mute.lua}"', config)

    def test_one_press_actions_do_not_repeat(self) -> None:
        config = (ROOT / "config/niri/default.nix").read_text("utf-8")
        block = config.split("    binds {\n", 1)[1].split("\n    }", 1)[0]
        for line in filter(str.strip, block.splitlines()):
            binding, action = line.split(" { ", 1)
            name = action.split(";", 1)[0].split()[0]
            if name in {"spawn", "spawn-sh"}:
                repeat = '"set-volume"' in action or '"--class=backlight"' in action
            else:
                repeat = name.startswith(("focus-", "move-"))
            with self.subTest(chord=binding.split()[0]):
                self.assertEqual("repeat=false" in binding.split(), not repeat)

    def test_every_shell_command_has_a_key_or_a_documented_route(self) -> None:
        reached_without_a_key = {
            ("workstationConfig", "stamp"): "Home Manager checks the new shell is ready",
            ("workstationConfig", "reload"): "Home Manager refreshes changed configuration links",
            ("commandMenu", "searchReady"): "read-only focus check for scripted launcher input",
            ("worldTravel", "banner"): "shown automatically on every world switch",
            ("lockOn", "focus"): "Command Menu 窓 → 対象へ",
            ("situation", "push"): "scripting entry point that takes arguments",
            ("motion", "toggle"): "Pause → Reduced Motion",
            ("driveForm", "setForm"): "Super+D, then 1 to 4",
            ("language", "set"): "workstation-language and Pause → Display → Language",
        }
        niri = (ROOT / "config/niri/default.nix").read_text("utf-8")
        bound = set(re.findall(r'"ipc" "call" "(\w+)" "(\w+)"', niri))
        exposed = set()
        for qml in (ROOT / "config/quickshell").glob("*.qml"):
            text = qml_source(qml)
            for match in re.finditer(r"IpcHandler\s*\{", text):
                depth, end = 1, match.end()
                while depth:
                    depth += {"{": 1, "}": -1}.get(text[end], 0)
                    end += 1
                body = text[match.end():end]
                target = re.search(r'target:\s*"(\w+)"', body)[1]
                exposed.update((target, name) for name in re.findall(r"\bfunction\s+(\w+)\s*\(", body))
        self.assertEqual(exposed - bound, set(reached_without_a_key))

    def test_columns_floating_windows_and_keepassxc_have_keys(self) -> None:
        config = (ROOT / "config/niri/default.nix").read_text("utf-8")
        for number in range(1, 10):
            self.assertIn(f"Mod+Shift+{number} {{ move-column-to-workspace {number}; }}", config)
        for binding in (
            "Mod+C repeat=false { center-column; }",
            "Mod+V repeat=false { toggle-window-floating; }",
            "Mod+Shift+V repeat=false { switch-focus-between-floating-and-tiling; }",
            "Mod+Home { focus-column-first; }",
            "Mod+End { focus-column-last; }",
            'Mod+Alt+K repeat=false { spawn "keepassxc"; }',
        ):
            self.assertIn(binding, config)
        menu = qml_source(ROOT / "config/quickshell/PauseMenu.qml")
        guide = (ROOT / "docs/guides/keyboard.md").read_text("utf-8")
        for menu_key, guide_key in (
            ("Mod+Shift+1..9", "`Super+Shift+1` through `Super+Shift+9`"),
            ("Mod+C", "`Super+C`"),
            ("Mod+V", "`Super+V`"),
            ("Mod+Shift+V", "`Super+Shift+V`"),
            ("Mod+Home / End", "`Super+Home` / `Super+End`"),
            ("Mod+Alt+K", "`Super+Alt+K`"),
        ):
            self.assertIn(f'["{menu_key}", ', menu)
            self.assertIn(f"| {guide_key} |", guide)

    def test_configured_key_chords_are_unique_regardless_of_modifier_order(self) -> None:
        config = (ROOT / "config/niri/default.nix").read_text("utf-8")
        self.assertIn('mod-key-nested "Super"', config)
        block = config.split("    binds {\n", 1)[1].split("\n    }", 1)[0]
        chords = []
        for line in block.splitlines():
            if not line.strip():
                continue
            chord = line.split()[0]
            pieces = chord.casefold().split("+")
            chords.append((tuple(sorted(pieces[:-1])), pieces[-1]))
        self.assertEqual(len(chords), len(set(chords)), "Niri key chords must be unique")

    def test_lock_screen_uses_swaylock_effects_and_kh_backdrop(self) -> None:
        config = (ROOT / "config/niri/default.nix").read_text("utf-8")
        self.assertIn("lock-backdrop.nix", config)
        self.assertIn("package = pkgs.swaylock-effects.overrideAttrs", config)
        self.assertIn("wl_pointer_set_cursor(wl_pointer, serial, glove, image->hotspot_x, image->hotspot_y);", config)
        self.assertIn('"XCURSOR_THEME=${config.home.pointerCursor.name}"', config)
        self.assertIn("clock = true;", config)
        self.assertIn('datestr = "%Y.%m.%d";', config)
        self.assertIn('"indicator-radius" = 116;', config)
        for key in ("timestr", "datestr"):
            line = next(line for line in config.splitlines() if f"{key} =" in line)
            self.assertTrue(line.isascii(), f"{key} must stay ASCII for KHData in Cairo")
        backdrop = (ROOT / "theme/kingdom-hearts/lock-backdrop.nix").read_text("utf-8")
        for token in ("KHTitle.otf", "KHData.otf", "DatascapeJP.ttf", "KH%20ReCoded%20Logo.png", "Keyblade.png", "画面施錠", "LOCKED"):
            self.assertIn(token, backdrop)

    def test_window_identity_and_queued_action_follow_live_snapshots(self) -> None:
        source = ROOT / "config/niri/Adapter.qml"
        result = subprocess.run(
            ["node", "-e", r"""
const assert = require("node:assert/strict");
const vm = require("node:vm");
const [source, model] = JSON.parse(require("node:fs").readFileSync(0, "utf8"));
const state = {
    windows: [], workspaces: [], lockOnTargetId: "", _focusedWindowId: "",
    commandMenuOpen: false, _commandMenuWindowId: "",
    _actionQueue: [], _actionPending: false, _stream: {connected: true},
    _commands: {connected: true, requests: [], write(request) {
        this.request = request;
        this.requests.push(request);
    }, flush() {}},
    _reconnectTimer: {restart() {}}, _windowsReady: false, _workspacesReady: false,
};
state.root = state;
Object.defineProperty(state, "lockOnTarget", {
    get: () => state.windows.find(window => window.id === state.lockOnTargetId),
});
const context = vm.createContext(state);
function loadFunctions(qml, target, names) {
    for (const name of names) {
        const start = qml.indexOf("    function " + name + "(");
        const end = qml.indexOf("\n    }", start) + 6;
        assert.ok(start >= 0 && end > start, name);
        vm.runInContext(qml.slice(start, end), target);
    }
}
loadFunctions(source, context, ["_parseEvent", "_hasWindow", "_activateWorkspace", "activeWorkspaceOn",
    "workspaceOn", "_settleAction", "_dropCommands", "_disconnect", "_drainQueue", "_exec",
    "focusWindow", "focusWorkspace", "_focusWorkspaceId", "focusWorkspaceOn", "focusWorkspaceNamed", "spawnCommand", "moveTarget",
    "toggleCommandMenu", "toggleTarget", "cycleTarget", "focusTarget"]);
function parser(anchor) {
    const start = source.indexOf("function(line) {", source.indexOf(anchor));
    const end = source.indexOf("\n        }\n    }", start);
    return vm.runInContext("(" + source.slice(start, end).trimEnd() + ")", context);
}
const onRead = parser("property var _stream:");
onRead('{"OverviewOpenedOrClosed":{"is_open":true}}');
assert.equal(state.overviewOpen, true);
onRead('{"OverviewOpenedOrClosed":{"is_open":false}}');
assert.equal(state.overviewOpen, false);
const commandReply = parser("property var _commands:");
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
onRead('{"WindowFocusChanged":{"id":' + ids[1] + '}}');
state.toggleCommandMenu();
onRead('{"WindowFocusChanged":{"id":null}}');
assert.equal(state.cycleTarget(1), true, "the active menu can advance from the window that opened it");
assert.equal(state.lockOnTargetId, ids[2]);
assert.equal(state._commands.request, '{"Action":{"FocusWindow":{"id":' + ids[2] + '}}}\n');
state.toggleCommandMenu();
state.toggleTarget();
assert.equal(state.cycleTarget(1), false, "the menu origin is discarded after closing");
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
state.workspaces = [{id: "18446744073709551614", name: "focus", idx: 1, output: "eDP-1"}];
assert.equal(state.focusWorkspaceNamed("focus"), true);
state.workspaces = [{id: "18446744073709551614", name: "focus", idx: 2, output: "DP-1"}];
state._actionPending = null;
state._drainQueue();
assert.equal(state._commands.request, '{"Action":{"FocusWorkspace":{"reference":{"Id":18446744073709551614}}}}\n');
assert.equal(state.focusWorkspaceNamed("focus"), true);
state.workspaces = [{id: "35", name: "focus", idx: 2, output: "DP-1"}];
const priorRequest = state._commands.request;
state._actionPending = null;
state._drainQueue();
assert.equal(state._commands.request, priorRequest, "a new workspace with the same name is not the selected workspace");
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
onRead('{"OverviewOpenedOrClosed":{"is_open":true}}');
state._disconnect();
assert.equal(state.overviewOpen, false);
assert.equal(state.lockOnTargetId, "", "disconnect releases the lock");
assert.equal(state.windows.length, 0);
assert.equal(state.activeWorkspaceOn("eDP-1"), 0);
assert.equal(state._actionQueue.length, 0);
assert.equal(state._commands.connected, false);
assert.equal(state._actionPending, null);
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

Object.defineProperties(state, {
    focusedWorkspace: {get: () => state.workspaces.find(workspace => workspace.is_focused)},
    gatherReady: {get: () => state._stream.connected && state._windowsReady && state._workspacesReady
        && /^\d+$/.test(state.focusedWorkspace?.id ?? "")},
});
const picker = {
    adapter: state, open: true, selectedIds: [], phase: "selecting",
    destination: null, feedback: "", _batch: null, _report: null, _deadline: {stop() {}, restart() {}},
};
picker.root = picker;
Object.defineProperties(picker, {
    ready: {get: () => state.gatherReady},
    windows: {get: () => state.windows},
    workspaces: {get: () => state.workspaces},
});
loadFunctions(model, vm.createContext(picker), ["availabilityChanged", "reset", "dismiss", "reconcile",
    "checkWorkspace", "placed", "reportPlacement", "interrupt", "mark", "advance", "progress"]);
function event(line) {
    const {ready, windows, workspaces} = picker;
    onRead(line);
    if (picker.ready !== ready) picker.availabilityChanged();
    if (picker.destination && picker.workspaces !== workspaces) picker.checkWorkspace();
    if (picker.windows !== windows) picker.reconcile();
}
const destination = "18446744073709551614";
const remote = "9223372036854775810";
const snapshot = '{"WorkspacesChanged":{"workspaces":[{"id":' + destination
    + ',"idx":1,"name":"Code","output":"eDP-1","is_active":true,"is_focused":true},{"id":' + remote
    + ',"idx":2,"name":"Web","output":"eDP-1","is_active":false,"is_focused":false}]}}';
function windowsSnapshot() {
    const rows = ids.map((id, index) => '{"id":' + id + ',"title":"Window ' + index
        + '","app_id":"foot","workspace_id":' + remote + ',"is_focused":false,"is_floating":false}');
    event('{"WindowsChanged":{"windows":[' + rows.join(",") + ']}}');
}
const requests = state._commands.requests;
const action = id => '{"Action":{"MoveWindowToWorkspace":{"window_id":' + id
    + ',"reference":{"Id":' + destination + '},"focus":false}}}\n';
requests.length = 0;
picker.availabilityChanged();
assert.equal(picker.feedback, "unavailable");
state._stream.connected = true;
state._commands.connected = true;
windowsSnapshot();
picker.mark(ids[0]);
assert.equal(picker.selectedIds.length, 0, "wait for both initial snapshots");
event(snapshot);
assert.equal(picker.feedback, "");
picker.mark(ids[0]);
picker.mark(ids[0]);
assert.equal(picker.selectedIds.length, 0, "Space toggles a mark");
picker.mark(ids[0]);
picker.advance();
assert.equal(picker.feedback, "minimum");
assert.equal(requests.length, 0);
picker.mark(ids[1]);
picker.advance();
assert.equal(picker.phase, "confirming");
assert.equal(picker.destination.id, destination);
assert.equal(requests.length, 0, "first Enter never dispatches");
picker.dismiss();
assert.equal(picker.open, false);
assert.equal(picker.selectedIds.length, 0, "Esc forgets the confirmed choices");
assert.equal(requests.length, 0);
picker.open = true;
picker.mark(ids[0]);
picker.mark(ids[1]);
picker.advance();
event('{"WindowClosed":{"id":' + ids[1] + '}}');
assert.equal(picker.feedback, "lost");
assert.equal(picker.phase, "selecting");
assert.deepEqual(Array.from(picker.selectedIds), [ids[0]]);
picker.mark(ids[1]);
assert.deepEqual(Array.from(picker.selectedIds), [ids[0]], "cannot mark a disappeared window");
picker.advance();
assert.equal(requests.length, 0);
windowsSnapshot();
picker.mark(ids[1]);
picker.advance();
event('{"WorkspaceActivated":{"id":' + remote + ',"focused":true}}');
assert.equal(picker.feedback, "workspace");
assert.equal(picker.phase, "selecting");
assert.equal(requests.length, 0, "destination must be reconfirmed after switching workspaces");
event(snapshot);
picker.advance();
picker.advance();
assert.deepEqual(requests, [action(ids[0])], "send one move and wait for its acknowledgement");
commandReply('{"Ok":"Handled"}');
assert.deepEqual(requests, [action(ids[0])], "Handled does not prove that the window arrived");
event('{"WindowOpenedOrChanged":{"window":{"id":' + ids[0] + ',"workspace_id":' + destination + '}}}');
assert.deepEqual(requests, [action(ids[0]), action(ids[1])], "keep exact high IDs and avoid taking focus");
event('{"WindowOpenedOrChanged":{"window":{"id":' + ids[1] + ',"workspace_id":' + destination + '}}}');
assert.equal(picker.open, true, "an early placement event still needs the matching reply");
commandReply('{"Ok":"Handled"}');
assert.equal(picker.open, false);
assert.equal(picker.selectedIds.length, 0);

requests.length = 0;
windowsSnapshot();
picker.open = true;
picker.mark(ids[0]);
picker.mark(ids[1]);
picker.advance();
picker.advance();
event('{"WindowClosed":{"id":' + ids[1] + '}}');
commandReply('{"Ok":"Handled"}');
assert.deepEqual(requests, [action(ids[0])], "a close during execution removes the queued target");
assert.equal(picker.feedback, "lost");
assert.equal(picker.phase, "selecting");
windowsSnapshot();
assert.deepEqual(Array.from(picker.selectedIds), [ids[0]], "a reused window ID must not revive a closed target");
picker.mark(ids[1]);
picker.advance();
picker.advance();
commandReply('{"Err":"test compositor rejection"}');
assert.equal(picker.feedback, "failed");
assert.equal(picker.phase, "selecting");
assert.deepEqual(requests, [action(ids[0]), action(ids[0])], "an IPC error stops the remaining actions");

requests.length = 0;
picker.advance();
picker.advance();
commandReply("malformed");
assert.equal(picker.feedback, "failed");
assert.equal(state._actionPending, null);
assert.equal(state.moveTarget(ids[0], {id: "bad"}, () => true, () => {}), false);
assert.deepEqual(requests, [action(ids[0])]);

requests.length = 0;
state.spawnCommand(["foot"]);
picker.advance();
picker.advance();
picker.dismiss();
picker.open = true;
commandReply('{"Ok":"Handled"}');
assert.equal(requests.length, 1, "cancel while waiting for a previous command, even after reopening");
picker.mark(ids[0]);
picker.mark(ids[1]);
picker.advance();
picker.advance();
state._stream.connected = false;
picker.availabilityChanged();
state._disconnect();
assert.equal(picker.feedback, "unavailable");
assert.equal(picker.selectedIds.length, 0);
state._commands.connected = true;
state._stream.connected = true;
event(snapshot);
windowsSnapshot();
assert.equal(picker.phase, "selecting");
assert.equal(picker.selectedIds.length, 0, "new snapshots cannot revive stale selections");
assert.deepEqual(requests.slice(1), [action(ids[0])], "disconnect stops the rest of the batch");

requests.length = 0;
state.spawnCommand(["foot"]);
picker.mark(ids[0]);
picker.mark(ids[1]);
picker.advance();
picker.advance();
state.focusWorkspace(2);
event('{"WindowOpenedOrChanged":{"window":{"id":' + ids[0] + ',"workspace_id":' + destination + '}}}');
commandReply('{"Ok":"Handled"}');
assert.equal(requests.length, 2, "a queued move invalidated by external placement cannot overlap a focus request");
assert.match(state._actionPending.action, /FocusWorkspace/);
assert.equal(picker.phase, "selecting", "a skipped request does not have a reply");
assert.equal(picker.open, true);
assert.deepEqual(Array.from(picker.selectedIds), [ids[1]]);
commandReply('{"Ok":"Handled"}');
assert.equal(requests.length, 2);

requests.length = 0;
state.spawnCommand(["first"]);
state._exec("{}", () => false, () => state.spawnCommand(["last"]));
state.spawnCommand(["middle"]);
commandReply('{"Ok":"Handled"}');
assert.equal(requests.length, 2, "a synchronous callback cannot overwrite a pending request");
assert.match(state._actionPending.action, /middle/);
commandReply('{"Ok":"Handled"}');
assert.equal(requests.length, 3);
assert.match(state._actionPending.action, /last/);
commandReply('{"Ok":"Handled"}');
assert.equal(state._actionPending, null);
"""],
            input=json.dumps([source.read_text("utf-8"), qml_source(ROOT / "config/quickshell/TargetModel.qml")]),
            text=True,
            capture_output=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_lock_on_keys_reach_the_shell_handler(self) -> None:
        niri = (ROOT / "config/niri/default.nix").read_text("utf-8")
        shell = qml_source(ROOT / "config/quickshell/shell.qml")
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
        src = qml_source(ROOT / "config/niri/Adapter.qml")
        self.assertIn('compositorName: "niri"', src)
        for prop in ADAPTER_PROPERTIES:
            self.assertRegex(src, rf"\bproperty\s+\S+\s+{prop}:")
        for method in ADAPTER_METHODS:
            self.assertRegex(src, rf"\bfunction\s+{method}\s*\(")
        for token in ("WindowOpenedOrChanged", "WindowClosed", "_actionQueue", "_reconnectTimer"):
            self.assertIn(token, src)
        self.assertIsNone(re.search(r"#[0-9a-fA-F]{6}\b", src))

        niri_src = (ROOT / "config/niri/default.nix").read_text("utf-8")
        for token in (
            "lxqt-policykit",
            "include optional=true ${builtins.toJSON outputLayout}",
            "QT_QPA_PLATFORMTHEME=generic",
            'spawn-at-startup "env" "QT_QPA_PLATFORMTHEME=generic" "quickshell"',
            "Mod+R",
            "Mod+Shift+R",
            "Mod+Shift+N",
            "Mod+Shift+F",
        ):
            self.assertIn(token, niri_src)
        self.assertNotIn("services.polkit-gnome.enable = true", niri_src)

    def test_hotplug_and_last_output_disconnect_guard_orphaned_workspaces(self) -> None:
        source = (ROOT / "config/niri/Adapter.qml").read_text("utf-8")
        result = subprocess.run(
            ["node", "-e", r"""
const assert = require("node:assert/strict");
const vm = require("node:vm");
const source = require("node:fs").readFileSync(0, "utf8");
const state = {
    windows: [], workspaces: [], lockOnTargetId: "", _focusedWindowId: "",
    commandMenuOpen: false, _commandMenuWindowId: "", overviewOpen: false,
    _actionQueue: [], _actionPending: null, _stream: {connected: true},
    _commands: {connected: true, requests: [], write(request) {
        this.request = request;
        this.requests.push(request);
    }, flush() {}},
    _reconnectTimer: {restart() {}}, _windowsReady: true, _workspacesReady: true,
};
state.root = state;
const context = vm.createContext(state);
for (const name of [
    "_parseEvent", "_hasWindow", "_activateWorkspace", "activeWorkspaceOn",
    "workspaceOn", "_settleAction", "_dropCommands", "_disconnect",
    "_drainQueue", "_exec", "focusWorkspaceOn", "focusWorkspaceNamed", "_focusWorkspaceId",
]) {
    const start = source.indexOf("    function " + name + "(");
    const end = source.indexOf("\n    }", start) + 6;
    assert.ok(start >= 0 && end > start, name);
    vm.runInContext(source.slice(start, end), context);
}
for (const prop of ["focusedWorkspace", "activeWorkspace", "focusedOutput", "gatherReady"]) {
    const match = source.match(new RegExp("readonly property (?:var|int|string|bool) " + prop + ":([\\s\\S]*?)\\n    (?:readonly )?property "));
    assert.ok(match, prop);
    Object.defineProperty(state, prop, {get: () => vm.runInContext(match[1], context)});
}
const onRead = (() => {
    const start = source.indexOf("function(line) {", source.indexOf("property var _stream:"));
    const end = source.indexOf("\n        }\n    }", start);
    return vm.runInContext("(" + source.slice(start, end).trimEnd() + ")", context);
})();

onRead(JSON.stringify({WorkspacesChanged: {workspaces: [
    {id: 1, idx: 1, name: "engineering", output: "eDP-1", is_active: true, is_focused: true},
    {id: 2, idx: 1, name: "research", output: "DP-3", is_active: true, is_focused: false},
    {id: 3, idx: 1, name: "focus", output: "HDMI-A-1", is_active: true, is_focused: false},
]}}));
assert.equal(state.focusedOutput, "eDP-1");
assert.equal(state.activeWorkspaceOn("eDP-1"), 1);
assert.equal(state.gatherReady, true);

state._actionPending = {};
state._commands.requests.length = 0;
assert.equal(state.focusWorkspaceOn("eDP-1", 1), true);
assert.equal(state._actionQueue.length, 1);
assert.equal(state._commands.requests.length, 0);
onRead(JSON.stringify({WorkspacesChanged: {workspaces: [
    {id: 1, idx: 2, name: "engineering", output: "DP-3", is_active: false, is_focused: false},
    {id: 2, idx: 1, name: "research", output: "DP-3", is_active: true, is_focused: true},
    {id: 3, idx: 1, name: "focus", output: "HDMI-A-1", is_active: true, is_focused: false},
]}}));
state._actionPending = null;
state._drainQueue();
assert.equal(state._commands.requests.length, 0);
assert.equal(state._actionQueue.length, 0);
assert.equal(state.focusWorkspaceOn("eDP-1", 1), false);
assert.equal(state.activeWorkspaceOn("eDP-1"), 0);
assert.equal(state.focusedOutput, "DP-3");

state._actionPending = {};
state._commands.requests.length = 0;
assert.equal(state.focusWorkspaceNamed("engineering"), true);
assert.equal(state._actionQueue.length, 1);
assert.equal(state._commands.requests.length, 0);
onRead(JSON.stringify({WorkspacesChanged: {workspaces: [
    {id: 1, idx: 1, name: "engineering", output: null, is_active: true, is_focused: true},
    {id: 2, idx: 2, name: "research", output: null, is_active: true, is_focused: false},
]}}));
assert.equal(state.activeWorkspaceOn(null), 0);
assert.equal(state.activeWorkspaceOn(""), 0);
assert.equal(state.workspaceOn(null, 1), undefined);
assert.equal(state.workspaceOn("", 1), undefined);
assert.equal(state.gatherReady, false);
assert.equal(state.focusWorkspaceNamed("engineering"), false);
state._actionPending = null;
state._drainQueue();
assert.equal(state._commands.requests.length, 0);
assert.equal(state._actionQueue.length, 0);

onRead(JSON.stringify({WorkspaceActivated: {id: 1, focused: false}}));
assert.equal(state.workspaces[0].is_active, true);
assert.equal(state.workspaces[1].is_active, false);

onRead(JSON.stringify({WorkspacesChanged: {workspaces: [
    {id: 1, idx: 1, name: "engineering", output: "eDP-1", is_active: true, is_focused: true},
    {id: 2, idx: 1, name: "research", output: "DP-3", is_active: true, is_focused: false},
]}}));
assert.equal(state.focusedOutput, "eDP-1");
assert.equal(state.activeWorkspaceOn("eDP-1"), 1);
assert.equal(state.gatherReady, true);
state._actionPending = null;
assert.equal(state.focusWorkspaceNamed("research"), true);
assert.equal(state._commands.requests.length, 1);
"""],
            input=source,
            text=True,
            capture_output=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_mixed_scale_clamshell_and_zero_output_guards(self) -> None:
        config = (ROOT / "config/niri/default.nix").read_text("utf-8")
        self.assertIn('include optional=true ${builtins.toJSON outputLayout}', config)
        kdl = config.split('xdg.configFile."niri/config.kdl".text = \'\'\n', 1)[1].split("\n  '';", 1)[0]
        self.assertNotIn('output "eDP-1"', kdl)
        self.assertNotIn("switch-events", kdl)
        self.assertNotRegex(kdl, r"(?m)^\s*off\b")
        idle = config.split("services.swayidle = {", 1)[1].split("\n  };", 1)[0]
        self.assertIn("before-sleep = lockSession;", idle)

        jq_expr = re.search(r"\$\{lib\.getExe pkgs\.jq\} -e '([^']+)'", config)[1]
        self.assertIn("select(.current_mode != null)", jq_expr)
        if shutil.which("jq"):
            fixtures = [
                (1, {
                    "eDP-1": {"current_mode": 0, "logical": {"scale": 1.25}, "modes": [{"width": 1920, "height": 1080}]},
                    "DP-3": {"current_mode": 0, "logical": {"scale": 1.0}, "modes": [{"width": 1920, "height": 1080}]},
                    "HDMI-A-1": {"current_mode": 0, "logical": {"scale": 1.0}, "modes": [{"width": 1920, "height": 1080}]},
                }),
                (0, {
                    "eDP-1": {"current_mode": 0, "logical": {"scale": 1.25}, "modes": [{"width": 1920, "height": 1080}]},
                    "DP-3": {"current_mode": 0, "logical": {"scale": 1.5}, "modes": [{"width": 3840, "height": 2160}]},
                }),
                (1, {
                    "eDP-1": {"current_mode": None, "logical": None, "modes": [{"width": 1920, "height": 1080}]},
                    "DP-3": {"current_mode": 0, "logical": {"scale": 1.0}, "modes": [{"width": 1920, "height": 1080}]},
                }),
                (1, {}),
                (1, {"eDP-1": {"current_mode": None, "logical": None, "modes": [{"width": 1920, "height": 1080}]}}),
            ]
            for expected_rc, payload in fixtures:
                res = subprocess.run(["jq", "-e", jq_expr], input=json.dumps(payload), text=True, capture_output=True)
                self.assertEqual(res.returncode, expected_rc, res.stderr)

            rec_res = subprocess.run(["jq", "-r", ".name // empty"], input="null", text=True, capture_output=True, check=True)
            self.assertEqual(rec_res.stdout.strip(), "")


if __name__ == "__main__":
    unittest.main()
