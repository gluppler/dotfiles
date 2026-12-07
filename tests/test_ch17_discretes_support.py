import sys
import unittest
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent / "library/electronics-src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

import discretes_figs
import page
import discretes
import discretes_tail


class DiscretesFigsTests(unittest.TestCase):
    def test_zener_tvs_renders_with_motion(self) -> None:
        svg = discretes_figs.zener_tvs().svg()
        self.assertIn("<svg", svg)
        self.assertIn("flow", svg)
    def test_sections_tail_non_empty(self) -> None:
        prev = page.CURRENT
        page.CURRENT = discretes
        try:
            tail = discretes_tail.sections_tail()
        finally:
            page.CURRENT = prev
        self.assertGreater(len(tail), 0)


if __name__ == "__main__":
    unittest.main()
