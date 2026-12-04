import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

ADAPTER_PROPERTIES = (
    "compositorName",
    "activeWorkspace",
    "workspaces",
    "focusedWindowTitle",
    "windows",
    "driveGauge",
    "commandMenuOpen",
    "lockOnTargetId",
)

ADAPTER_METHODS = (
    "focusWorkspace",
    "focusWindow",
    "spawnCommand",
    "toggleCommandMenu",
    "cycleTarget",
)


class CompositorNiriTests(unittest.TestCase):
    def test_niri_adapter_matches_contract_events_queue_and_no_hex(self) -> None:
        src = (ROOT / "modules/home/compositor/niri/Adapter.qml").read_text("utf-8")
        self.assertIn('compositorName: "niri"', src)
        for prop in ADAPTER_PROPERTIES:
            self.assertRegex(src, rf"\bproperty\s+\S+\s+{prop}:")
        for method in ADAPTER_METHODS:
            self.assertRegex(src, rf"\bfunction\s+{method}\s*\(")
        for token in ("WindowOpenedOrChanged", "WindowClosed", "_actionQueue", "_reconnectTimer"):
            self.assertIn(token, src)
        self.assertIsNone(re.search(r"#[0-9a-fA-F]{6}\b", src))


if __name__ == "__main__":
    unittest.main()
