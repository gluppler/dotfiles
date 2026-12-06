import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import build_kh_mockups


class KhMockupsTests(unittest.TestCase):
    def test_mockups_check_offline_palette_tokens_and_no_assets(self) -> None:
        res = subprocess.run(
            [sys.executable, "-B", str(ROOT / "tools/build_kh_mockups.py"), "--check"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)

        palette = build_kh_mockups.parse_palette(ROOT / "theme/kingdom-hearts/palette.nix")
        for name in ("index.html", "system-a-title.html", "system-b-desktop.html"):
            html_text = (ROOT / "docs/mockups" / name).read_text("utf-8")
            low = html_text.lower()
            self.assertNotIn('href="http', low)
            self.assertNotIn('src="http', low)
            self.assertNotIn("<img", low)
            self.assertNotIn("data:image", low)
            self.assertNotIn("base64,", low)
            self.assertNotIn("file:///", low)
            self.assertIn(palette["surface0"], html_text)
            self.assertIn(palette["fontMono"], html_text)
            self.assertIn(palette["fontMonoFallback"], html_text)
            self.assertIn(f"border-radius: {palette['radius']}px", html_text)
            self.assertIn("khGloveBob", html_text)
            self.assertIn("prefers-reduced-motion", html_text)
            if name != "index.html":
                self.assertIn("<svg", html_text)
                self.assertIn('class="kh-wallpaper"', html_text)
                self.assertIn(build_kh_mockups.REPO_WALLPAPER_BASE, html_text)
                self.assertIn("wp-select", html_text)

        sys_a = (ROOT / "docs/mockups/system-a-title.html").read_text("utf-8")
        for token in (
            palette["lightCanvas"],
            palette["lightSelectBarStart"],
            "NIXOS · NIRI",
            "Plymouth",
            "WAYLAND GREETER",
            "OFFLINE PORTAL",
            'x="940" y="34" text-anchor="end"',
            "L 42,11 C 46,11 46,16 42,16",
            ".hidden { display: none; }",
        ):
            self.assertIn(token, sys_a)

        sys_b = (ROOT / "docs/mockups/system-b-desktop.html").read_text("utf-8")
        for token in (
            palette["gaugeHpEmerald"],
            palette["gaugeMpCobalt"],
            palette["gaugeDriveCyan"],
            "khChecker",
            "L 42,11 C 46,11 46,16 42,16",
            "COMMAND",
            "DRIVE FORM",
            "Mod+R",
            "PAUSE MENU",
            "Key Map",
        ):
            self.assertIn(token, sys_b)
        self.assertTrue(re.search(r"cycleDrive", sys_b))


if __name__ == "__main__":
    unittest.main()
