import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]


class CommandMenuTests(unittest.TestCase):
    def test_launcher_routes_to_its_output_and_releases_keyboard(self):
        shell = (ROOT / "config/quickshell/shell.qml").read_text()
        for binding in (
            'outputName: root.commandScreen?.name ?? ""',
            "WlrLayershell.keyboardFocus: compositorAdapter.commandMenuOpen ? WlrKeyboardFocus.Exclusive : WlrKeyboardFocus.None",
            "onPauseRequested: root.togglePauseMenu(root.commandScreen)",
            'onDriveFormRequested: root.togglePauseMenu(root.commandScreen, "Drive Forms")',
        ):
            self.assertIn(binding, shell)
        adapter = (ROOT / "config/niri/Adapter.qml").read_text()
        self.assertIn("return _exec(JSON.stringify({OpenOverview: {}}))", adapter)

    def test_flake_runs_the_real_component_at_each_desktop_scale(self):
        checks = (ROOT / "dev/nixos-checks.nix").read_text()
        scales = checks.split("for scale in 1 1.25 1.5; do", 1)[1].split("done", 1)[0]
        self.assertIn('QT_SCALE_FACTOR="$scale" python3 -IB dev/tests/command-menu-input.py config/quickshell', scales)
