import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import check_design


class DesignQualityChecklistTests(unittest.TestCase):
    def test_qc_checklist_wired_into_all_peers_and_decisions(self) -> None:
        checklist = ROOT / "docs/engineering/design-quality-checklist.md"
        self.assertTrue(checklist.is_file())
        ck_text = checklist.read_text("utf-8")
        for token in (
            "Decision 0022",
            "Dynamic, Purposeful Animations",
            "Charter A12",
            "Re:Collection",
            "in3d_advanced.py",
        ):
            self.assertIn(token, ck_text)

        decisions = (ROOT / "docs/decisions.md").read_text("utf-8")
        self.assertIn("0022 — Universal design & library quality control gate", decisions)

        loop_doc = (ROOT / "docs/engineering/autonomous-loop.md").read_text("utf-8")
        self.assertIn("design-quality-checklist.md", loop_doc)

        for peer_doc in ("AGENTS.md", "GEMINI.md", "CLAUDE.md"):
            txt = (ROOT / peer_doc).read_text("utf-8")
            self.assertIn("design-quality-checklist.md", txt, peer_doc)
            self.assertIn("0022", txt, peer_doc)

    def test_advanced_chapters_have_animations_and_justified_3d(self) -> None:
        chapters = (
            "21-smith-chart.html",
            "22-rf-and-em.html",
            "23-verilog-and-fpgas.html",
            "24-robotics-dynamics-control.html",
            "25-mobile-robotics-slam-planning.html",
            "26-robotics-actuation-realtime.html",
        )
        for name in chapters:
            html_text = (ROOT / "library/electronics" / name).read_text("utf-8")
            self.assertIn("@keyframes", html_text, f"missing @keyframes animation in {name}")
            self.assertIn('class="v3d"', html_text, f"missing justified 3D figure in {name}")
            self.assertIn("script-src 'sha256-", html_text, f"missing CSP script hash in {name}")

    def test_mockups_and_quickshell_enforce_motion_and_wallpapers(self) -> None:
        for name in ("system-a-title.html", "system-b-desktop.html"):
            html_text = (ROOT / "docs/mockups" / name).read_text("utf-8")
            self.assertIn('class="kh-wallpaper"', html_text, name)
            self.assertIn("khGloveBob", html_text, name)
            self.assertIn("prefers-reduced-motion", html_text, name)
            self.assertIn("L 42,11 C 46,11 46,16 42,16", html_text, name)

        hud = (ROOT / "modules/home/quickshell/HudGauges.qml").read_text("utf-8")
        for token in ("animatedHp", "animatedMp", "animatedDrive", "Behavior on", "NumberAnimation"):
            self.assertIn(token, hud)
        self.assertNotIn("Timer {", hud)

        cmd = (ROOT / "modules/home/quickshell/CommandMenu.qml").read_text("utf-8")
        self.assertIn("SequentialAnimation", cmd)
        self.assertNotIn("Timer {", cmd)

        pause = (ROOT / "modules/home/quickshell/PauseMenu.qml").read_text("utf-8")
        self.assertIn("SequentialAnimation", pause)
        self.assertNotIn("Timer {", pause)

        sit = (ROOT / "modules/home/quickshell/SituationCommand.qml").read_text("utf-8")
        for token in ("gaugeHpEmerald", "NumberAnimation", "SequentialAnimation"):
            self.assertIn(token, sit)

        hex_re = re.compile(r"#[0-9a-fA-F]{6}\b")
        for qml in (ROOT / "modules/home/quickshell").glob("*.qml"):
            self.assertIsNone(hex_re.search(qml.read_text("utf-8")), f"hardcoded hex in {qml}")

    def test_chapters_13_to_20_meet_animated_figure_gate(self) -> None:
        manifest = json.loads((ROOT / "docs/engineering/design-quality.json").read_text("utf-8"))
        remaining_24c = [
            entry.get("path") for entry in manifest.get("pending", [])
            if entry.get("task") == "phase-24c-library-chapter-motion"
        ]
        self.assertEqual(remaining_24c, [])

        chapters = (
            "library/electronics/13-transmission-lines.html",
            "library/electronics/14-resistors.html",
            "library/electronics/15-capacitors.html",
            "library/electronics/16-inductors.html",
            "library/electronics/17-discretes.html",
            "library/electronics/18-ics.html",
            "library/electronics/19-memory.html",
            "library/electronics/20-parts.html",
        )
        for rel in chapters:
            html_text = (ROOT / rel).read_text("utf-8")
            self.assertEqual(check_design.chapter_violations(rel, html_text, 0.25), [], rel)


if __name__ == "__main__":
    unittest.main()
