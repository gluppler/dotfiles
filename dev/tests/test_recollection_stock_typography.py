import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class ReCollectionStockTypographyTests(unittest.TestCase):
    def test_recollection_fonts_are_wired_into_common_system_profile(self) -> None:
        profile = (ROOT / "modules/system/base.nix").read_text("utf-8")
        package = (ROOT / "pkgs/recollection-stock-typography/default.nix").read_text("utf-8")
        theme = (ROOT / "theme/kingdom-hearts/default.nix").read_text("utf-8")
        self.assertIn("fonts.packages = [ (pkgs.callPackage ../../pkgs/recollection-stock-typography", profile)
        self.assertIn("fontMenu fontGummi fontData fontTitle", profile)
        self.assertIn('accept = [ "Datascape JP" "Noto Sans CJK JP" ]', profile)
        self.assertIn('"Datascape JP"', theme)
        self.assertEqual(package.count("sha256-"), 7)
        self.assertIn("datascape-jp.woff2", package)
        self.assertIn("OFL-datascape-jp.txt", package)

    def test_stock_japanese_display_text_uses_installed_glyphs(self) -> None:
        try:
            from fontTools.ttLib import TTFont
        except ImportError:
            self.skipTest("fontTools is required for the glyph coverage check")
        with TTFont(ROOT / "theme/kingdom-hearts/fonts/datascape-jp.woff2") as font:
            self.assertEqual(font["name"].getBestFamilyName(), "Datascape JP")
            available = font.getBestCmap()
            for space in " \u00a0\u3000":
                with self.subTest(space=ord(space)):
                    self.assertIn(ord(space), available)
                    glyph = available[ord(space)]
                    self.assertEqual(font["glyf"][glyph].numberOfContours, 0)
                    self.assertGreater(font["hmtx"][glyph][0], 0)
        with self.subTest(text="Japanese typing examples"):
            self.assertEqual([c for c in "ひらがなカタカナ漢字" if ord(c) not in available], [])
        files = sorted((ROOT / "config/quickshell").glob("*.qml"))
        files.append(ROOT / "config/language/en.json")
        files.extend(ROOT / name for name in ("modules/system/kh-boot.nix", "modules/system/vpn.nix"))
        for file in files:
            with self.subTest(file=file.relative_to(ROOT)):
                chars = set(re.findall(r"[←↑→↓\u3000-\u30ff\u3400-\u9fff]", file.read_text("utf-8")))
                self.assertEqual(sorted(c for c in chars if ord(c) not in available), [])
