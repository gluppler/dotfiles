import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIBRARY = ROOT / "library"

TOPIC_DIRS = (
    "assembly-reference",
    "embedded-reference",
    "hardware-optimization-reference",
    "kicad-reference",
    "neovim-reference",
    "nixos-reference",
    "python-reference",
    "security-hardening-reference",
    "shell-reference",
    "systemd-network-reference",
    "wayland-desktop-reference",
    "zephyr-reference",
)

CORE_DIRS = (
    "arm-reference",
    "c-reference",
    "cpp-reference",
    "go-reference",
    "rust-reference",
    "electronics",
    "secret-knowledge",
)


class LibraryNotesBuilderTests(unittest.TestCase):
    def test_notes_builder_check_and_no_legacy_reference_dir(self) -> None:
        self.assertFalse((LIBRARY / "reference").exists(), "legacy library/reference/ still exists")
        proc = subprocess.run(
            [sys.executable, "-B", str(LIBRARY / "notes-src/build.py"), "--check"],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)

    def test_all_top_level_reference_dirs_linked_and_offline_clean(self) -> None:
        root_index = (LIBRARY / "index.html").read_text("utf-8")
        for d in TOPIC_DIRS:
            idx = LIBRARY / d / "index.html"
            self.assertTrue(idx.is_file(), f"missing {idx}")
            self.assertIn(f"{d}/index.html", root_index)

        for d in CORE_DIRS:
            self.assertIn(f"{d}/", root_index)

        ext_re = re.compile(r'(?:href|src)="https?://', re.IGNORECASE)
        href_re = re.compile(r'href="([^"#]+)(?:#[^"]*)?"')
        pages = [LIBRARY / "index.html"]
        for d in TOPIC_DIRS:
            pages.extend((LIBRARY / d).glob("*.html"))

        for page in pages:
            text = page.read_text("utf-8")
            self.assertIn("Michroma", text)
            self.assertIn("Content-Security-Policy", text)
            self.assertIsNone(ext_re.search(text), f"external link in {page}")
            for target in href_re.findall(text):
                if target.startswith(("mailto:", "data:")):
                    continue
                resolved = (page.parent / target).resolve()
                self.assertTrue(resolved.exists(), f"broken href {target} in {page}")


if __name__ == "__main__":
    unittest.main()
