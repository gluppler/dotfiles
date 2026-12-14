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
