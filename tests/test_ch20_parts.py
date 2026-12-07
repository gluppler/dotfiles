import sys
import unittest
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent / "library/electronics-src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

import parts
import page


class PartsTests(unittest.TestCase):
    def test_parts_sections_and_motion(self) -> None:
        prev = page.CURRENT
        page.CURRENT = parts
        try:
            secs = parts.sections()
        finally:
            page.CURRENT = prev
        self.assertGreater(len(secs), 2)
        html = (Path(__file__).resolve().parent.parent / "library/electronics" / f"{parts.NAME}.html").read_text("utf-8")
        self.assertIn("@keyframes", html)


if __name__ == "__main__":
    unittest.main()
