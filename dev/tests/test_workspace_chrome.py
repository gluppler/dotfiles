import os
import re
import runpy
import subprocess
import unittest
from pathlib import Path
from unittest.mock import patch

from qml_text import qml_source

ROOT = Path(__file__).resolve().parents[2]


class WorkspaceChromeTests(unittest.TestCase):
    def test_network_fixture_requires_fresh_isolation_before_ip(self):
        check = ROOT / "dev/check-workspace-network.py"
        readlink = os.readlink

        def namespace(path, *args, **kwargs):
            if path in ("/proc/self/ns/net", "/proc/1/ns/net"):
                return next(identities)
            return readlink(path, *args, **kwargs)

        for uid, namespaces, expected in [
            (0, ("host", "host"), "disposable"),
            (1000, ("host", "host"), "did not change"),
            (1000, ("host", "new"), "only loopback"),
        ]:
            identities = iter(namespaces)
            with (
                self.subTest(uid=uid, namespaces=namespaces),
                patch("sys.platform", "linux"),
                patch("sys.argv", [str(check), str(check)]),
                patch("os.geteuid", return_value=uid),
                patch("os.readlink", namespace),
                patch("os.CLONE_NEWNET", 1, create=True),
                patch("os.unshare", create=True) as unshare,
                patch.object(Path, "read_text", return_value="header\nbytes\nlo:\neth0:"),
                patch("subprocess.run") as ip,
                patch("subprocess.Popen") as launch,
            ):
                with self.assertRaisesRegex(SystemExit, expected):
                    runpy.run_path(str(check))
                if uid:
                    unshare.assert_called_once_with(1)
                ip.assert_not_called()
                launch.assert_not_called()

    def test_hidden_and_locked_dashboard_stops_each_reading(self):
        metrics = qml_source(ROOT / "config/quickshell/WorkspaceMetrics.qml")
        showing = re.search(r"function showing\(section\) \{.*?\n    \}", metrics, re.S)[0]
        expressions = re.findall(r"readonly property bool (\w+Visible): ([^\n]+(?:\n        && [^\n]+)?)", metrics)
        bindings = "\n".join(f"const {name} = {body};" for name, body in expressions)
        subprocess.run(["node", "-e", """
const assert = require("node:assert/strict");
const UI = {DashboardState:{Cpu:1, Memory:2, Gpu:4, Network:8, Power:16, Gauges:32, Media:64}};
const mediaPlayer = {isPlaying:true, positionSupported:true};
for (let sections=0; sections<=127; sections++) {
    for (const unlocked of [false, true]) {
        """ + showing + "\n" + bindings + """
        const active = unlocked ? sections : 0;
        assert.equal(cpuVisible, !!(active & 33));
        assert.equal(memoryVisible, !!(active & 34));
        assert.equal(storageVisible, !!(active & 2));
        assert.equal(gpuVisible, !!(active & 4));
        assert.equal(trafficVisible, !!(active & 8));
        assert.equal(progressVisible, (active & 96) === 96);
    }
}
"""], check=True)

    def test_live_status_uses_shared_services_and_routes(self):
        path = ROOT / "config/quickshell"
        shell = qml_source(path / "shell.qml")
        metrics = qml_source(path / "WorkspaceMetrics.qml")
        pause = qml_source(path / "PauseMenu.qml")
        for binding in ("onOverviewRequested: compositorAdapter.openOverview()",
                        "onCommandRequested: root.toggleCommandMenu(modelData, true)", "mediaPlayer: workspaceMetrics.mediaPlayer"):
            self.assertIn(binding, shell)
        self.assertEqual(shell.count("metrics: workspaceMetrics"), 3)
        self.assertEqual(metrics.count("PwObjectTracker {"), 1)
        self.assertNotIn("PwObjectTracker {", pause)
        self.assertIn("inputNode: pauseMenuLoader.item?.inputNode ?? null", shell)
        tracker = re.search(r"PwObjectTracker \{\s+objects: ([^\n]+)", metrics)[1]
        subprocess.run(["node", "-e", """
const assert = require('node:assert/strict');
const root = {unlocked: true, inputNode: null};
const Pipewire = {defaultAudioSink: 'speakers'};
function tracked() { return """ + tracker + """ }
assert.deepEqual(tracked(), ['speakers']);
root.inputNode = 'usb';
assert.deepEqual(tracked(), ['speakers', 'usb']);
Pipewire.defaultAudioSink = null;
assert.deepEqual(tracked(), ['usb']);
root.unlocked = false;
assert.deepEqual(tracked(), []);
"""], check=True)
        self.assertIn("Mpris.players.values", metrics)
        self.assertIn("Bluetooth.defaultAdapter", metrics)
        self.assertIn("UPower.onBattery", metrics)
        self.assertIn('command: ["workstation-network-status"]', metrics)
        self.assertIn("routes.running = unlocked", metrics)
        self.assertIn('path: root.trafficVisible && root.interfaceName ? "/proc/net/dev" : ""', metrics)
        self.assertIn('path: root.gpuVisible ? root.gpuPath : ""', metrics)

    def test_route_listener_retries_once_until_unlocked_or_refreshed(self):
        metrics = qml_source(ROOT / "config/quickshell/WorkspaceMetrics.qml")
        self.assertIn("onExited: root.routeExited()", metrics)
        handlers = re.findall(r"    function (?:refresh|routeExited)\(\) \{.*?\n    \}", metrics, re.S)
        self.assertEqual(len(handlers), 2)
        script = r"""
const assert = require("node:assert/strict")
const pending = []
const Qt = {callLater: f => pending.push(f)}
const routes = {running: false}, disk = {}
const root = globalThis
root.unlocked = true
root.storageVisible = false
root.network = {type: "connected"}
root.retryUsed = false
routeExited()
assert.equal(network, null)
pending.shift()()
assert.equal(routes.running, true)
routes.running = false
routeExited()
assert.equal(pending.length, 0)
refresh()
assert.equal(disk.running, undefined)
routes.running = false
root.storageVisible = true
refresh()
assert.equal(disk.running, true)
assert.equal(routes.running, true)
routes.running = false
routeExited()
root.unlocked = false
pending.shift()()
assert.equal(routes.running, false)
routeExited()
assert.equal(pending.length, 0)
"""
        subprocess.run(["node", "-e", "\n".join(handlers) + script], check=True)

    def test_live_readings_do_not_invent_or_carry_stale_values(self):
        source = ROOT / "config/quickshell/WorkspaceReadings.js"
        assertions = r"""
const assert = require("node:assert/strict")
const outside = " wlan2: 240 0 0 0 0 0 0 0 100 0 0 0 0 0 0 0\n"
function sample(rx, tx, t, previous, device = "enp0s2") {
    const input = outside + " " + device + ": " + rx + " 0 0 0 0 0 0 0 " + tx + " 0 0 0 0 0 0 0"
    return traffic(input, device, t, previous)
}
const first = sample(1024, 0, 1000, null)
const second = sample(4096, 1024, 3000, first)
assert.deepEqual([first.rxKiBps, first.txKiBps], [-1, -1])
assert.deepEqual([second.rxKiBps, second.txKiBps], [1.5, 0.5])
assert.equal(sample(4096, 1024, 5000, second).rxKiBps, 0)
for (const changed of [sample(1, 1, 5000, second), sample(8192, 2048, 5000, second, "eth0"),
        sample(8192, 2048, 3000, second), sample(8192, 2048, 30000, second)]) {
    assert.deepEqual([changed.rxKiBps, changed.txKiBps], [-1, -1])
}
assert.equal(traffic(outside, "wlan", 2000, first), null)
assert.equal(traffic("wlan: broken", "wlan", 2000, first), null)
assert.equal(primaryCard("card2-eDP-1\nrenderD128\ncard2\nversion\n"), "/sys/class/drm/card2")
assert.equal(primaryCard("card0-DP-2\nrenderD145\n"), "")
assert.equal(primaryCard("card0\ncard1-DP-1\ncard2/gt/gt0/rps_act_freq_mhz\ncard2\n"), "/sys/class/drm/card2")
assert.equal(primaryCard("card[0-9]*/gt/gt0/rps_act_freq_mhz\ncard2\n"), "/sys/class/drm/card2")
assert.equal(primaryCard("card3-HDMI-1/gt/gt0/rps_act_freq_mhz\ncard5\n"), "/sys/class/drm/card5")
assert.equal(primaryCard("card0\ncard1/device/gpu_busy_percent\ncard1\n"), "/sys/class/drm/card1")
assert.equal(primaryCard("card0\ncard1/device/tile0/gt0/freq0/act_freq\ncard1\n"), "/sys/class/drm/card1")
assert.equal(gpuName("DRIVER=i915\nPCI_ID=8086:9A49\n"), "Iris Xe")
assert.equal(gpuName("DRIVER=i915\nPCI_ID=8086:1234\n"), "Intel")
assert.equal(gpuName("DRIVER=xe\nPCI_ID=8086:56A0\n"), "Intel")
assert.equal(gpuName("DRIVER=amdgpu\n"), "AMD")
assert.equal(gpuName("DRIVER=nvidia\n"), "NVIDIA")
assert.equal(gpuName("DRIVER=virtio_gpu\n"), "Virtio")
assert.equal(gpuName(""), "")
assert.deepEqual(gpuTelemetry("/sys/class/drm/card1", "DRIVER=i915\n"), {path: "/sys/class/drm/card1/gt/gt0/rps_act_freq_mhz", maxPath: "/sys/class/drm/card1/gt/gt0/rps_RP0_freq_mhz", unit: " MHz"})
assert.deepEqual(gpuTelemetry("/sys/class/drm/card1", "DRIVER=xe\n"), {path: "/sys/class/drm/card1/device/tile0/gt0/freq0/act_freq", maxPath: "/sys/class/drm/card1/device/tile0/gt0/freq0/max_freq", unit: " MHz"})
assert.deepEqual(gpuTelemetry("/sys/class/drm/card1", "DRIVER=amdgpu\n"), {path: "/sys/class/drm/card1/device/gpu_busy_percent", maxPath: "", unit: "%"})
assert.deepEqual(gpuTelemetry("/sys/class/drm/card1", "DRIVER=nvidia\n"), {path: "", maxPath: "", unit: " MHz"})
for (const value of ["", "  ", "no", "-1", "17 MHz"]) assert.equal(readClock(value), -1)
assert.equal(readClock("0\n"), 0)
assert.equal(readClock("450\n"), 450)
assert.equal(cpuName("model name : 11th Gen Intel(R) Core(TM) i5-1135G7 @ 2.40GHz\n"), "Intel Core i5-1135G7")
assert.equal(cpuName("processor : 0\n"), "")
"""
        subprocess.run(["node", "-e", source.read_text("utf-8") + assertions], check=True)

    def test_workspace_and_terminal_skip_grain(self):
        shell = ROOT / "config/quickshell"
        for source in (shell / "default.nix", *shell.glob("*.qml")):
            with self.subTest(source=source.name):
                self.assertNotRegex(source.read_text("utf-8"), r"workspaceGrain|grain\.png|\+noise\b")
        self.assertNotRegex((ROOT / "config/niri/default.nix").read_text("utf-8"), r"\bnoise\s+[\d.]")

    def test_calendar_keeps_the_blue_rail_gradient(self):
        panel = qml_source(ROOT / "config/quickshell/WorkspaceCalendar.qml")
        palette = (ROOT / "config/quickshell/default.nix").read_text(encoding="utf-8")
        stops = re.findall(r"GradientStop \{ position: [\d.]+; color: root\.theme\.(workspaceRail\w+) \}", panel)
        self.assertEqual(stops, ["workspaceRailTop", "workspaceRailMiddle", "workspaceRailBottom"])
        for stop in stops:
            self.assertRegex(palette, rf'{stop} = "#[0-9a-fA-F]{{6}}";')

    def test_column_scrolling_and_tiling_have_native_bindings(self):
        niri = (ROOT / "config/niri/default.nix").read_text(encoding="utf-8")
        self.assertIn('center-focused-column "never"', niri)
        self.assertIn('default-column-width { proportion 0.5; }', niri)
        self.assertIn('expand-single-column', niri)
        for key, action in (
            ("Mod+Shift+Left", "move-column-left"),
            ("Mod+Shift+Right", "move-column-right"),
            ("Mod+Shift+bracketleft repeat=false", "consume-or-expel-window-left"),
            ("Mod+Shift+bracketright repeat=false", "consume-or-expel-window-right"),
            ("Mod+equal repeat=false", "switch-preset-column-width"),
            ("Mod+F repeat=false", "maximize-column"),
            ("Mod+Ctrl+F repeat=false", "fullscreen-window"),
            ("Mod+WheelScrollLeft", "focus-column-left"),
            ("Mod+WheelScrollRight", "focus-column-right"),
            ("Mod+Shift+WheelScrollUp", "focus-column-left"),
            ("Mod+Shift+WheelScrollDown", "focus-column-right"),
        ):
            with self.subTest(key=key):
                self.assertIn(f"{key} {{ {action}; }}", niri)

    def test_native_status_rail_uses_the_reference_viewport_width(self):
        shell = qml_source(ROOT / "config/quickshell/shell.qml")
        native_width = float(re.search(
            r'implicitWidth: Math\.round\(modelData\.width \* ([0-9.]+)\)'
            r'[^}]*"workstation-status-rail"', shell
        )[1])
        self.assertEqual(native_width, 0.1745)
        for width, expected in ((2560, 447), (2048, 357), (1707, 298)):
            with self.subTest(width=width):
                self.assertEqual(round(width * native_width), expected)

    def test_multiple_outputs_share_the_metrics_object(self):
        shell = qml_source(ROOT / "config/quickshell/shell.qml")
        panel = qml_source(ROOT / "config/quickshell/WorkspaceStatus.qml")
        metrics = qml_source(ROOT / "config/quickshell/WorkspaceMetrics.qml")
        self.assertEqual(shell.count("WorkspaceMetrics {"), 1)
        self.assertIn("metrics: workspaceMetrics", shell)
        self.assertNotIn("FileView {", panel)
        self.assertNotIn("onNowChanged:", metrics)
        self.assertEqual(metrics.count("Timer {"), 1)
        self.assertIn('target: "workspaceStatus"', shell)

    def test_bar_and_rail_reserve_their_own_edges(self):
        shell = qml_source(ROOT / "config/quickshell/shell.qml")
        panels = {}
        for _, body in re.findall(r"^([ \t]*)PanelWindow \{\n(.*?)^\1\}", shell, re.M | re.S):
            namespace = re.search(r'WlrLayershell.namespace: "([^"]+)"', body)
            if namespace:
                panels[namespace[1]] = body

        self.assertNotIn('"workstation-top-reservation"', shell)
        bar = panels["workstation-top-bar"]
        rail = panels["workstation-status-rail"]
        for panel in (bar, rail):
            self.assertIn("screen: modelData", panel)
            self.assertRegex(panel, r'(?m)^\s*color: "transparent"$')

        self.assertIn("anchors { top: true; left: true; right: true }", bar)
        self.assertRegex(bar, r"(?m)^\s*exclusiveZone: implicitHeight$")
        self.assertNotIn("exclusionMode: ExclusionMode.Ignore", bar)
        self.assertIn("anchors { top: true; bottom: true; right: true }", rail)
        self.assertRegex(rail, r"(?m)^\s*exclusiveZone: implicitWidth$")
        self.assertNotIn('"workstation-right-reservation"', shell)
        self.assertNotIn("exclusiveZone: statusRail.implicitWidth", shell)
        self.assertNotIn("exclusionMode: ExclusionMode.Ignore", rail)
        self.assertIn("margins.top: -topBar.margins.top - topBar.implicitHeight", rail)
        self.assertIn("visible: topBar.backingWindowVisible && dashboardState.active !== 0", rail)
        self.assertRegex(rail, r"(?m)^\s*mask: Region \{ item: rail \}$")
        self.assertIn("anchors.rightMargin: statusRail.insetRight", rail)
        self.assertIn("height: implicitHeight", rail)
        self.assertIn("y: statusRail.insetVertical", rail)
        self.assertNotIn("anchors.bottom: cards ?", rail)

    def test_calendar_displaces_the_workspace_banner_and_selector(self):
        shell = qml_source(ROOT / "config/quickshell/shell.qml")
        travel = qml_source(ROOT / "config/quickshell/WorldTravel.qml")
        block = shell.split("    WorldTravel {", 1)[1].split("\n    }", 1)[0]
        blocked = re.search(r"menuOpen: ([^;\n]+)", block)[1]
        close = re.search(r"onMenuOpenChanged: (if .+?\})", travel, re.S)[1]
        visible = re.findall(r"^\s+visible: (root\.screen !== null .+)", travel, re.M)
        self.assertEqual(len(visible), 2)
        subprocess.run(["node", "-e", f"""
const assert = require("node:assert/strict");
const notifications = {{open:false}}, root = {{activeMenu:false, screen:{{}}, ready:true}};
const bannerTimer = {{stop() {{}}}};
let open = false, bannerActive = false, bannerWorld = {{}}, popupOutput = "";
function update(calendarScreen) {{
    root.calendarScreen = calendarScreen;
    const menuOpen = root.menuOpen = {blocked};
    {close}
    root.bannerActive = bannerActive;
    root.bannerWorld = bannerWorld;
    root.popupOutput = popupOutput;
    return [{visible[0]}, {visible[1]}];
}}
root.switching = false;
root.bannerShown = 0.4;
assert.deepEqual(update(null), [true, false]);
assert.deepEqual(update({{}}), [false, false], "a fading banner cannot show behind the calendar");
assert.equal(bannerActive, false);
assert.deepEqual(update(null), [false, false], "closing during fade must not expose the old banner");
root.switching = true;
popupOutput = "DP-3";
assert.deepEqual(update(null), [false, true]);
assert.deepEqual(update({{}}), [false, false], "the selector cannot remain behind it either");
assert.deepEqual(update(null), [false, false], "closing during fade must not expose the old selector");
root.switching = false;
bannerActive = true;
bannerWorld = {{}};
assert.deepEqual(update(null), [true, false], "later arrivals remain visible");
"""], check=True)

    def test_workspace_chrome_waits_for_the_palette(self) -> None:
        shell = qml_source(ROOT / "config/quickshell/shell.qml")
        model = re.search(r"Variants \{\s+model: ([^\n]+)\s+Scope \{", shell)[1]
        code = r"""
const assert = require("node:assert/strict");
const vm = require("node:vm");
const screens = [{name: "eDP-1", width: 2560, height: 1440}, {name: "DP-1", width: 1920, height: 1080}];
const Quickshell = {screens};
const context = {Quickshell, root: {paletteReady: false}};
const {root} = context;
Object.defineProperty(root, "usableScreens", {get: () => vm.runInNewContext(process.argv[2], context)});
const evaluate = () => vm.runInNewContext(process.argv[1], context);
assert.equal(evaluate().length, 0, "chrome must not be instantiated with an empty palette");
root.paletteReady = true;
assert.equal(evaluate()[0], screens[0]);
screens.shift();
assert.equal(evaluate()[0].name, "DP-1");
screens.push({name: "", width: 0, height: 0});
assert.equal(evaluate().length, 1, "a placeholder must not get its own chrome during unplug");
screens.shift();
assert.equal(evaluate().length, 0, "a placeholder must not get chrome after the last output disappears");
"""
        usable = re.search(r"readonly property var usableScreens:\s*([^\n]+)", shell)[1]
        result = subprocess.run(
            ["node", "-e", code, model, usable],
            text=True, capture_output=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_shotlock_width_has_a_positive_minimum(self) -> None:
        shell = qml_source(ROOT / "config/quickshell/shell.qml")
        width = re.search(r"id: shotlockWindow.*?implicitWidth: ([^\n]+)", shell, re.S)[1]
        code = r"""
const assert = require("node:assert/strict");
const vm = require("node:vm");
const measure = screen => vm.runInNewContext(process.argv[1], {
    screen, root: {interactionScale: 1, interactionScreen: screen}, margins: {right: 16},
});
assert.equal(measure(null), 1, "Shotlock must keep a valid size with no screen");
assert.equal(measure({width: 24}), 1, "margins must not make a small screen's width negative");
assert.equal(measure({width: 360}), 328);
assert.equal(measure({width: 2560}), 440);
"""
        subprocess.run(["node", "-e", code, width], check=True)

    def test_last_output_loss_discards_open_overlays(self) -> None:
        shell = qml_source(ROOT / "config/quickshell/shell.qml")
        code = r"""
const assert = require("node:assert/strict");
const vm = require("node:vm");
const shell = require("node:fs").readFileSync(0, "utf8");
const display = {name: "eDP-1", width: 2560, height: 1440};
const placeholder = {name: "", width: 0, height: 0};
const outputChange = shell.match(/onUsableScreensChanged: (.*)/)[1];
const context = vm.createContext({
    Quickshell: {screens: [display]}, wallpaperPicker: {active: true},
    notifications: {open: true}, paletteReady: true,
    compositorAdapter: {
        focusedOutput: display.name, commandMenuOpen: true,
        targetModel: {open: true, dismiss() { this.open = false; }},
        toggleCommandMenu() { this.commandMenuOpen = !this.commandMenuOpen; },
    },
    pauseMenuOpen: true, pauseShowing: true, cmdShowing: true, shortcutMenuOpen: true,
    calendarScreen: display, navigatingPills: true,
    requestedPauseScreen: display, requestedCommandScreen: display, requestedPauseSection: "Network",
});
context.root = context;
const run = source => vm.runInContext(source, context);
for (const name of ["usableScreens", "focusedScreen", "interactionScreen"]) {
    const match = shell.match(new RegExp("readonly property \\w+ " + name + ":\\s*([^\\n]+)"));
    Object.defineProperty(context, name, {get: () => run(match[1])});
}
for (const name of ["reconcileScreens", "toggleCommandMenu", "togglePauseMenu"]) {
    run(shell.match(new RegExp("function " + name + "\\([^]*?\\n    \\}"))[0]);
}
const update = screens => {
    context.Quickshell.screens = screens;
    run(outputChange);
};
update(process.argv[1] === "placeholder" ? [placeholder] : []);
assert.equal(context.pauseMenuOpen, false, "output loss must close Pause");
assert.equal(context.interactionScreen, null);
assert.equal(context.wallpaperPicker.active, false);
assert.equal(context.pauseShowing, false);
assert.equal(context.cmdShowing, false);
assert.equal(context.shortcutMenuOpen, false);
assert.equal(context.calendarScreen, null);
assert.equal(context.navigatingPills, false);
assert.equal(context.requestedPauseScreen, null);
assert.equal(context.requestedCommandScreen, null);
assert.equal(context.requestedPauseSection, "");
assert.equal(context.notifications.open, false);
assert.equal(context.compositorAdapter.commandMenuOpen, false);
assert.equal(context.compositorAdapter.targetModel.open, false);
for (const open of [
    'togglePauseMenu(null, "Network")',
    "toggleCommandMenu()",
    ...["notifications", "shotlock"].map(target => shell.split('target: "' + target + '"')[1]
        .match(/function toggle\(\): void \{([^]*?)\n        \}/)[1]),
]) run("(() => {" + open + "})()");
update([display]);
assert.equal(context.interactionScreen, display);
assert.equal(context.pauseMenuOpen, false);
assert.equal(context.notifications.open, false);
assert.equal(context.compositorAdapter.commandMenuOpen, false);
assert.equal(context.compositorAdapter.targetModel.open, false);
"""
        for shape in ("empty", "placeholder"):
            with self.subTest(shape=shape):
                result = subprocess.run(
                    ["node", "-e", code, shape], input=shell, text=True, capture_output=True,
                )
                self.assertEqual(result.returncode, 0, result.stderr)

    def test_commands_follow_the_pressed_bar_until_its_output_is_removed(self) -> None:
        shell = qml_source(ROOT / "config/quickshell/shell.qml")
        self.assertIn("function toggle(): void { root.toggleCommandMenu() }", shell)
        self.assertIn("commandScreen: availableScreen(requestedCommandScreen)", shell)
        self.assertIn("implicitWidth: Math.round(352 * root.commandScale)", shell)
        handlers = re.findall(
            r"    function (?:toggleCommandMenu|availableScreen|screenScale|reconcileScreens)\(.*?\n    \}",
            shell, re.S,
        )
        self.assertEqual(len(handlers), 4)
        code = r"""
const assert = require("node:assert/strict")
const interactionScreen = {width: 2560, height: 1440}
const dock = {width: 2048, height: 1152}
const root = {interactionScreen, usableScreens: [interactionScreen, dock]}
const notifications = {open: true}, menuSounds = {play() {}}
const compositorAdapter = {
    targetModel: {dismiss() {}}, commandMenuOpen: false,
    toggleCommandMenu() { this.commandMenuOpen = !this.commandMenuOpen }
}
const display = () => availableScreen(root.requestedCommandScreen)
toggleCommandMenu(dock)
assert.equal(display(), dock)
assert.equal(screenScale(display()), 0.8)
assert.equal(notifications.open, false)
root.usableScreens.pop()
reconcileScreens()
assert.equal(display(), interactionScreen)
assert.equal(screenScale(display()), 1)
assert.equal(root.requestedCommandScreen, null)
assert.equal(compositorAdapter.commandMenuOpen, true)
root.usableScreens.push(dock)
toggleCommandMenu()
assert.equal(display(), interactionScreen)
toggleCommandMenu()
assert.equal(display(), interactionScreen)
"""
        subprocess.run(["node", "-e", "\n".join(handlers) + code], check=True)

    def test_calendar_layer_bindings_and_screen_selection(self):
        shell = qml_source(ROOT / "config/quickshell/shell.qml")
        bar = qml_source(ROOT / "config/quickshell/WorkspaceBar.qml")
        keys = (ROOT / "config/niri/default.nix").read_text()
        self.assertIn('Mod+Shift+C repeat=false { spawn "quickshell" "ipc" "call" "calendar" "toggle"; }', keys)
        self.assertIn("root.calendarRequested()", bar)
        self.assertIn("onCalendarRequested: root.toggleCalendar(modelData, true)", shell)
        self.assertIn("calendarLocale: bar.clockLocale", shell)
        self.assertIn("active: root.calendarScreen !== null && !root.calendarBlocked", shell)
        self.assertIn("readonly property bool ownsCalendar: root.calendarScreen === modelData", shell)
        self.assertIn('ownsCalendar ? "workstation-calendar" : "workstation-calendar-backdrop"', shell)
        self.assertIn("ownsCalendar ? WlrKeyboardFocus.Exclusive : WlrKeyboardFocus.None", shell)
        self.assertIn("active: calendarLayer.ownsCalendar", shell)
        self.assertIn("onDismissed: root.calendarScreen = null", shell)
        blocked = re.search(r"readonly property bool calendarBlocked: (.+?)\n\n", shell, re.S).group(1)
        blocked_change = re.search(r"onCalendarBlockedChanged: (.+)", shell).group(1)
        shortcut = re.search(r'function toggle\(\): void \{ (root\.toggleCalendar\(.*?\)) \}', shell).group(1)
        focus_change = re.search(r"onFocusedScreenChanged: (\{.*?\n    \})", shell, re.S).group(1)
        handlers = [re.search(rf"function {name}\(.*?\n +\}}", shell, re.S).group()
                    for name in ("toggleCalendar", "reconcileScreens")]
        code = """
const assert = require("node:assert/strict")
const internal = {width: 2560, height: 1440}, dock = {width: 1920, height: 1080}
const interactionScreen = internal
const root = { calendarScreen: null, focusedScreen: null, usableScreens: [internal, dock] }
const paletteReady = true, activeMenu = false, workspaceMetrics = { unlocked: true }
const compositorAdapter = { overviewOpen: false }, notifications = { open: false }, worldTravel = { open: false }
const cues = [], menuSounds = { play: cue => cues.push(cue) }
""" + "\n".join(handlers) + f"""
root.toggleCalendar = toggleCalendar
Object.defineProperty(root, "calendarBlocked", {{get: () => ({blocked})}})
function overview(open) {{
    compositorAdapter.overviewOpen = open
    require("node:vm").runInNewContext('{blocked_change}', root)
}}
const press = () => {shortcut}
const focus = screen => {{
    root.focusedScreen = screen
    require("node:vm").runInNewContext(`{focus_change}`, root)
}}
press()
assert.equal(root.calendarScreen, null)
assert.deepEqual(cues, [])
toggleCalendar(dock)
assert.equal(root.calendarScreen, dock)
press()
assert.equal(root.calendarScreen, null)
focus(dock)
press()
assert.equal(root.calendarScreen, dock)
focus(internal)
assert.equal(root.calendarScreen, null)
toggleCalendar(dock)
reconcileScreens()
assert.equal(root.calendarScreen, dock)
toggleCalendar(internal)
assert.equal(root.calendarScreen, null)
toggleCalendar(dock)
root.usableScreens = [internal]
reconcileScreens()
assert.equal(root.calendarScreen, null)
press()
assert.equal(root.calendarScreen, internal)
overview(true)
assert.equal(root.calendarScreen, null)
toggleCalendar(internal)
assert.equal(root.calendarScreen, null)
overview(false)
toggleCalendar(internal)
assert.equal(root.calendarScreen, internal)
toggleCalendar(internal)
assert.equal(root.calendarScreen, null)
toggleCalendar(internal, true)
assert.equal(root.calendarScreen, internal)
root.navigatingPills = true
focus(dock)
assert.equal(root.navigatingPills, false)
assert.deepEqual(cues, Array(9).fill("button-pressed"))
"""
        subprocess.run(["node", "-e", code], check=True)

    def test_workspace_bar_follows_the_output_owning_it(self):
        shell = qml_source(ROOT / "config/quickshell/shell.qml")
        bar = qml_source(ROOT / "config/quickshell/WorkspaceBar.qml")
        self.assertIn("outputName: modelData.name", shell)
        self.assertIn("activeWorkspaceOn(outputName)", bar)
        self.assertIn("focusWorkspaceOn(root.outputName, workspaceKey.number)", bar)

    def test_status_gauges_follow_their_own_output(self):
        shell = qml_source(ROOT / "config/quickshell/shell.qml")
        hud = qml_source(ROOT / "config/quickshell/HudGauges.qml")
        self.assertIn("workspaceIndex: compositorAdapter.activeWorkspaceOn(modelData.name)", shell)
        self.assertIn("root.workspaceIndex", hud)
        self.assertNotIn("adapter.activeWorkspace", hud)

    def test_rail_exposes_the_desktop_reference_readings(self):
        panel = qml_source(ROOT / "config/quickshell/WorkspaceStatus.qml")
        for label in ("全核負荷", "空き容量", "使用", "受信", "送信", "接続済"):
            self.assertIn(label, panel)
        for field in ("cpuModel", "memoryRatio", "diskUsed", "gpuReading", "rxKiBps", "txKiBps", "powerSource"):
            self.assertIn("metrics." + field, panel)

    def test_hud_has_live_controls_and_no_idle_animation(self):
        hud = qml_source(ROOT / "config/quickshell/HudGauges.qml")
        for label in ("試聴", "集中", "形態", "前の音源", "次の音源", "音源なし"):
            self.assertIn(label, hud)
        for action in ("previous", "next", "toggle"):
            self.assertIn(f'root.metrics?.media("{action}")', hud)
        for capability in ("canGoNext", "canGoPrevious", "canTogglePlaying"):
            self.assertIn("mediaPlayer?." + capability, hud)
        self.assertNotIn("Animation.Infinite", hud)
        self.assertNotIn("Timer {", hud)

    def test_empty_gauges_and_memory_warning_have_distinct_paint_triggers(self):
        hud = qml_source(ROOT / "config/quickshell/HudGauges.qml")
        bindings = dict(re.findall(r"property (?:bool|real) (\w+): ([^\n]+)", hud))
        script = f"""
const assert = require("node:assert/strict")
const memory = mpRatio => ({bindings["animatedMp"]})
const focus = focusRatio => ({bindings["animatedFocus"]})
const warning = mpRatio => ({bindings["lowMp"]})
assert.equal(memory(-1), 0)
assert.equal(focus(-1), 0)
assert.equal(focus(0.68), 0.68)
assert.equal(memory(0.151), memory(0.149))
assert.equal(warning(0.15), false)
assert.equal(warning(0.149), true)
assert.equal(warning(-1), false)
"""
        subprocess.run(["node", "-e", script], check=True)
        self.assertIn("onLowMpChanged: if (animatedMp > 0) hudCanvas.requestPaint()", hud)
        self.assertIn("onLockedChanged: if (animatedFocus > 0) hudCanvas.requestPaint()", hud)

    def test_media_actions_ignore_missing_and_disabled_players(self):
        shell = qml_source(ROOT / "config/quickshell/shell.qml")
        self.assertIn("function media(action: string): void { workspaceMetrics.media(action) }", shell)
        source = qml_source(ROOT / "config/quickshell/WorkspaceMetrics.qml")
        program = r"""
const assert = require("node:assert/strict")
const vm = require("node:vm")
const text = require("node:fs").readFileSync(0, "utf8")
const player = { previous(){calls.push(-1)}, next(){calls.push(1)}, togglePlaying(){calls.push(0)} }
const context = vm.createContext({mediaPlayer:null})
const media = vm.runInContext("(" + text.match(/function media\(action\) \{[\s\S]*?\n    \}/)[0] + ")", context)
const calls=[]
media("next")
context.mediaPlayer=player
for (const verb of ["next","previous","toggle"]) media(verb)
assert.deepEqual(calls,[])
Object.assign(player,{canGoNext:true,canGoPrevious:true,canTogglePlaying:true})
for (const verb of ["previous","toggle","unknown","next"]) media(verb)
assert.deepEqual(calls,[-1,0,1])
"""
        subprocess.run(["node", "-e", program], input=source, text=True, check=True)

    def test_pause_footer_centers_confirmation_even_with_unequal_hint_lengths(self):
        pause = qml_source(ROOT / "config/quickshell/PauseMenu.qml")
        footer = pause.rsplit("RowLayout {", 1)[1].split("readonly property string keyMapText:", 1)[0]
        self.assertIn("uniformCellSizes: true", footer)
        self.assertEqual(footer.count("FooterLabel {"), 3)
        self.assertRegex(pause, r"component FooterLabel: MenuLabel \{\s*Layout.fillWidth: true")
        self.assertIn("horizontalAlignment: Text.AlignHCenter", footer)

    def test_world_travel_arrival_banner_and_switcher_follow_design(self):
        path = ROOT / "config/quickshell"
        wt = qml_source(path / "WorldTravel.qml")
        shell = qml_source(path / "shell.qml")
        bar = qml_source(path / "WorkspaceBar.qml")
        nix = (path / "default.nix").read_text(encoding="utf-8")
        niri = (ROOT / "config/niri/default.nix").read_text(encoding="utf-8")
        self.assertIn('lib.nameValuePair "quickshell/${builtins.baseNameOf source}"', nix)
        self.assertIn('./WorldTravel.qml', nix)
        self.assertIn("WorldTravel {", shell)
        self.assertIn("onWorldTravelRequested: worldTravel.toggle(modelData)", shell)
        self.assertIn("signal worldTravelRequested()", bar)
        self.assertIn('Mod+Shift+W repeat=false { spawn "quickshell" "ipc" "call" "worldTravel" "toggle"; }', niri)
        pause = qml_source(path / "PauseMenu.qml")
        self.assertIn('["Mod+Shift+W", "世界選択"]', pause)
        self.assertIn("required property var theme", wt)
        self.assertNotIn("property var palette", wt)
        self.assertNotIn("Animation.Infinite", wt)
        self.assertIn("Loader {", wt)
        self.assertIn('target: "worldTravel"', wt)
        card = wt.split("id: worldCard", 1)[1]
        self.assertLess(card.index("root.theme.menuGlove"), card.index("worldCard.modelData.number"))
        self.assertGreaterEqual(card.count("horizontalAlignment: Text.AlignRight"), 3)
        meta_fn = re.search(r"    function worldMeta\(ws\) \{.*?\n    \}", wt, re.S)[0]
        worlds_fn = re.search(r"    function outputWorlds\([^)]*\) \{.*?\n    \}", wt, re.S)[0]
        banner = re.search(r"  function showBanner\(ws\) \{.*?\n  \}", wt, re.S)[0]
        switching = re.search(r"readonly property bool switching: (.+)", wt)[1]
        output = re.search(r"readonly property string outputName: (.+)", wt)[1]
        lost = re.search(r"onScreenChanged: (.+)", wt)[1]
        script = f"""
const assert = require("node:assert/strict");
const screen = {{ name: "eDP-1" }};
const adapter = {{
    workspaces: [
        {{ id: "3", idx: 3, name: "focus", output: "eDP-1", is_active: false }},
        {{ id: "1", idx: 1, name: "engineering", output: "eDP-1", is_active: true }},
        {{ id: "2", idx: 2, name: "research", output: "eDP-1", is_active: false }},
        {{ id: "5", idx: 5, name: "", output: "eDP-1", is_active: false }},
        {{ id: "9", idx: 1, name: "presentation", output: "DP-1", is_active: true }},
    ],
    windows: [
        {{ id: "w1", workspace_id: "1", app_id: "foot", title: "terminal" }},
        {{ id: "w2", workspace_id: "1", app_id: "very-long-application-identifier", title: "x" }},
        {{ id: "w3", workspace_id: "1", app_id: "librewolf", title: "browser" }},
    ],
}};
{meta_fn}
{worlds_fn}
const out = outputWorlds();
assert.deepEqual(out.map(w => [w.number, w.jp, w.en, w.windowCount]), [
    ["01", "開発", "ENGINEERING", 3],
    ["02", "調査", "RESEARCH", 0],
    ["03", "集中", "FOCUS", 0],
    ["05", "世界 05", "WORLD 05", 0],
]);
assert.equal(out[0].preview.length, 2);
assert.equal(out[0].preview[0], "foot");
assert.ok(out[0].preview[1].endsWith("…"));
{banner}
const popupOutput = screen.name, bannerTimer = {{ restart() {{}} }};
let bannerWorld, bannerActive = false, menuOpen = true;
function target(open, popupShown, bannerShown) {{
    const switching = {switching};
    return {output};
}}
showBanner(out[0]);
assert.equal(bannerActive, false);
menuOpen = false;
showBanner(out[0]);
assert.equal(target(false, 0, 1), "eDP-1");
assert.equal(bannerWorld.windowCount, 3);
showBanner(adapter.workspaces[1]);
assert.equal(bannerWorld.windowCount, 3);
showBanner(adapter.workspaces.at(-1));
assert.equal(target(false, 0.4, 1), "eDP-1");
assert.equal(target(false, 0, 1), "DP-1");
bannerActive = false;
assert.equal(target(false, 0, 0.2), "DP-1");
assert.equal(target(false, 0, 0), "");
function unplug(screen) {{
    let open = true;
    {lost}
    assert.equal(open, false);
}}
unplug(null);
"""
        subprocess.run(["node", "-e", script], check=True)
