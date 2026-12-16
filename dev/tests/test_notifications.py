import subprocess
import unittest
from pathlib import Path

from qml_text import qml_source


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "config/quickshell/Notifications.qml"


def run_node(code: str) -> subprocess.CompletedProcess:
    return subprocess.run(["node", "-e", code], input=SOURCE.read_text("utf-8"), text=True, capture_output=True)


class NotificationTests(unittest.TestCase):
    def test_dnd_clears_a_live_banner_and_keeps_the_explicit_inbox(self) -> None:
        code = r"""
const assert = require("node:assert/strict");
const vm = require("node:vm");
const source = require("node:fs").readFileSync(0, "utf8");
const stubTimer = () => ({running: false, restart() { this.running = true; }, stop() { this.running = false; }});
const previous = { summary: "previous" };
const privateMessage = { summary: "private" };
const context = vm.createContext({
    dnd: false, menuOpen: false, open: false, ready: true, latest: null, ttlLeft: 0, critical: false,
    pending: [], limit: 12, soundCue: null, ttlCountdown: stubTimer(),
    NotificationUrgency: {Low: 0, Normal: 1, Critical: 2}, isCritical: message => message?.urgency === 2,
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
        result = run_node(code)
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
        result = run_node(code)
        self.assertEqual(result.returncode, 0, result.stderr)


    def test_critical_notices_stay_through_dnd_and_menus_until_closed(self) -> None:
        code = r"""
const assert = require("node:assert/strict");
const vm = require("node:vm");
const source = require("node:fs").readFileSync(0, "utf8");
const stubTimer = () => ({running: false, restart() { this.running = true; }, stop() { this.running = false; }});
const sounds = [];
const context = vm.createContext({
    dnd: true, menuOpen: false, open: false, ready: true, latest: null, ttlLeft: 0,
    pending: [], limit: 12, soundCue: {play(id) { sounds.push(id); }}, ttlCountdown: stubTimer(),
    NotificationUrgency: {Low: 0, Normal: 1, Critical: 2},
});
context.root = context;
const property = name => source.match(new RegExp("property bool " + name + ": ([^\\n]+)"))[1];
vm.runInContext(source.match(/    function isCritical\(message\) \{[\s\S]+?\n    \}/)[0], context);
vm.runInContext(source.match(/    function clearBanner\(\) \{[\s\S]+?\n    \}/)[0], context);
Object.defineProperty(context, "critical", {get: () => vm.runInContext(property("critical"), context)});
const shown = () => vm.runInContext(property("wanted"), context);
const notify = vm.runInContext("(" + source.match(/onNotification: (message => \{[\s\S]+?\n        \})/)[1] + ")", context);
const settle = handler => vm.runInContext(source.match(new RegExp(handler + ": ([^\\n]+)"))[1], context);

const alarm = {summary: "battery", urgency: 2};
notify(alarm);
assert.equal(context.latest, alarm, "a critical notice must break through DND");
assert.equal(shown(), true);
assert.equal(context.ttlCountdown.running, false, "a critical notice has no countdown");
assert.equal(context.ttlLeft, 1, "the Situation Command bar stays full for a critical notice");
assert.deepEqual(sounds, [], "an arriving notice plays no sound; sounds follow what the user does");

const chatter = {summary: "chatter", urgency: 1};
context.dnd = false;
notify(chatter);
assert.equal(context.latest, alarm, "a routine notice must not replace a critical banner");
assert.equal(chatter.tracked, true, "the routine notice still reaches the inbox");

context.menuOpen = true;
settle("onMenuOpenChanged");
assert.equal(context.latest, alarm, "opening a menu must keep the critical notice");
assert.equal(shown(), false, "the menu hides the banner while it is open");
context.menuOpen = false;
assert.equal(shown(), true, "the critical banner returns when the menu closes");
context.dnd = true;
settle("onDndChanged");
assert.equal(shown(), true, "turning on DND must keep the critical banner");

alarm.tracked = false;
assert.equal(shown(), false, "a critical notice leaves when its sender closes it");
assert.equal(context.critical, false);
context.dnd = false;
notify(chatter);
assert.equal(context.latest, chatter, "a closed critical notice must not block later banners");

