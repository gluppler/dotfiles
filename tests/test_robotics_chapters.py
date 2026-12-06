import subprocess
import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class RoboticsChaptersTests(unittest.TestCase):
    def test_expanded_robotics_chapters_build_xml_svg_math_and_quizzes(self) -> None:
        res = subprocess.run(
            [sys.executable, "-B", str(ROOT / "library/electronics-src/build.py"), "--check"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)

        contents_html = (ROOT / "library/electronics/00-contents.html").read_text("utf-8")
        for name in (
            "24-robotics-dynamics-control.html",
            "25-mobile-robotics-slam-planning.html",
            "26-robotics-actuation-realtime.html",
        ):
            html = (ROOT / "library/electronics" / name).read_text("utf-8")
            ET.fromstring(html.split("\n", 1)[1])
            self.assertIn("<svg", html)
            self.assertIn("<math", html)
            self.assertIn("Sources", html)
            self.assertIn('class="quiz"', html)
            self.assertIn(f'data-progress="{name}"', contents_html)


if __name__ == "__main__":
    unittest.main()
