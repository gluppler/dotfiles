import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class WorkspaceChromeTests(unittest.TestCase):
    def test_native_status_rail_uses_the_reference_viewport_width(self):
        preview = (ROOT / "docs/mockups/system-b-desktop.html").read_text(encoding="utf-8")
        shell = (ROOT / "config/quickshell/shell.qml").read_text(encoding="utf-8")
        css_width = float(re.search(r"\.telemetry\{[^}]*width:([0-9.]+)cqw", preview)[1])
        native_width = float(re.search(
            r'implicitWidth: Math\.round\(modelData\.width \* ([0-9.]+)\)'
            r'[^}]*"workstation-status-rail"', shell
        )[1])
        for width in (2560, 2048, 1707):
            with self.subTest(width=width):
                self.assertEqual(round(width * css_width / 100), round(width * native_width))

    def test_multiple_outputs_share_the_metrics_object(self):
        shell = (ROOT / "config/quickshell/shell.qml").read_text(encoding="utf-8")
        panel = (ROOT / "config/quickshell/WorkspaceStatus.qml").read_text(encoding="utf-8")
        metrics = (ROOT / "config/quickshell/WorkspaceMetrics.qml").read_text(encoding="utf-8")
        self.assertEqual(shell.count("WorkspaceMetrics {"), 1)
        self.assertIn("metrics: workspaceMetrics", shell)
        self.assertNotIn("FileView {", panel)
        self.assertNotIn("onNowChanged:", metrics)
        self.assertEqual(metrics.count("Timer {"), 1)
        self.assertIn("repeat: false", metrics)
        self.assertIn("cpuFollowUp.restart()", metrics)
        self.assertIn("cpuFollowUp.stop()", metrics)
        self.assertIn('target: "workspaceStatus"', shell)

    def test_visible_panels_use_output_geometry_and_reserve_edges_separately(self):
        shell = (ROOT / "config/quickshell/shell.qml").read_text(encoding="utf-8")
        for panel in ("workstation-top-bar", "workstation-status-rail"):
            visible = re.search(
                r'PanelWindow \{(?:(?!PanelWindow).)*WlrLayershell.namespace: "' + panel + '"',
                shell, re.S
            )
            self.assertIsNotNone(visible, panel)
            self.assertIn("exclusionMode: ExclusionMode.Ignore", visible[0])
        self.assertIn("exclusiveZone: topBar.implicitHeight + topBar.margins.top", shell)
        self.assertIn("exclusiveZone: statusRail.implicitWidth + statusRail.margins.right", shell)
        self.assertIn("mask: Region {}", shell)

    def test_workspace_bar_follows_the_output_owning_it(self):
        shell = (ROOT / "config/quickshell/shell.qml").read_text(encoding="utf-8")
        bar = (ROOT / "config/quickshell/WorkspaceBar.qml").read_text(encoding="utf-8")
        self.assertIn("outputName: modelData.name", shell)
        self.assertIn("activeWorkspaceOn(outputName)", bar)
        self.assertIn("focusWorkspaceOn(root.outputName, workspaceKey.number)", bar)

    def test_status_gauges_follow_their_own_output(self):
        shell = (ROOT / "config/quickshell/shell.qml").read_text(encoding="utf-8")
        hud = (ROOT / "config/quickshell/HudGauges.qml").read_text(encoding="utf-8")
        self.assertIn("workspaceIndex: compositorAdapter.activeWorkspaceOn(modelData.name)", shell)
        self.assertIn("root.workspaceIndex", hud)
        self.assertNotIn("adapter.activeWorkspace", hud)