const quiet = {summary: "sync", urgency: 0};
sounds.length = 0;
notify(quiet);
assert.equal(context.latest, quiet, "low urgency still shows a banner");
assert.deepEqual(sounds, [], "low urgency plays no sound");
"""
        result = run_node(code)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_only_critical_notices_without_a_deadline_stay_in_the_inbox(self) -> None:
        code = r"""
const assert = require("node:assert/strict");
const vm = require("node:vm");
const source = require("node:fs").readFileSync(0, "utf8");
const running = source.match(/delegate: Timer \{[\s\S]+?running: ([^\n]+)/)[1];
const context = vm.createContext({root: {isCritical: message => message?.urgency === 2}});
const expires = (expireTimeout, urgency, transient = false) =>
    vm.runInContext(running, Object.assign(context, {modelData: {expireTimeout, urgency, transient}}));
assert.equal(expires(-1, 1), true, "routine notices use the server deadline");
assert.equal(expires(-1, 0), true);
assert.equal(expires(-1, 2), false, "critical notices wait for the user");
assert.equal(expires(8000, 2), true, "an explicit sender deadline still applies");
assert.equal(expires(0, 1), false, "a zero timeout never expires");
assert.equal(expires(0, 1, true), true, "transient notices always expire");
"""
        result = run_node(code)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_banner_sits_inside_the_workspace_frame(self) -> None:
        source = SOURCE.read_text("utf-8")
        self.assertIn("anchors { top: true; right: true }", source)
        shell = qml_source(ROOT / "config/quickshell/shell.qml")
        self.assertIn("property real rightInset: dashboardState.active ? 0.1925 : 0.009", shell)
        self.assertEqual(shell.count("rightInset: root.rightInset"), 2)
        self.assertIn("right: Math.round(modelData.width * root.rightInset)", shell)
        self.assertIn("right: Math.round(root.edge * root.rightInset)", source)
        world = qml_source(ROOT / "config/quickshell/WorldTravel.qml")
        self.assertIn("(1 - 0.009 - rightInset)", world)
        self.assertIn("top: Math.round(root.edge * 0.035)", source)
        self.assertIn("topMargin: Math.round((screen?.width ?? 2560) * 0.035)", world)


    def test_situation_dismiss_clears_a_critical_banner_without_an_action(self) -> None:
        code = r"""
const assert = require("node:assert/strict");
const vm = require("node:vm");
const source = require("node:fs").readFileSync(0, "utf8");
const start = source.indexOf("    function dismiss(");
const banners = {critical: true, cleared: 0, clearBanner() { this.cleared++; }};
const context = vm.createContext({banners, bannerAction: null, ttlCountdown: {running: false, stop() { this.running = false; }}});
vm.runInContext(source.slice(start, source.indexOf("\n    }", start) + 6), context);
context.dismiss();
assert.equal(banners.cleared, 1, "Super+Shift+R must clear a critical banner that offers no action");
context.ttlCountdown.running = true;
context.dismiss();
assert.equal(banners.cleared, 1, "an explicit command is dismissed first and the critical banner stays");
banners.critical = false;
context.dismiss();
assert.equal(banners.cleared, 1, "a routine banner without an action is left to its countdown");
"""
        result = subprocess.run(["node", "-e", code], text=True, capture_output=True,
            input=qml_source(ROOT / "config/quickshell/SituationCommand.qml"))
        self.assertEqual(result.returncode, 0, result.stderr)


    def test_situation_command_stays_ready_for_a_critical_notice_under_dnd(self) -> None:
        shell = qml_source(ROOT / "config/quickshell/shell.qml")
        self.assertIn("!notifications.open && (!root.dnd || notifications.critical)", shell,
            "Super+R must run a critical notice's action while Do Not Disturb is on")
        fixture = qml_source(ROOT / "dev/tests/tst_NotificationCountdowns.qml")
        self.assertIn("(!banners.dnd || banners.critical)", fixture, "the QML fixture must mirror the shell gate")


if __name__ == "__main__":
    unittest.main()
