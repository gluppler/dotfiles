import sys
import unittest
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent / "library/electronics-src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

import resistors
import page


class ResistorsTests(unittest.TestCase):
    def test_bridge_renders_with_motion(self) -> None:
        svg = resistors.bridge().svg()
        self.assertIn("<svg", svg)
        self.assertIn("flow", svg)
    def test_resistors_sections_and_motion(self) -> None:
        prev = page.CURRENT
        page.CURRENT = resistors
        try:
            secs = resistors.sections()
        finally:
            page.CURRENT = prev
        self.assertGreater(len(secs), 2)
        html = (Path(__file__).resolve().parent.parent / "library/electronics" / f"{resistors.NAME}.html").read_text("utf-8")
        self.assertIn("flow", html)


if __name__ == "__main__":
    unittest.main()
