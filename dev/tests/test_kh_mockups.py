import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import build_kh_mockups
import check_design

PALETTE = build_kh_mockups.parse_palette(ROOT / "theme/kingdom-hearts/palette.nix")
PAGES = build_kh_mockups.build_pages(PALETTE)


def scripts(html: str) -> str:
    return "\n".join(re.findall(r"<script>(.*?)</script>", html, re.S))


class KhMockupsTests(unittest.TestCase):
    def test_committed_mockups_match_the_builder(self) -> None:
        res = subprocess.run([sys.executable, "-B", str(ROOT / "tools/build_kh_mockups.py"), "--check"],
                             capture_output=True, text=True)
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)

    def test_every_page_passes_the_design_gate_as_a_flat_surface(self) -> None:
        for name, html in PAGES.items():
            self.assertEqual(check_design.html_violations(name, html), [], name)

    def test_pages_stay_offline_and_carry_the_recollection_wallpaper(self) -> None:
        for name in ("index.html", "system-a-title.html", "system-b-desktop.html"):
            html_text = (ROOT / "docs/mockups" / name).read_text("utf-8")
            low = html_text.lower()
            for banned in ('href="http', 'src="http', "<img", "data:image", "base64,", "file:///"):
                self.assertNotIn(banned, low, name)
            self.assertIn(PALETTE["surface0"], html_text, name)
            self.assertIn(f"--radius:{PALETTE['radius']}", html_text, name)
            self.assertIn("khGloveBob", html_text, name)
            self.assertIn("prefers-reduced-motion", html_text, name)
            if name != "index.html":
                self.assertIn("<svg", html_text, name)
                self.assertIn('class="kh-wallpaper"', html_text, name)
                self.assertIn(build_kh_mockups.REPO_WALLPAPER_BASE, html_text, name)
                self.assertIn("wp-select", html_text, name)

    def test_colours_and_type_come_from_the_palette(self) -> None:
        for name, html in PAGES.items():
            self.assertIn(f"--surface0:{PALETTE['surface0']};", html, name)
            self.assertIn(f"--radius:{PALETTE['radius']};", html, name)
            self.assertIn(f'local("{PALETTE["fontData"]}")', html, name)
            self.assertNotIn("__", re.sub(r"<script>.*?</script>", "", html, flags=re.S), name)

    def test_japanese_display_font_stays_offline_and_within_its_asset_budget(self) -> None:
        font = ROOT / "theme/kingdom-hearts/fonts/datascape-jp.woff2"
        self.assertEqual(font.read_bytes()[:4], b"wOF2")
        license_file = font.with_name("OFL-datascape-jp.txt")
        self.assertTrue(license_file.is_file())
        self.assertLessEqual(font.stat().st_size + license_file.stat().st_size, 48 * 1024)
        for html in PAGES.values():
            self.assertIn('url("../../theme/kingdom-hearts/fonts/datascape-jp.woff2")', html)

    def test_every_mockup_uses_one_display_family(self) -> None:
        for name, html in PAGES.items():
            css = html.split("<style>")[1].split("</style>")[0]
            self.assertEqual(set(re.findall(r"var\(--f-[a-z]+\)", css)), {"var(--f-kh)"}, name)
            self.assertEqual(css.count('font-family:"Kingdom Hearts Display"'), 2, name)
            self.assertIn("font-synthesis:none", css, name)
        for name, selector in (("system-a-title.html", ".console pre"), ("system-b-desktop.html", ".win pre"),
                               ("system-b-desktop.html", ".win footer"), ("system-b-desktop.html", ".desc code")):
            self.assertRegex(PAGES[name], re.escape(selector) + r"\{[^{}]*font:[^{}]*var\(--f-kh\)")

    def test_pages_link_each_other_and_mark_the_current_one(self) -> None:
        for name, html in PAGES.items():
            self.assertEqual(re.findall(r'<a href="([^"]+)" aria-current="page"', html), [name])
            for other in PAGES:
                self.assertIn(f'href="{other}"', html)

    def test_title_screens_follow_the_boot_order(self) -> None:
        html = PAGES["system-a-title.html"]
        self.assertEqual(re.findall(r'<div class="scene" data-scene="(\w+)"', html),
                         ["boot", "splash", "login", "start", "lock"])
        self.assertEqual(re.findall(r'href="system-a-title\.html#(\w+)"', PAGES["index.html"]),
                         ["boot", "splash", "login", "start", "lock"])
        self.assertEqual(re.findall(r'href="system-b-desktop\.html#(\w+)"', PAGES["index.html"]),
                         ["working", "pause"])
        self.assertIn("location.href='system-b-desktop.html'", html)
        self.assertIn("stopTimer", html)

    def test_browser_start_choices_have_existing_offline_destinations(self) -> None:
        for _, _, _, destination in build_kh_mockups.START_ENTRIES:
            with self.subTest(destination=destination):
                self.assertTrue((ROOT / "library" / destination).is_file())
                self.assertIn(f'href="../../library/{destination}"', PAGES["system-a-title.html"])

    @unittest.skipUnless(shutil.which("node"), "node is not installed")
    def test_page_scripts_parse(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            for name, html in PAGES.items():
                path = Path(tmp) / f"{name}.js"
                path.write_text(scripts(html), encoding="utf-8")
                res = subprocess.run(["node", "--check", str(path)], capture_output=True, text=True)
                self.assertEqual(res.returncode, 0, f"{name}: {res.stderr}")


if __name__ == "__main__":
    unittest.main()
