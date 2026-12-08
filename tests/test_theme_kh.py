import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

CANONICAL_HEX = (
    "#10182b",
    "#18233c",
    "#202d4a",
    "#263553",
    "#334b78",
    "#f3f1e8",
    "#fff5cd",
    "#f4cf70",
    "#c5a659",
    "#76b5ed",
    "#46d66d",
    "#3b82f6",
    "#38bdf8",
    "#ef4444",
    "#2b395c",
    "#6d7ea8",
    "#f8f9fb",
    "#d2dce2",
    "#181923",
    "#6ab0f3",
    "#ffaa33",
    "#d7e2ef",
)


class ThemeKhTests(unittest.TestCase):
    def test_palette_defines_canonical_colors(self) -> None:
        src = (ROOT / "theme/kingdom-hearts/palette.nix").read_text("utf-8")
        for color in CANONICAL_HEX:
            self.assertIn(color, src)
        self.assertIn('fontMono = "OpenMono Nerd";', src)
        for font_tok in ("Symbols Nerd Font Mono", "KHMenu", "KHGummi", "KHTitle", "KHData"):
            self.assertIn(font_tok, src)


if __name__ == "__main__":
    unittest.main()
