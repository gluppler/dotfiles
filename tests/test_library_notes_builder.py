import importlib.util
import json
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
        for d in TOPIC_DIRS + ("secret-knowledge",):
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

        sk_networks = (LIBRARY / "secret-knowledge/networks.html").read_text("utf-8")
        self.assertNotIn('href="LICENSE.md"', sk_networks)
        self.assertIn('href="LICENSE.html"', sk_networks)

    def test_builder_target_rewriting_and_attribute_escaping(self) -> None:
        spec = importlib.util.spec_from_file_location("notes_build", LIBRARY / "notes-src/build.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        known = {"secret-knowledge/LICENSE.md": "secret-knowledge/LICENSE.html"}
        page = mod.Page("secret-knowledge", "networks.md", known, "secret-knowledge/networks.html")
        self.assertEqual(page.target("LICENSE.md"), "LICENSE.html")
        self.assertIsNone(page.target("HTTPS://example.com"))
        self.assertEqual(mod.attr('a"b'), "a&quot;b")

    def test_phase_24d_motion_figures_and_manifest_closure(self) -> None:
        sys.path.insert(0, str(LIBRARY / "notes-src"))
        import figures
        rendered = figures.render("pipeline-hazards")
        self.assertIn("<figure><svg", rendered)
        self.assertIn("@keyframes", rendered)

        for rel in (
            "index.html",
            "arm-reference/index.html",
            "c-reference/reference.css",
            "cpp-reference/reference.css",
            "go-reference/style.css",
            "rust-reference/reference.css",
        ):
            self.assertIn("prefers-reduced-motion", (LIBRARY / rel).read_text("utf-8"), rel)

        manifest = json.loads((ROOT / "docs/engineering/design-quality.json").read_text("utf-8"))
        remaining = [e for e in manifest["pending"] if e.get("task") == "phase-24d-library-notes-motion"]
        self.assertEqual(remaining, [])


if __name__ == "__main__":
    unittest.main()
