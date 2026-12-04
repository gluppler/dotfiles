import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class HomeQuickshellTests(unittest.TestCase):
    def test_quickshell_ipc_palette_guard_and_no_hex(self) -> None:
        shell_src = (ROOT / "modules/home/quickshell/shell.qml").read_text("utf-8")
        self.assertIn("IpcHandler", shell_src)
        self.assertIn('target: "commandMenu"', shell_src)
        self.assertIn("paletteReady", shell_src)

        hex_re = re.compile(r"#[0-9a-fA-F]{6}\b")
        for qml in (ROOT / "modules/home/quickshell").glob("*.qml"):
            self.assertIsNone(hex_re.search(qml.read_text("utf-8")), f"hardcoded hex in {qml}")


if __name__ == "__main__":
    unittest.main()
