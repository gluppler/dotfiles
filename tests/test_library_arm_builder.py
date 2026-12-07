from __future__ import annotations

import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ARM = ROOT / "library" / "arm-reference"


class ArmReferenceBuilderTests(unittest.TestCase):
    def test_pages_match_the_builder(self) -> None:
        run = subprocess.run([sys.executable, "-B", "build.py", "--check"], cwd=ROOT / "library" / "arm-src",
                             capture_output=True, text=True, timeout=300)
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)

    def test_every_depth_links_back_to_the_library(self) -> None:
        for page, href in (("index.html", "../index.html"), ("latest_aarch64/adc.html", "../../index.html")):
            text = (ARM / page).read_text()
            self.assertIn(f'<a class="site" href="{href}">Library</a>', text, page)
            self.assertTrue((ARM / page).parent.joinpath(href).resolve().samefile(ROOT / "library" / "index.html"))


if __name__ == "__main__":
    unittest.main()
