import json
import os
import re
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class HomeQuickshellTests(unittest.TestCase):
    def test_pause_menu_suspend_requires_successful_lock(self) -> None:
        pause = (ROOT / "modules/home/quickshell/PauseMenu.qml").read_text("utf-8")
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
        shell_src = (ROOT / "modules/home/quickshell/shell.qml").read_text("utf-8")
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
            "active: root.paletteReady && compositorAdapter.commandMenuOpen",
            "active: root.paletteReady && root.pauseMenuOpen",
            "backgrounds/kingdom-hearts/active.jpg",
        ):
            self.assertIn(token, shell_src)

        notif_src = (ROOT / "modules/home/quickshell/Notifications.qml").read_text("utf-8")
        for token in ("NotificationServer", "workstation-notifications", "trackedNotifications", "dnd", "soundCue"):
            self.assertIn(token, notif_src)

        sound_src = (ROOT / "modules/home/quickshell/SoundCue.qml").read_text("utf-8")
        for token in ("canberra-gtk-play", "muted", "function play"):
            self.assertIn(token, sound_src)

        sit_src = (ROOT / "modules/home/quickshell/SituationCommand.qml").read_text("utf-8")
        for token in ("workstation-situation", "Loader {", "function trigger()", "function dismiss()", "function push("):
            self.assertIn(token, sit_src)

        menu_src = (ROOT / "modules/home/quickshell/CommandMenu.qml").read_text("utf-8")
        for token in (
            '["foot", "-e", "yazi"]',
            '["foot", "-e", "tmux"]',
            "forceActiveFocus()",
            "gloveCursor",
            "lightCanvas",
            "lightTextActive",
            "lightSelectBarStart",
            "COMMAND",
        ):
            self.assertIn(token, menu_src)

        hud_src = (ROOT / "modules/home/quickshell/HudGauges.qml").read_text("utf-8")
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
            "DRIVE FORM",
            "bevelGrad",
            "width: 360",
            "height: 160",
        ):
            self.assertIn(token, hud_src)
        self.assertIn("implicitWidth: 360", shell_src)
        self.assertIn("implicitHeight: 160", shell_src)
        self.assertNotIn("Timer {", hud_src)
        self.assertNotIn("Timer {", shell_src)

        pause_src = (ROOT / "modules/home/quickshell/PauseMenu.qml").read_text("utf-8")
        for token in ("pendingConfirmIndex", "swaylock", "systemctl", "forceActiveFocus()", "Key Map", "keyMapOpen", "pauseGloveCursor"):
            self.assertIn(token, pause_src)

        hex_re = re.compile(r"#[0-9a-fA-F]{6}\b")
        for qml in (ROOT / "modules/home/quickshell").glob("*.qml"):
            self.assertIsNone(hex_re.search(qml.read_text("utf-8")), f"hardcoded hex in {qml}")


if __name__ == "__main__":
    unittest.main()
