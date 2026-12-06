import subprocess
import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class ElectronicsAdvancedTests(unittest.TestCase):
    def test_advanced_chapters_build_check_svg_math_sources_and_no_java(self) -> None:
        res = subprocess.run(
            [sys.executable, "-B", str(ROOT / "library/electronics-src/build.py"), "--check"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)

        for name in (
            "01-symbols.html",
            "11-badges.html",
            "21-smith-chart.html",
            "22-rf-and-em.html",
            "23-verilog-and-fpgas.html",
        ):
            html = (ROOT / "library/electronics" / name).read_text("utf-8")
            ET.fromstring(html.split("\n", 1)[1])

        for name in ("21-smith-chart.html", "22-rf-and-em.html", "23-verilog-and-fpgas.html"):
            html = (ROOT / "library/electronics" / name).read_text("utf-8")
            self.assertIn("<svg", html)
            self.assertIn("<math", html)
            self.assertIn("Sources", html)

        for name in ("06-digital.html", "23-verilog-and-fpgas.html"):
            html = (ROOT / "library/electronics" / name).read_text("utf-8")
            self.assertNotIn("java", html.lower())

        verilog_html = (ROOT / "library/electronics/23-verilog-and-fpgas.html").read_text("utf-8")
        self.assertIn("Logisim", verilog_html)

    def test_notes_topics_build_check_and_new_reference_dirs(self) -> None:
        res = subprocess.run(
            [sys.executable, "-B", str(ROOT / "library/notes-src/build.py"), "--check"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)

        index_html = (ROOT / "library/index.html").read_text("utf-8")
        for topic_dir in (
            "boards-and-cyberdecks-reference",
            "ports-cables-wireless-reference",
            "hardware-hacking-reference",
            "computer-architecture-reference",
            "system-design-reference",
        ):
            self.assertTrue((ROOT / "library" / topic_dir / "index.html").is_file(), topic_dir)
            self.assertIn(f"{topic_dir}/index.html", index_html)


if __name__ == "__main__":
    unittest.main()
