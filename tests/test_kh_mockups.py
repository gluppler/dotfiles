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
            self.assertNotIn('href="http', html_text.lower())
            self.assertNotIn('src="http', html_text.lower())
            self.assertNotIn("<img", html_text.lower())
            self.assertNotIn("kingdom hearts recollection", html_text.lower())
            self.assertIn(palette["surface0"], html_text)
            if name != "index.html":
                self.assertIn("<svg", html_text)

        sys_a = (ROOT / "docs/mockups/system-a-title.html").read_text("utf-8")
        self.assertIn(palette["lightCanvas"], sys_a)
        self.assertIn(palette["lightSelectBarStart"], sys_a)

        sys_b = (ROOT / "docs/mockups/system-b-desktop.html").read_text("utf-8")
        self.assertIn(palette["gaugeHpEmerald"], sys_b)
        self.assertIn(palette["gaugeMpCobalt"], sys_b)
        self.assertIn(palette["gaugeDriveCyan"], sys_b)
        self.assertTrue(re.search(r"DRIVE FORM", sys_b))


if __name__ == "__main__":
    unittest.main()
