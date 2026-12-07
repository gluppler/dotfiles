from __future__ import annotations

import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("primer_build", ROOT / "library" / "system-design-src" / "build.py")
primer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(primer)


def render(text: str, source: str = "README.md", output: str = "primer/page.html") -> str:
    page = primer.PrimerPage(source, output, {}, {"README.md": "primer/index.html"}, {"images/a.png": "primer/images/a.png"})
    return page.blocks(primer.normalize(primer.html_blocks(text)).split("\n"))


class PrimerImportTests(unittest.TestCase):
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
