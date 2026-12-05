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

        for name in ("21-smith-chart.html", "22-rf-and-em.html", "23-verilog-and-fpgas.html"):
            html = (ROOT / "library/electronics" / name).read_text("utf-8")
            ET.fromstring(html.split("\n", 1)[1])
            self.assertIn("<svg", html)
            self.assertIn("<math", html)
            self.assertIn("Sources", html)

        verilog_html = (ROOT / "library/electronics/23-verilog-and-fpgas.html").read_text("utf-8")
        self.assertNotIn("java", verilog_html.lower())
        self.assertIn("Logisim", verilog_html)


if __name__ == "__main__":
    unittest.main()
