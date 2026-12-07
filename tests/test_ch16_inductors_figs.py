import sys
import unittest
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent / "library/electronics-src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

import inductors_figs


class InductorsFigsTests(unittest.TestCase):
    def test_fields_renders_with_motion(self) -> None:
        svg = inductors_figs.fields().svg()
        self.assertIn("<svg", svg)
        self.assertIn("flux", svg)


if __name__ == "__main__":
    unittest.main()
