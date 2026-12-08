from __future__ import annotations

import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("primer_build", ROOT / "library" / "system-design-src" / "build.py")
primer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(primer)


def render(text: str, source: str = "README.md", output: str = "primer/page.html") -> str:
    page = primer.PrimerPage(source, output, {}, {"README.md": "primer/index.html"}, {"images/a.png": "primer/images/a.png"})
    return page.blocks(primer.normalize(primer.html_blocks(text)).split("\n"))


class PrimerImportTests(unittest.TestCase):
    def test_a_missing_mirror_archive_names_its_download(self) -> None:
        record = next(line for line in (ROOT / "library/sources.lock").read_text().splitlines()
                      if line.startswith(primer.RECORD + "|"))
        missing = ROOT / "library/mirror/no-such-archive.tar.gz"
        with self.assertRaises(SystemExit) as raised:
            primer.read_archive(missing)
        message = str(raised.exception.code)
        self.assertIn(str(missing), message)
        self.assertIn(record.split("|")[3], message)
        self.assertIn(primer.RECORD, message)

    def test_nested_lists_and_indented_code_render(self) -> None:
        out = render("* Top\n    * Inner\n        * Deepest\n\nText\n\n    code line\n    second\n\nAfter")
        self.assertEqual(out.count("<ul>"), 3)
        self.assertIn("<pre><code>code line\nsecond</code></pre>", out)
        self.assertIn("<p>After</p>", out)

    def test_html_figures_footnotes_and_breaks_become_layout_markup(self) -> None:
        out = render('<p align="center">\n  <img src="images/a.png">\n  <br/>\n  <i><a href=http://x.example/s>Source: X</a></i>\n</p>\n\n'
                     'Fact.<sup><a href=http://y.example/n>1</a></sup>\n\n| A | B |\n|---|---|\n| one<br/>two | three |')
        self.assertIn('<figure><img src="images/a.png"', out)
        self.assertIn("Source: X", out)
        self.assertIn("y.example/n", out)
        self.assertIn("one<br/>two", out)
        self.assertNotIn("&lt;", out)

    def test_missing_remote_images_are_named_not_fetched(self) -> None:
        out = render("![Imgur](http://i.example/zz.png)")
        self.assertIn("not included in the source archive", out)
        self.assertNotIn("<img", out)

    def test_notebooks_keep_markdown_and_code_cells(self) -> None:
        raw = json.dumps({"cells": [{"cell_type": "markdown", "source": ["# Design\n", "Words"]},
                                    {"cell_type": "code", "source": ["x = 1\n"]},
                                    {"cell_type": "code", "source": [""]}]})
        self.assertEqual(primer.notebook(raw), "# Design\nWords\n\n```\nx = 1\n```")

    def test_every_link_on_the_committed_shelf_resolves(self) -> None:
        import re
        shelf = ROOT / "library" / "system-design-reference"
        pages = list(shelf.rglob("*.html"))
        ids = {p.resolve(): set(re.findall(r'id="([^"]+)"', p.read_text(encoding="utf-8"))) for p in pages}
        broken = []
        for page in pages:
            for address in re.findall(r'(?:href|src)="([^"]*)"', page.read_text(encoding="utf-8")):
                path, _, frag = address.partition("#")
                target = (page.parent / path).resolve() if path else page.resolve()
                if re.match(r"[a-z]+:", address) or address.endswith("#") or not target.exists() \
                        or (frag and target.suffix == ".html" and frag not in ids[target]):
                    broken.append(f"{page.relative_to(shelf)}: {address}")
        self.assertGreater(len(pages), 40)
        self.assertEqual(broken, [])

    def test_upstream_addresses_for_imported_sections_become_local(self) -> None:
        anchors = {("README.md", "sharding"): ("primer/database.html", "sharding")}
        page = primer.PrimerPage("solutions/system_design/mint/README.md", "primer/solutions/mint.html", anchors, {}, {})
        self.assertEqual(page.target("https://github.com/donnemartin/system-design-primer#sharding"), "../database.html#sharding")
        self.assertIsNone(page.target("https://github.com/donnemartin/system-design-primer/issues/28"))
        self.assertIsNone(page.target("https://github.com/donnemartin/system-design-primer"))
        footer = primer.credit("primer/object-oriented/lru-cache.html")
        self.assertIn("github.com/donnemartin/system-design-primer", footer)
        self.assertIn('href="../license.html"', footer)

    def test_the_notes_builder_leaves_imported_folders_alone(self) -> None:
        spec2 = importlib.util.spec_from_file_location("notes_build_t", ROOT / "library" / "notes-src" / "build.py")
        notes = importlib.util.module_from_spec(spec2)
        spec2.loader.exec_module(notes)
        with tempfile.TemporaryDirectory() as tmp:
            lib = Path(tmp)
            (lib / "x-reference" / "primer").mkdir(parents=True)
            (lib / "x-reference" / "primer" / "page.html").write_text("kept")
            (lib / "x-reference" / "old.html").write_text("stale")
            notes.LIBRARY = str(lib)
            notes.load_topics = lambda: [("", {"dir_name": "x-reference", "imports": [{"dir": "primer"}]})]
            self.assertEqual(notes.find_stale(["x-reference"], {}), ["x-reference/old.html"])


if __name__ == "__main__":
    unittest.main()
