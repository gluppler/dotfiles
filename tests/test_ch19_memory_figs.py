import sys
import unittest
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent / "library/electronics-src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

import memory_figs


class MemoryFigsTests(unittest.TestCase):
    def test_sram_fig_renders_with_motion(self) -> None:
        svg = memory_figs.sram_fig().svg()
        self.assertIn("<svg", svg)
        self.assertIn("flow", svg)


if __name__ == "__main__":
    unittest.main()
