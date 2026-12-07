import sys
import unittest
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent / "library/electronics-src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

import ics_figs
import page
import ics
import ics_tail


class IcsFigsTests(unittest.TestCase):
    def test_mcu_fig_renders_with_motion(self) -> None:
        svg = ics_figs.mcu_fig().svg()
        self.assertIn("<svg", svg)
        self.assertIn("flow", svg)
    def test_sections_tail_non_empty(self) -> None:
        prev = page.CURRENT
        page.CURRENT = ics
        try:
            tail = ics_tail.sections_tail()
        finally:
            page.CURRENT = prev
        self.assertGreater(len(tail), 0)


if __name__ == "__main__":
    unittest.main()
