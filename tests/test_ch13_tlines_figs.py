import sys
import unittest
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent / "library/electronics-src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

import tlines_figs


class TlinesFigsTests(unittest.TestCase):
    def test_ladder_renders_with_motion(self) -> None:
        svg = tlines_figs.ladder().svg()
        self.assertIn("<svg", svg)
        self.assertIn("flow", svg)


if __name__ == "__main__":
    unittest.main()
