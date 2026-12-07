import sys
import unittest
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent / "library/electronics-src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

import parts_figs


class PartsFigsTests(unittest.TestCase):
    def test_sevenseg_fig_renders_with_motion(self) -> None:
        svg = parts_figs.sevenseg_fig().svg()
        self.assertIn("<svg", svg)
        self.assertIn("phase", svg)


if __name__ == "__main__":
    unittest.main()
