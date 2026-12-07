import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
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
            for token in ("surface0", "fontMono", "fontMonoFallback"):
                self.assertIn(PALETTE[token], html_text, name)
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
            for key in ("fontMenu", "fontTitle", "fontData", "fontUi", "fontMono", "fontMonoFallback"):
                self.assertIn(f'"{PALETTE[key]}"', html, f"{name} {key}")
            self.assertNotIn("__", re.sub(r"<script>.*?</script>", "", html, flags=re.S), name)

    def test_pages_link_each_other_and_mark_the_current_one(self) -> None:
        for name, html in PAGES.items():
            self.assertEqual(re.findall(r'<a href="([^"]+)" aria-current="page"', html), [name])
            for other in PAGES:
                self.assertIn(f'href="{other}"', html)

    def test_title_screens_follow_the_boot_order(self) -> None:
        html = PAGES["system-a-title.html"]
        self.assertEqual(re.findall(r'data-scene="(\w+)"', html), ["boot", "splash", "login", "start"])
        self.assertIn("location.href='system-b-desktop.html'", html)
        self.assertIn("stopTimer", html)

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
