from __future__ import annotations

import subprocess
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path

from qml_text import qml_source
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[2]
JOURNAL = ROOT / "config/librewolf/journal"
PACKAGED = {"DatascapeJP.woff2", "JournalJP.woff2", "KHData.otf", "emblem.png", "palette.css"}


class Page(HTMLParser):
    def __init__(self, source: Path) -> None:
        super().__init__()
        self.ids: set[str] = set()
        self.links: list[str] = []
        self.feed(source.read_text("utf-8"))

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        for attribute, value in attrs:
            if value and attribute == "id":
                self.ids.add(value)
            if value and attribute in ("href", "src"):
                self.links.append(value)


class LibreWolfJournalTests(unittest.TestCase):
    def test_slash_focuses_the_journal_filter_without_stealing_text_input(self) -> None:
        subprocess.run(["node", "-e", """
const assert = require('node:assert/strict');
const vm = require('node:vm');
const callbacks = {};
const query = {value: '', addEventListener() {}, focus() { this.focused = true; }};
const entries = {children: [], querySelector() {}, addEventListener() {}, closest: () => ({addEventListener() {}})};
const document = {
  querySelector: selector => selector === '#entries' ? entries : selector === '#query' ? query : {},
  addEventListener: (name, callback) => { callbacks[name] = callback; },
};
vm.runInNewContext(require('node:fs').readFileSync(process.argv[1], 'utf8'), {document});
assert.equal(typeof callbacks.keydown, 'function', 'The Journal has no page-level filter shortcut');
query.focused = false;
const event = {key: '/', target: {closest: () => null}, preventDefault() {this.canceled = true;}};
callbacks.keydown(event);
assert.ok(query.focused && event.canceled, 'Slash should focus the filter');
query.focused = false;
event.canceled = false;
event.target = {closest: () => ({})};
callbacks.keydown(event);
assert.ok(!query.focused && !event.canceled, 'Slash should type normally in form controls');
""", str(JOURNAL / "journal.js")], check=True)

    def test_journal_package_counts_nested_code_and_separate_assets(self) -> None:
        recipe = (JOURNAL.parent / "default.nix").read_text()
        check = recipe.split("\n    PALETTE\n", 1)[1].split("\n  '';", 1)[0]
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            (out / "scripts").mkdir()
            for name in PACKAGED | {"index.html", "journal.js"}:
                (out / name).write_bytes(b"x")

            def accepted(setup=""):
                return subprocess.run(["bash", "-eu", "-c", f"out=$1\n{setup}\n{check}", "test", tmp],
                                      capture_output=True).returncode == 0

            for file, limit in (("scripts/chunk.js", 65536), ("JournalJP.woff2", 163840)):
                for total in (limit - 1, limit, limit + 1):
                    with self.subTest(file=file, total=total):
                        (out / file).write_bytes(b"x" * (total - 3))
                        self.assertEqual(accepted(), total <= limit)
                (out / file).write_bytes(b"x")
            with self.subTest("directory traversal failed"):
                self.assertFalse(accepted('find() { printf partial; return 1; }'))
            (out / "emblem.png").unlink()
            with self.subTest("missing asset"):
                self.assertFalse(accepted())

    def test_references_and_assets_are_local_and_present(self) -> None:
        for pages_dir in (JOURNAL, JOURNAL / "en"):
            pages = {path.name: Page(path) for path in pages_dir.glob("*.html")}
            self.assertEqual(set(pages), {"index.html", "reference.html"})
            for name, page in pages.items():
                for link in page.links:
                    with self.subTest(language=pages_dir.name, page=name, link=link):
                        url = urlsplit(link)
                        self.assertFalse(url.scheme or url.netloc)
                        target = url.path or name
                        self.assertTrue(target in PACKAGED or (pages_dir / target).is_file() or (JOURNAL / target).is_file())
                        if url.fragment:
                            self.assertIn(url.fragment, pages[target].ids)

    def test_english_pages_mirror_the_japanese_structure(self) -> None:
        for name in ("index.html", "reference.html"):
            ja, en = Page(JOURNAL / name), Page(JOURNAL / "en" / name)
            with self.subTest(page=name):
                self.assertEqual(en.ids, ja.ids)
                self.assertEqual(en.links, ja.links)
                self.assertNotRegex((JOURNAL / "en" / name).read_text("utf-8"), r"[\u3040-\u30ff\u4e00-\u9fff]")

    def test_niri_binding_uses_the_configured_homepage(self) -> None:
        browser = (ROOT / "config/librewolf/default.nix").read_text("utf-8")
        niri = (ROOT / "config/niri/default.nix").read_text("utf-8")
        self.assertIn('"browser.startup.homepage" = "file://${config.xdg.stateHome}/workstation/journal/index.html";', browser)
        self.assertIn('en = journal "en" "${source}/en";', browser)
        self.assertIn('ja = journal "ja" source;', browser)
        self.assertIn('journal = config.programs.librewolf.profiles.default.settings."browser.startup.homepage";', niri)
        self.assertIn('Mod+J repeat=false { spawn "librewolf" ${builtins.toJSON journal}; }', niri)
        pause = qml_source(ROOT / "config/quickshell/PauseMenu.qml")
        self.assertIn('["Mod+J", "資料目録"]', pause.split("readonly property var keyPages:", 1)[1])

    def test_shutdown_storage_uses_the_current_preference(self) -> None:
        browser = (ROOT / "config/librewolf/default.nix").read_text("utf-8")
        self.assertIn('"privacy.clearOnShutdown_v2.cookiesAndStorage" = false;', browser)
        self.assertNotIn('"privacy.clearOnShutdown.offlineApps"', browser)

    def test_journal_and_browser_are_dark_and_readable(self) -> None:
        import re
        palette = dict(re.findall(r'(\w+) = "(#[0-9a-f]{6})";', (ROOT / "theme/kingdom-hearts/palette.nix").read_text()))
        recipe = (JOURNAL.parent / "default.nix").read_text("utf-8")
        colors = {name: palette[key] for name, key in re.findall(r"--([\w-]+): \$\{khPalette\.(\w+)\};", recipe)}

        def luminance(color: str) -> float:
            channels = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
            linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
            return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]

        def contrast(a: str, b: str) -> float:
            high, low = sorted((luminance(a), luminance(b)), reverse=True)
            return (high + 0.05) / (low + 0.05)

        self.assertLess(luminance(colors["canvas"]), 0.05, "the journal background is dark")
        for background in ("canvas", "strip", "selection", "selection-mid"):
            with self.subTest(background=background):
                self.assertGreaterEqual(contrast(colors["ink"], colors[background]), 4.5)
        self.assertIn("color-scheme: dark;", (JOURNAL / "journal.css").read_text("utf-8"))
        self.assertIn('"extensions.activeThemeID" = "firefox-compact-dark@mozilla.org";', recipe)
        theme = (ROOT / "theme/kingdom-hearts/default.nix").read_text("utf-8")
        for sheet in ("lwUserChrome", "lwUserContent"):
            css = theme.split(f"  {sheet} = ''", 1)[1].split("\n  '';", 1)[0]
            with self.subTest(sheet=sheet):
                self.assertNotIn("khPalette.light", css, "browser stylesheets must not force light colours")
                for background in re.findall(r"background-color: \$\{khPalette\.(\w+)\}", css):
                    self.assertLess(luminance(palette[background]), 0.05, background)
                    for ink in re.findall(r"(?<![\w-])color: \$\{khPalette\.(\w+)\}", css):
                        self.assertGreaterEqual(contrast(palette[ink], palette[background]), 4.5, (ink, background))
