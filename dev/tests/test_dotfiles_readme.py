import re
import struct
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
README = (ROOT / "README.md").read_text()


class DotfilesReadmeTests(unittest.TestCase):
    def test_keyboard_guide_and_local_links(self):
        guide = "docs/guides/keyboard.md"
        self.assertIn(f"]({guide})", README)
        for document in (ROOT / "README.md", ROOT / guide):
            for link in re.findall(r"\]\(([^)]+)\)", document.read_text()):
                path, _, anchor = link.partition("#")
                if "://" in path:
                    continue
                with self.subTest(document=document.name, link=link):
                    target = (document.parent / path).resolve() if path else document
                    self.assertTrue(target.is_relative_to(ROOT) and target.exists())
                    if anchor:
                        headings = re.findall(r"^#+ (.+)$", target.read_text(), re.MULTILINE)
                        self.assertIn(anchor, {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings})

    def test_gallery_uses_full_resolution_installed_desktop_pngs(self):
        images = re.findall(r"!\[[^\]]+\]\(([^)]+)\)", README)
        self.assertTrue(images)
        self.assertEqual(images[0], "docs/images/workspace-x86.png")
        self.assertEqual(len(images), len(set(images)))
        for image in images:
            with self.subTest(image=image):
                self.assertRegex(image, r"^docs/images/[\w-]+-x86\.png$")
                with (ROOT / image).open("rb") as source:
                    self.assertEqual(source.read(16), b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
                    self.assertEqual(struct.unpack(">II", source.read(8)), (2560, 1440))
