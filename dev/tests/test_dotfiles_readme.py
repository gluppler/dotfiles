import hashlib
import json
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

    def test_gallery_uses_full_resolution_desktop_pngs(self):
        images = re.findall(r"!\[[^\]]+\]\(([^)]+)\)", README)
        views = (
            "workspace", "fastfetch", "sign-in", "splash", "idle", "lock",
            "wallpaper", "yazi", "command-menu", "packages", "pause", "media",
            "librewolf", "web-search", "islands", "world-travel", "notifications",
        )
        self.assertEqual(images, [f"docs/images/{view}-x86.png" for view in views])
        for image in images:
            with self.subTest(image=image):
                self.assertRegex(image, r"^docs/images/[\w-]+-x86\.png$")
                self.assertIn(f"]({image})]({image})", README)
                with (ROOT / image).open("rb") as source:
                    self.assertEqual(source.read(16), b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
                    size = (3840, 2160) if image == "docs/images/splash-x86.png" else (2560, 1440)
                    self.assertEqual(struct.unpack(">II", source.read(8)), size)

    def test_gallery_matches_the_recorded_capture(self):
        directory = ROOT / "docs/images"
        record = json.loads((directory / "captures.json").read_text())
        guide = (ROOT / "dev/README.md").read_text()
        self.assertRegex(record["revision"], r"^[0-9a-f]{40}$")
        self.assertIn(record["revision"], guide)
        self.assertIn(record["revision"][:9], README)
        self.assertRegex(record["flake_lock_sha256"], r"^[0-9a-f]{64}$")
        self.assertRegex(record["generation"], r"^/nix/store/[0-9a-z]{32}-nixos-system-[^/\s]+$")
        self.assertRegex(record["home_generation"], r"^/nix/store/[0-9a-z]{32}-home-manager-generation$")
        for generation in ("generation", "home_generation"):
            self.assertIn(record[generation], guide)
        paths = {path.name for path in directory.glob("*.png")}
        self.assertEqual(paths, set(record["sha256"]))
        sources = record["sources"]
        self.assertCountEqual(paths, [name for group in sources.values() for name in group])
        self.assertEqual(sources["sddm-test-mode"], ["sign-in-x86.png"])
        self.assertEqual(sources["plymouth-renderer"], ["splash-x86.png"])
        self.assertEqual(record["plymouth"]["frame"], "3840x2160/title.png")
        self.assertEqual(sources["private-swaylock"], ["lock-x86.png"])
        self.assertCountEqual(sources["private-niri"], paths - {"sign-in-x86.png", "splash-x86.png", "lock-x86.png"})
        manifest = json.loads((ROOT / "docs/engineering/functional-modules.json").read_text())
        gallery = next(budget for budget in manifest["asset_budgets"]
                       if budget["category"] == "x86-64 workstation gallery")
        self.assertCountEqual(gallery["paths"], [f"docs/images/{name}" for name in paths])
        self.assertEqual(len(paths), len(set(record["sha256"].values())))
        total_bytes = sum((directory / name).stat().st_size for name in paths)
        self.assertLessEqual(total_bytes, gallery["maximum_bytes"])
        islands_prose = README.split("docs/images/islands-x86.png")[0].rsplit("</summary>", 1)[-1].split("![")[0]
        self.assertIn("Super+Shift+C", islands_prose)
        self.assertIn("optional", islands_prose.casefold())
        for name, digest in record["sha256"].items():
            with self.subTest(name=name):
                self.assertIn(f"](docs/images/{name})", README)
                self.assertEqual(hashlib.sha256((directory / name).read_bytes()).hexdigest(), digest)
