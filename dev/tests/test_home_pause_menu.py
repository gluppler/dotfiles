import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class HomePauseMenuTests(unittest.TestCase):
    def test_pause_control_center_has_actionable_sections_and_an_on_demand_inspector(self) -> None:
        pause = (ROOT / "config/quickshell/PauseMenu.qml").read_text("utf-8")
        sections = re.findall(r'label: "([^"]+)", title: "[^"]+", slots:', pause)
        self.assertEqual(sections, ["Status", "Audio", "Network", "Bluetooth", "Display", "Save Point", "Power"])
        for feature in ("Qt.Key_Tab", "Qt.Key_Backtab", "Qt.Key_PageDown", "Pipewire.defaultAudioSink",
                        '["timeout", seconds].concat(command)', 'root.queryKey === root.selectionKey'):
            self.assertIn(feature, pause)
        self.assertNotIn("Timer {", pause)
        self.assertNotIn("--list-generations", pause)
        for command in ('["foot", "--hold", "-e", "vpn-switch", "menu"]',
                        '["foot", "--hold", "-e", "kh-boot-usb"]',
                        '["niri", "msg", "outputs"]'):
            self.assertIn(command, pause)
        shell = (ROOT / "config/quickshell/shell.qml").read_text("utf-8")
        loader = shell.rsplit("Loader {", 1)[1]
        self.assertIn("anchors.fill: parent", loader)
        self.assertIn("sourceComponent: pauseMenuComp", loader)

    def test_save_point_reuses_bounded_read_only_inspection(self) -> None:
        pause = (ROOT / "config/quickshell/PauseMenu.qml").read_text("utf-8")
        save = pause.split('label: "Save Point"', 1)[1].split('label: "Power"', 1)[0]
        self.assertIn('["nixos-version", "--json"]', save)
        self.assertIn('restic snapshots --no-lock --json latest', save)
        self.assertIn('timeout: "15s"', save)
        self.assertIn('Mod+Alt+Space  ショートカット', pause)
        self.assertNotIn("--list-generations", save)
        self.assertNotIn("nixos-rebuild", save)
        self.assertRegex(pause, r"onOpenChanged: \{\s+pendingConfirmIndex = -1\s+if \(open\) \{\s+openRequestedSection\(\)")
        niri = (ROOT / "modules/home/compositor/niri/default.nix").read_text("utf-8")
        self.assertIn('Mod+S repeat=false { spawn "quickshell" "ipc" "call" "pauseMenu" "savePoint"; }', niri)
        shell = (ROOT / "config/quickshell/shell.qml").read_text("utf-8")
        self.assertIn('function savePoint(): void', shell)
        self.assertIn('root.togglePauseMenu(null, "Save Point")', shell)

    @unittest.skipUnless(shutil.which("restic") and shutil.which("jq"), "requires Restic and jq")
    def test_save_point_selects_latest_instant_across_hosts(self) -> None:
        pause = (ROOT / "config/quickshell/PauseMenu.qml").read_text("utf-8")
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
const state = { usbSelected: true, usbProbe: probe };
state.root = state;
const context = vm.createContext(state);
const refresh = source.match(/function refreshUsbName\(\) \{[\s\S]+?\n    \}/)[0];
vm.runInContext(refresh, context);
const handler = source.match(/onRead: (line => \{[\s\S]+?\n            \})/)[1];
const readMonitor = vm.runInContext(handler, context);
state.refreshUsbName();
assert.equal(probe.running, true);
probe.running = false;
readMonitor("monitor will print the received events for:");
assert.equal(probe.running, false);
readMonitor("UDEV - the event which udev sends out after rule processing");
assert.equal(probe.running, true, "rescan after subscribing to block events");
readMonitor("UDEV  [100.000000] remove /devices/virtual/block/sda (block)");
assert.equal(probe.pending, true);
probe.running = false;
probe.pending = false;
state.usbSelected = false;
readMonitor("UDEV  [101.000000] add /devices/virtual/block/sdb (block)");
assert.equal(probe.running, false);
"""],
            input=(ROOT / "config/quickshell/PauseMenu.qml").read_text(),
            text=True,
            capture_output=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_disappeared_devices_require_a_new_selection(self) -> None:
        result = subprocess.run(
            ["node", "-e", r"""
const assert = require("node:assert/strict");
const vm = require("node:vm");
const source = require("node:fs").readFileSync(0, "utf8");
const speakers = { name: "speakers" };
const headphones = { name: "headphones" };
const state = { action: { action: "output" }, audioOutputs: [speakers, headphones],
    audioSink: speakers, selectedDeviceKey: "", soundCue: null,
    Pipewire: { preferredDefaultAudioSink: speakers },
    BluetoothDeviceState: { Connected: 1, Disconnected: 0 },
    BluetoothAdapterState: { Enabled: 1, Disabled: 0 },
    keyMapOpen: false, wifiNetworks: [], inspect: { running: false }, selectionKey: "network:2",
};
const context = vm.createContext(state);
for (const name of ["selectedOutput", "selectedBluetoothDevice", "selectedWifi"]) {
    const binding = source.match(new RegExp("property var " + name + ":([\\s\\S]+?)\\n    (?:readonly|required) property"))[1];
    Object.defineProperty(state, name, { get: () => vm.runInContext(binding, context) });
}
for (const name of ["nextDevice", "adjustSelection", "triggerSlot", "readWifiNetworks",
    "runInspection", "listWifiNetworks", "dismiss"]) {
    const start = source.indexOf("    function " + name + "(");
    const end = source.indexOf("\n    }", start) + 6;
    vm.runInContext(source.slice(start, end), context);
}
state.adjustSelection(1);
assert.equal(state.selectedOutput, headphones);
state.audioOutputs = [speakers];
assert.equal(state.selectedOutput, undefined);
state.Pipewire.preferredDefaultAudioSink = null;
state.triggerSlot();
assert.equal(state.Pipewire.preferredDefaultAudioSink, null);
state.adjustSelection(1);
state.triggerSlot();
assert.equal(state.Pipewire.preferredDefaultAudioSink, speakers);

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
const network = {
    KnownNetwork: { type: "o", data: "/net/connman/iwd/57_psk" },
    Name: { type: "s", data: "Saved AP" },
    Connected: { type: "b", data: false },
};
const reply = JSON.stringify({ type: "a{oa{sa{sv}}}", data: [{
    [networkObject]: { "net.connman.iwd.Network": network },
    "/net/connman/iwd/0/unknown_open": { "net.connman.iwd.Network": { ...network, KnownNetwork: { type: "o", data: "/" } } },
    "/other/service/1": { "net.connman.iwd.Network": network },
}] });
state.action = { action: "wifi" };
state.selectedDeviceKey = "";
state.readWifiNetworks(reply);
assert.equal(state.wifiNetworks.length, 1);
assert.equal(state.selectedWifi, undefined);
state.triggerSlot();
assert.equal(state.inspect.command.at(-1), "GetManagedObjects");
state.inspect.running = false;
state.readWifiNetworks(reply);
state.adjustSelection(1);
state.triggerSlot();
assert.deepEqual(Array.from(state.inspect.command), ["timeout", "25s", "busctl", "--system", "call",
    "net.connman.iwd", networkObject, "net.connman.iwd.Network", "Connect"]);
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
state.keyMapOpen = true;
pressKey({ key: state.Qt.Key_H, modifiers: 0, isAutoRepeat: false });
assert.equal(state.keyMapOpen, false);
assert.equal(state.work.contentY, 0);
"""],
            input=(ROOT / "config/quickshell/PauseMenu.qml").read_text(),
            text=True,
            capture_output=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()
