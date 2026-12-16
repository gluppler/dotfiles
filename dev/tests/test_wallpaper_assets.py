import base64
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
STYLES = ("Anniversary", "Classic", "Dream Drop", "Elaborate", "Melody", "ReMix", "Sleep", "Tres")


class StockWallpaperAssetsTests(unittest.TestCase):
    def test_catalog_pins_each_style_and_rando(self) -> None:
        catalog = (ROOT / "theme/kingdom-hearts/wallpapers.nix").read_text("utf-8")
        self.assertIn(
            "https://raw.githubusercontent.com/Televo/kingdom-hearts-recollection/"
            "3a712e83ecbb95e871109a52396d3fda8e7cc67a/Wallpapers",
            catalog,
        )
        names = re.findall(r'name = "([^"$]+)";', catalog)
        self.assertCountEqual(names, STYLES)
        hashes = re.findall(r'(style|rando) = "sha256-([^"]+)";', catalog)
        self.assertCountEqual([variant for variant, _ in hashes], ["style", "rando"] * len(STYLES))
        self.assertEqual(len({digest for _, digest in hashes}), len(hashes))
        for _, digest in hashes:
            self.assertEqual(len(base64.b64decode(digest, validate=True)), 32)


if __name__ == "__main__":
    unittest.main()
