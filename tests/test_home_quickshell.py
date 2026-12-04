import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class HomeQuickshellTests(unittest.TestCase):
    def test_quickshell_loader_components_focus_and_no_hex(self) -> None:
        shell_src = (ROOT / "modules/home/quickshell/shell.qml").read_text("utf-8")
        for token in (
            "IpcHandler",
            'target: "commandMenu"',
            'target: "pauseMenu"',
            'target: "lockOn"',
            "paletteReady",
            "pauseMenuOpen",
            "Component {",
            "WlrLayershell.keyboardFocus",
            "active: root.paletteReady && compositorAdapter.commandMenuOpen",
            "active: root.paletteReady && root.pauseMenuOpen",
        ):
            self.assertIn(token, shell_src)

        menu_src = (ROOT / "modules/home/quickshell/CommandMenu.qml").read_text("utf-8")
        for token in (
            '["foot", "-e", "yazi"]',
            '["foot", "-e", "tmux"]',
            "forceActiveFocus()",
            "lightCursorGlow",
            "COMMAND",
        ):
            self.assertIn(token, menu_src)

        hud_src = (ROOT / "modules/home/quickshell/HudGauges.qml").read_text("utf-8")
        for token in ("adapter.driveGauge", "gaugeHpEmerald", "gaugeMpCobalt", "gaugeDriveCyan"):
            self.assertIn(token, hud_src)

        pause_src = (ROOT / "modules/home/quickshell/PauseMenu.qml").read_text("utf-8")
        for token in ("pendingConfirmIndex", "swaylock", "systemctl", "forceActiveFocus()"):
            self.assertIn(token, pause_src)

        hex_re = re.compile(r"#[0-9a-fA-F]{6}\b")
        for qml in (ROOT / "modules/home/quickshell").glob("*.qml"):
            self.assertIsNone(hex_re.search(qml.read_text("utf-8")), f"hardcoded hex in {qml}")


if __name__ == "__main__":
    unittest.main()
