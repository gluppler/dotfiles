from __future__ import annotations

import importlib.util
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("nixos_manual_build", ROOT / "library" / "nixos-src" / "build.py")
manual = importlib.util.module_from_spec(spec)
spec.loader.exec_module(manual)


def render(text: str, anchors: dict | None = None, titles: dict | None = None, output: str = "manual/page.html") -> str:
    page = manual.ManualPage("nixos/doc/manual/page.md", output, anchors or {}, titles or {}, {})
    return page.blocks(manual.relist(manual.deflists(text)).split("\n"))


class NixosManualImportTests(unittest.TestCase):
    def test_a_missing_mirror_archive_names_its_download(self) -> None:
        record = next(line for line in (ROOT / "library/sources.lock").read_text().splitlines()
                      if line.startswith(manual.RECORD + "|"))
        missing = ROOT / "library/mirror/no-such-archive.tar.gz"
        with self.assertRaises(SystemExit) as raised:
            manual.read_archive(missing)
        message = str(raised.exception.code)
        self.assertIn(str(missing), message)
        self.assertIn(record.split("|")[3], message)
        self.assertIn(manual.RECORD, message)

    def test_admonitions_render_as_notes_inside_and_outside_lists(self) -> None:
        out = render("1. Step\n\n   ::: {.warning}\n   Careful.\n   :::\n\n:::note\nPlain.\n:::")
        self.assertEqual(out.count('<div class="note">'), 2)
        self.assertIn("<strong>Warning</strong>", out)
        self.assertIn("Careful.", out)
        self.assertNotIn(":::", out)

    def test_definition_lists_nest_and_keep_their_terms(self) -> None:
        out = render("`outer`\n\n:   Outer text.\n\n    `inner`\n\n    :   Inner text.\n")
        self.assertIn("<strong><code>outer</code></strong>", out)
        self.assertIn("<strong><code>inner</code></strong>", out)
        self.assertNotIn(":   ", out)
        self.assertEqual(out.count("<ul>"), 2)

    def test_heading_ids_roles_spans_and_keycaps(self) -> None:
        out = render("## Boot {#sec-boot}\n\nPress [F12]{.keycap}, set {option}`boot.x`, see []{#here}here.")
        self.assertIn('<h2 id="sec-boot">Boot</h2>', out)
        self.assertIn("<code>F12</code>", out)
        self.assertIn("<code>boot.x</code>", out)
        self.assertIn('<span id="here"></span>', out)

    def test_links_resolve_across_pages_and_generated_options_become_code(self) -> None:
        anchors, titles = {"sec-net": "manual/networking.html"}, {"sec-net": "Networking"}
        out = render("See [](#sec-net), [the net](#sec-net) and [](#opt-networking.hostName).", anchors, titles)
        self.assertEqual(out.count('href="networking.html#sec-net"'), 2)
        self.assertIn(">Networking</a>", out)
        self.assertIn("<code>networking.hostName</code>", out)

    def test_credit_names_the_licence_and_revision(self) -> None:
        footer = manual.credit("manual/services/gitlab.html")
        self.assertIn('href="../license.html"', footer)
        self.assertIn("MIT License", footer)
        self.assertIn(manual.REVISION[:9], footer)

    def test_every_link_on_the_committed_manual_resolves(self) -> None:
        shelf = ROOT / "library" / "nixos-reference"
        pages = list((shelf / "manual").rglob("*.html")) + [shelf / "index.html"]
        ids = {p.resolve(): set(re.findall(r'id="([^"]+)"', p.read_text(encoding="utf-8"))) for p in pages}
        broken = []
        for page in pages:
            for address in re.findall(r'(?:href|src)="([^"]*)"', page.read_text(encoding="utf-8")):
                path, _, frag = address.partition("#")
                target = (page.parent / path).resolve() if path else page.resolve()
                if re.match(r"[a-z]+:", address) or not target.exists() \
                        or (frag and target in ids and frag not in ids[target]):
                    broken.append(f"{page.relative_to(shelf)}: {address}")
        self.assertGreater(len(pages), 200)
        self.assertEqual(broken, [])

    def test_no_markdown_dialect_leaks_into_the_committed_manual(self) -> None:
        leaks = []
        for page in (ROOT / "library" / "nixos-reference" / "manual").rglob("*.html"):
            text = re.sub(r"<pre>.*?</pre>", "", page.read_text(encoding="utf-8"), flags=re.S)
            for pattern in (r"<p>:::", r":::</p>", r"<p>:   ", r"\[\]\(#", r"\{(?:option|command|file)\}`", r"\]\{[.#]", r"@[A-Z_]{4,}@"):
                if re.search(pattern, text):
                    leaks.append(f"{page.name}: {pattern}")
        self.assertEqual(leaks, [])


if __name__ == "__main__":
    unittest.main()
