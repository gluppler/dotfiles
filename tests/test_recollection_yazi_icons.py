import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class ReCollectionYaziIconTests(unittest.TestCase):
    def test_yazi_file_icons_use_pinned_recollection_art(self) -> None:
        icon_data = (ROOT / "config/yazi/recollection-icons.json").read_text("utf-8")
        icons = json.loads(icon_data)
        self.assertEqual({len(icon["glyph"]) for icon in icons.values()}, {1})
        self.assertEqual(len({icon["glyph"] for icon in icons.values()}), len(icons))
        self.assertTrue(all(icon["hash"].startswith("sha256-") for icon in icons.values()))
        self.assertTrue(all("/579980371785c1d382e7d38098f86667dc3a0cba/" in icon["url"] for icon in icons.values()))
        exts = [ext for icon in icons.values() for ext in icon["extensions"]]
        self.assertEqual(len(exts), len(set(exts)))
        config = (ROOT / "modules/home/apps/yazi.nix").read_text("utf-8")
        self.assertIn('iconStyle icons.folder // { "if" = "dir"; }', config)
        self.assertIn('iconStyle icons.file // { "if" = "!dir"; }', config)
        self.assertNotIn("nerd-fonts", config)


if __name__ == "__main__":
    unittest.main()
