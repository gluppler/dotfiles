from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import check_library as cl

ASM = "library/assembly-notes/notes.html"
INDEX = "library/assembly-notes/index.html"
PART = "library/assembly-notes/aarch64.html"
CODE = "library/electronics-src/code/02-dc/ohm.c"
FIG = "library/circuits/02-dc.html"
SVG = '<svg viewBox="0 0 10 10">' + '<path d="M0 0L10 10"/>' * 40 + "</svg>"


def text(n: int, word: str = "mov") -> str:
    return "<p>" + f"{word} " * n + "</p>"


class LibraryFloorTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.git("init", "-q", "-b", "main")
        self.write(ASM, text(100))
        self.write("library/electronics-src/code/02-dc/ohm.arm.s", "ldr x0, =1\n" * 40)
        self.write(CODE, "int main(void) { return 0; }\n" * 20)
        self.write(FIG, text(50) + SVG)
        self.write("library/notes-src/build.py", "print(1)\n")
        self.commit()
        self.assertEqual(self.gate(), 1)
        self.assertEqual(self.gate("--init"), 0)
        self.commit()
        self.git("checkout", "-q", "-b", "cand")

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def git(self, *args: str) -> None:
        subprocess.run(["git", "-C", str(self.root), "-c", "user.name=t", "-c", "user.email=t@t", *args], check=True)

    def write(self, rel: str, body: str) -> None:
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(body)

    def remove(self, rel: str) -> None:
        (self.root / rel).unlink()

    def commit(self) -> None:
        self.git("add", "-A")
        self.git("commit", "-qm", "c", "--allow-empty")

    def integrate(self) -> None:
        self.commit()
        self.git("branch", "-f", "main", "cand")

    def gate(self, *extra: str) -> int:
        self.git("add", "-A")
        return cl.main(["--root", str(self.root), *extra])

    def floor(self) -> dict:
        return json.loads((self.root / cl.FLOOR_REL).read_text())

    def moves(self, *moves: tuple[list[str], list[str]]) -> None:
        self.write(cl.MOVES_REL, json.dumps({"moves": [{"from": f, "to": t, "why": "reorganise"} for f, t in moves]}))

    def test_one_word_less_or_a_removed_source_fails(self) -> None:
        self.write(ASM, text(99))
        self.assertEqual(self.gate(), 1)
        self.write(ASM, text(100))
        self.remove("library/electronics-src/code/02-dc/ohm.arm.s")
        self.assertEqual(self.gate(), 1)

    def test_a_shrunk_code_listing_or_figure_fails(self) -> None:
        self.write(CODE, "")
        self.assertEqual(self.gate(), 1)
        self.write(CODE, "int main(void) { return 0; }\n" * 20)
        self.write(FIG, text(50) + '<svg viewBox="0 0 10 10"></svg>')
        self.assertEqual(self.gate(), 1)

    def test_builder_code_may_change_and_markup_is_not_words(self) -> None:
        self.write("library/notes-src/build.py", "")
        self.assertEqual(self.gate(), 0)
        self.write(ASM, "<script>" + "x " * 500 + "</script>" + text(1) + "<div class='a b c'></div>" * 200)
        self.assertEqual(self.gate(), 1)

    def test_links_are_refused(self) -> None:
        self.remove(ASM)
        os.symlink("../electronics/02-dc.html", self.root / ASM)
        self.assertEqual(self.gate(), 1)

    def test_a_deleted_empty_or_lowered_floor_fails(self) -> None:
        path = self.root / cl.FLOOR_REL
        original = path.read_text()
        for broken in (None, "{}", "[]", "0", '{"shelves": {}}'):
            path.unlink() if broken is None else path.write_text(broken)
            self.assertEqual(self.gate(), 1, broken)
            self.assertEqual(self.gate("--init"), 1, broken)
            path.write_text(original)
        floor = json.loads(original)
        floor["shelves"]["assembly-notes"]["pages"][ASM] = 1
        path.write_text(json.dumps(floor))
        self.assertEqual(self.gate(), 1)

    def test_an_unresolvable_base_fails(self) -> None:
        self.assertEqual(self.gate("--base", "no-such-branch"), 1)

    def test_a_split_must_be_recorded_raised_and_keeps_main_green(self) -> None:
        self.write(ASM, text(60))
        self.write(PART, text(40))
        self.assertEqual(self.gate(), 1)
        self.moves(([ASM], [ASM, PART]))
        self.assertEqual(self.gate(), 1)
        self.assertEqual(self.gate("--raise-floor"), 0)
        self.assertEqual(self.gate(), 0)
        self.integrate()
        self.assertEqual(self.gate(), 0)
        self.write(PART, text(39))
        self.assertEqual(self.gate(), 1)

    def test_moving_between_existing_pages_can_be_raised_and_rerun(self) -> None:
        self.write(PART, text(100))
        self.assertEqual(self.gate("--raise-floor"), 0)
        self.integrate()
        self.write(ASM, text(60))
        self.write(PART, text(140))
        self.moves(([ASM], [PART]))
        self.assertEqual(self.gate("--raise-floor"), 0)
        self.assertEqual(self.gate(), 0)
        self.integrate()
        self.assertEqual(self.gate(), 0)

    def test_a_moved_away_page_still_counts_in_its_group(self) -> None:
        self.remove(ASM)
        self.write(PART, text(10))
        self.moves(([ASM], [PART]))
        self.assertEqual(self.gate("--raise-floor"), 1)
        self.assertIn(ASM, self.floor()["shelves"]["assembly-notes"]["pages"])
        self.write(PART, text(100))
        self.assertEqual(self.gate("--raise-floor"), 0)
        self.assertNotIn(ASM, self.floor()["shelves"]["assembly-notes"]["pages"])
        self.integrate()
        self.assertEqual(self.gate(), 0)

    def test_cross_shelf_moves_merges_and_shelf_renames_pass_when_kept_whole(self) -> None:
        moved = "library/python-notes/asm.html"
        self.remove(ASM)
        self.write(moved, text(100))
        self.moves(([ASM], [moved]))
        self.assertEqual(self.gate("--raise-floor"), 0)
        self.integrate()
        self.assertEqual(self.gate(), 0)

    def test_one_gain_cannot_cover_two_moves(self) -> None:
        other, target = "library/assembly-notes/x86.html", "library/assembly-notes/all.html"
        self.write(other, text(100, "add"))
        self.assertEqual(self.gate("--raise-floor"), 0)
        self.integrate()
        self.write(ASM, text(1))
        self.write(other, text(1, "add"))
        self.write(target, text(100))
        self.moves(([ASM], [target]), ([other], [target]))
        self.assertEqual(self.gate("--raise-floor"), 1)

    def test_settled_moves_stop_exempting_their_pages(self) -> None:
        self.write(PART, text(40))
        self.write(ASM, text(60))
        self.moves(([ASM], [ASM, PART]))
        self.assertEqual(self.gate("--raise-floor"), 0)
        self.integrate()
        self.write(ASM, text(50))
        self.write(PART, text(50))
        self.assertEqual(self.gate(), 1)

    def test_malformed_or_self_moves_fail(self) -> None:
        for bad in ('{"moves": [{"from": "abc", "to": ["x"], "why": "y"}]}',
                    json.dumps({"moves": [{"from": [ASM], "to": [ASM], "why": "y"}]}),
                    json.dumps({"moves": [{"from": [ASM], "to": [PART], "why": " "}]}),
                    "not json"):
            self.write(cl.MOVES_REL, bad)
            self.assertEqual(self.gate(), 1, bad)
        (self.root / cl.MOVES_REL).write_bytes(b"\xff\xfe")
        self.assertEqual(self.gate(), 1)

    def test_a_shelf_keeps_its_unit_when_it_outgrows_word_counting(self) -> None:
        self.write("library/assembly-notes/big.html", text(300, "ldr"))
        limit = cl.WORD_SHELF_MAX
        cl.WORD_SHELF_MAX = 10
        try:
            self.assertEqual(self.gate("--raise-floor"), 0)
        finally:
            cl.WORD_SHELF_MAX = limit
        self.assertEqual(self.floor()["shelves"]["assembly-notes"]["unit"], "words")

    def test_growth_raises_the_floor_and_it_never_lowers(self) -> None:
        self.write(ASM, text(400))
        self.assertEqual(self.gate("--raise-floor"), 0)
        self.assertEqual(self.floor()["shelves"]["assembly-notes"]["pages"][ASM], 400)
        self.write(ASM, text(200))
        self.assertEqual(self.gate("--raise-floor"), 1)
        self.assertEqual(self.floor()["shelves"]["assembly-notes"]["pages"][ASM], 400)

    def test_a_shelf_without_a_way_back_or_full_references_fails(self) -> None:
        self.remove(ASM)
        self.write("library/notes-src/topics/asm/topic.json", json.dumps({"dir_name": "assembly-notes"}))
        self.write(INDEX, text(100))
        self.write("library/index.html", '<a href="assembly-notes/index.html">Assembly</a><a href="electronics/00-contents.html">E</a>')
        self.write("library/electronics/00-contents.html", '<a href="../index.html">Library</a>')
        self.assertEqual(len(cl.connections(self.root)), 3)
        self.write("library/assembly-notes/x86.html", "<p>no references here</p>")
        self.assertEqual(len(cl.connections(self.root)), 4)
        self.write("library/assembly-notes/x86.html", '<h2 id="full-references">Full references</h2>')
        self.write(INDEX, text(100) + '<a href="../index.html">Library</a>'
                   '<h2 id="full-references">Full references</h2><a href="../electronics/00-contents.html">E</a>')
        self.assertEqual(cl.connections(self.root), [])

    def test_growth_that_was_not_raised_fails_so_it_cannot_be_deleted_later(self) -> None:
        self.write(ASM, text(400))
        self.write(PART, text(100))
        self.assertEqual(self.gate(), 1)
        self.assertEqual(self.gate("--raise-floor"), 0)
        self.integrate()
        self.write(ASM, text(100))
        self.remove(PART)
        self.assertEqual(self.gate(), 1)

    def test_every_shelf_must_be_linked_from_the_library_index(self) -> None:
        self.write(INDEX, text(5))
        self.write("library/index.html", '<a href="electronics/00-contents.html">E</a>')
        self.write("library/electronics/00-contents.html", '<a href="../index.html">Library</a>')
        errors = cl.connections(self.root)
        self.assertTrue(any("no link to assembly-notes/index.html" in e for e in errors), errors)

    def test_a_byte_shelf_can_be_renamed_with_a_shelf_move(self) -> None:
        big = "library/big-docs"
        for i in range(3):
            self.write(f"{big}/p{i}.html", text(300, "ldr"))
        limit = cl.WORD_SHELF_MAX
        cl.WORD_SHELF_MAX = 10
        try:
            self.assertEqual(self.gate("--raise-floor"), 0)
            self.assertEqual(self.floor()["shelves"]["big-docs"]["unit"], "bytes")
            self.integrate()
            self.git("mv", big, "library/large-docs")
            self.assertEqual(self.gate("--raise-floor"), 1)
            self.moves(([f"{big}/"], ["library/large-docs/"]))
            self.assertEqual(self.gate("--raise-floor"), 0)
            self.integrate()
            self.assertEqual(self.gate(), 0)
            self.write("library/large-docs/p0.html", text(1))
            self.assertEqual(self.gate(), 1)
        finally:
            cl.WORD_SHELF_MAX = limit

    def test_the_first_floor_cannot_be_weaker_than_main(self) -> None:
        self.git("checkout", "-q", "main")
        self.git("rm", "-q", cl.FLOOR_REL)
        self.git("commit", "-qm", "no floor")
        self.git("checkout", "-q", "-B", "cand")
        self.remove(cl.FLOOR_REL) if (self.root / cl.FLOOR_REL).exists() else None
        self.write(ASM, text(10))
        self.assertEqual(self.gate("--init"), 1)
        self.write(ASM, text(100))
        self.assertEqual(self.gate("--init"), 0)

    def test_builder_exemption_only_covers_src_folders(self) -> None:
        self.write("library/python-notes/example.py", "print('x')\n" * 50)
        self.assertEqual(self.gate("--raise-floor"), 0)
        self.integrate()
        self.write("library/python-notes/example.py", "")
        self.assertEqual(self.gate(), 1)

    def test_nested_svg_and_data_images_count_as_figures(self) -> None:
        nested = text(50) + '<svg><svg><path d="M0"/></svg>' + '<path d="M1 1"/>' * 80 + '</svg><img src="data:image/png;base64,AAAA"/>'
        self.write(FIG, nested)
        self.assertEqual(self.gate("--raise-floor"), 0)
        self.integrate()
        self.write(FIG, nested.replace('<path d="M1 1"/>' * 80, ""))
        self.assertEqual(self.gate(), 1)
        self.write(FIG, nested.replace('<img src="data:image/png;base64,AAAA"/>', ""))
        self.assertEqual(self.gate(), 1)

    def test_a_floor_cannot_relabel_a_word_shelf_as_bytes(self) -> None:
        self.write("library/newnotes/a.html", text(200))
        self.assertEqual(self.gate("--raise-floor"), 0)
        floor = self.floor()
        entry = floor["shelves"]["newnotes"]
        floor["shelves"]["newnotes"] = {"unit": "bytes", "files": entry["files"], "bytes": entry["bytes"],
                                        "total": entry["bytes"], "pages": {}, "figures": {}, "sized": {}}
        (self.root / cl.FLOOR_REL).write_text(json.dumps(floor))
        self.assertEqual(self.gate(), 1)
        self.assertEqual(self.gate("--raise-floor"), 0)
        self.assertEqual(self.floor()["shelves"]["newnotes"]["unit"], "words")
        floor = self.floor()
        floor["shelves"]["assembly-notes"]["unit"] = "bytes"
        (self.root / cl.FLOOR_REL).write_text(json.dumps(floor))
        self.assertEqual(self.gate(), 1)

    def test_an_unclosed_style_or_comment_does_not_count_as_words(self) -> None:
        self.write(ASM, text(100) + "<style>" + "a b c d " * 300)
        self.assertEqual(self.gate("--raise-floor"), 0)
        self.write(ASM, "<style>" + "a b c d " * 300 + "</style><!--" + text(200) + "-->")
        self.assertEqual(self.gate(), 1)

    def test_a_renamed_shelf_must_stay_linked_and_comments_do_not_link(self) -> None:
        self.write("library/index.html", '<a href="assembly-notes/index.html">A</a><a href="electronics/00-contents.html">E</a>')
        self.write("library/zephyr-rtos/index.html", '<a href="../index.html">Library</a>')
        errors = cl.connections(self.root)
        self.assertTrue(any("zephyr-rtos/index.html" in e for e in errors), errors)
        self.write("library/index.html", '<a href="assembly-notes/index.html">A</a><a href="electronics/00-contents.html">E</a>'
                   '<!-- <a href="zephyr-rtos/index.html">Z</a> -->')
        self.assertTrue(any("zephyr-rtos/index.html" in e for e in cl.connections(self.root)))

    def test_pycache_lookalike_files_are_measured(self) -> None:
        self.write("library/practice/__pycache__notes.md", "note " * 100)
        self.assertEqual(self.gate("--raise-floor"), 0)
        self.integrate()
        self.remove("library/practice/__pycache__notes.md")
        self.assertEqual(self.gate(), 1)

    def test_a_decoy_shelf_move_cannot_make_new_prose_byte_counted(self) -> None:
        big = "library/big-docs"
        for i in range(3):
            self.write(f"{big}/p{i}.html", text(300, "ldr"))
        limit = cl.WORD_SHELF_MAX
        cl.WORD_SHELF_MAX = 1500
        try:
            self.assertEqual(self.gate("--raise-floor"), 0)
            self.assertEqual(self.floor()["shelves"]["big-docs"]["unit"], "bytes")
            self.integrate()
            self.write("library/pcb-notes/notes.html", text(100, "impedance"))
            self.moves(([f"{big}/"], [f"{big}/", "library/pcb-notes/"]))
            self.assertEqual(self.gate("--raise-floor"), 0)
            self.assertEqual(self.floor()["shelves"]["pcb-notes"]["unit"], "words")
            self.integrate()
            self.write("library/pcb-notes/notes.html", text(10, "iiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiii"))
            self.assertEqual(self.gate(), 1)
        finally:
            cl.WORD_SHELF_MAX = limit

    def test_generated_navigation_counts_but_a_merge_may_drop_it(self) -> None:
        other = "library/assembly-notes/other.html"
        nav = '<title>Other page</title><header class="bar">Library Assembly</header><nav class="pager">Prev Next</nav>'
        self.write(other, nav + text(60, "mov"))
        self.assertEqual(self.gate("--raise-floor"), 0)
        self.assertEqual(self.floor()["shelves"]["assembly-notes"]["pages"][other], 66)
        self.integrate()
        self.write(other, text(60, "mov"))
        self.assertEqual(self.gate(), 1)
        self.remove(other)
        self.write(ASM, (self.root / ASM).read_text() + text(60, "mov"))
        self.moves(([ASM, other], [ASM]))
        self.assertEqual(self.gate("--raise-floor"), 0)
        self.write(ASM, (self.root / ASM).read_text().replace("mov mov mov", "", 1))
        self.assertEqual(self.gate("--raise-floor"), 1)

    def test_markup_forms_browsers_close_are_counted(self) -> None:
        for page in ('<nav class="pager">a</nav >', "<script>x</script >", "<style>p{}</style >", "<!-->", "<!-- x --!>",
                     "<header>"):
            self.assertEqual(cl.words(page + text(800), ".html"), 800 + (page == '<nav class="pager">a</nav >'), page)

    def test_every_markup_form_a_browser_renders_is_counted(self) -> None:
        for page in ("<noscript><script></noscript><p>", "<p><![CDATA[ note ><p>", "<svg><style>a{}</svg><p>",
                     "<svg><script>a</svg><p>", "<math><style>a</math><p>", "<script>x</script/>", "<svg><p>"):
            self.assertGreaterEqual(len(cl.scan(page + text(200)).tokens), 200, page)
        self.assertGreaterEqual(len(cl.scan("<math><mtext><![CDATA[" + text(200) + "]]></mtext></math>").tokens), 200)
        self.assertGreater(cl.scan("<script>" + "draw();" * 50 + "</script >").figure, 350)
        self.assertGreater(cl.scan("<svg><!-- </svg> -->" + "<rect/>" * 30 + "</svg>").figure, 200)

    def test_a_hidden_figure_cannot_be_deleted(self) -> None:
        page = "library/assembly-notes/fig.html"
        self.write(page, text(50) + "<script>" + "draw();" * 400 + "</script >")
        self.assertEqual(self.gate("--raise-floor"), 0)
        self.integrate()
        self.write(page, text(50))
        self.assertEqual(self.gate(), 1)

    def test_the_allowance_counts_only_navigation_that_is_gone(self) -> None:
        nav = '<header class="bar">' + "Library Assembly Notes " * 10 + "</header>"
        moved, other = "library/assembly-notes/moved.html", "library/assembly-notes/other.html"
        self.write(moved, nav + text(60, "keep"))
        self.write(other, nav + text(60, "prose"))
        self.assertEqual(self.gate("--raise-floor"), 0)
        self.integrate()
        self.remove(moved)
        self.write("library/assembly-notes/renamed.html", nav + text(60, "keep"))
        self.write(other, nav + text(30, "prose"))
        self.moves(([moved, other], ["library/assembly-notes/renamed.html", other]))
        self.assertEqual(self.gate("--raise-floor"), 1)
        self.write(other, nav.replace("header", "div") + text(30, "prose"))
        self.assertEqual(self.gate("--raise-floor"), 1)

    def test_prose_sharing_words_with_kept_navigation_is_not_excused(self) -> None:
        nav = '<header class="bar">' + "prose " * 40 + "</header>"
        page, spare = "library/assembly-notes/nav.html", "library/assembly-notes/spare.html"
        self.write(page, nav + text(80, "prose"))
        self.write(spare, nav + text(20, "x"))
        self.assertEqual(self.gate("--raise-floor"), 0)
        self.integrate()
        self.write(page, nav + text(40, "prose"))
        self.moves(([page], [page, spare]))
        self.assertEqual(self.gate("--raise-floor"), 1)

    def test_relabelled_navigation_earns_nothing(self) -> None:
        nav = '<header class="bar">' + "prose " * 40 + "</header>"
        page, spare = "library/assembly-notes/nav.html", "library/assembly-notes/spare.html"
        self.write(page, nav + text(80, "prose"))
        self.write(spare, nav + text(20, "x"))
        self.assertEqual(self.gate("--raise-floor"), 0)
        self.integrate()
        self.moves(([page], [page, spare]))
        for relabel in ("<footer>" + nav, nav.replace("header", "div")):
            self.write(page, relabel + text(40, "prose"))
            self.assertEqual(self.gate("--raise-floor"), 1, relabel[:20])
        self.write(page, text(10, "y"))
        self.assertEqual(self.gate("--raise-floor"), 1)

    def test_unmeasured_removed_pages_earn_no_credit(self) -> None:
        ghosts = [f"library/mirror/m{i}.html" for i in range(4)]
        for ghost in ghosts:
            self.write(ghost, "<title>t</title><footer>" + "word " * 149 + "</footer>")
        self.assertEqual(self.gate("--raise-floor"), 0)
        self.integrate()
        for ghost in ghosts:
            self.remove(ghost)
        self.write(ASM, text(10))
        self.moves((ghosts + [ASM], [ASM]))
        self.assertEqual(self.gate("--raise-floor"), 1)

    def test_unmeasured_pages_cannot_supply_gone_navigation(self) -> None:
        nav = "<header class=\"bar\">" + " ".join(f"n{i}" for i in range(150)) + "</header>"
        removed, kept, ghost = "library/assembly-notes/r.html", "library/assembly-notes/k.html", "library/mirror/m.html"
        self.write(removed, nav + text(10, "r"))
        self.write(kept, " ".join(f"<p>p{i}</p>" for i in range(150)) + text(10, "k"))
        self.write(ghost, "<p>" + " ".join(f"n{i}" for i in range(150)) + "</p>")
        self.assertEqual(self.gate("--raise-floor"), 0)
        self.integrate()
        self.remove(removed)
        self.remove(ghost)
        self.write(kept, "<p>" + " ".join(f"n{i}" for i in range(150)) + "</p>" + text(10, "r") + text(10, "k"))
        self.moves(([removed, kept, ghost], [kept]))
        self.assertEqual(self.gate("--raise-floor"), 1)

    def test_non_utf8_pages_are_refused_and_media_are_figures(self) -> None:
        self.assertTrue(cl.scan('<meta charset="windows-1252">' + text(5)).ambiguous)
        self.assertTrue(cl.scan('<meta http-equiv="Content-Type" content="text/html; charset=iso-8859-1">').ambiguous)
        self.assertEqual(cl.scan('<meta charset="utf-8">').ambiguous, [])
        self.assertTrue(cl.scan('<meta content="text/html; charset = iso-2022-jp">').ambiguous)
        self.write(ASM, '<script>//<meta charset="iso-2022-jp"></script>' + text(100))
        self.assertEqual(self.gate("--raise-floor"), 1)
        self.write(ASM, text(100))
        (self.root / ASM).write_bytes(b"\xff\xfe" + (self.root / ASM).read_bytes())
        self.assertEqual(self.gate("--raise-floor"), 1)
        self.assertGreater(cl.scan('<video src="a.mp4" controls></video>').figure, 20)

    def test_quoted_attributes_and_mixed_foreign_content(self) -> None:
        for page in ("<p title='see a><style> note'>", '<img alt="x><script>" src=a.png><p>', "<b data-x='y><!--'>"):
            found = cl.scan(page + text(200))
            self.assertGreaterEqual(len(found.tokens), 200, page)
            self.assertEqual(found.ambiguous, [], page)
        for page in ("<math><annotation-xml><style>a</annotation-xml></math>", "<svg><foreignObject><div></svg>",
                     "<math><mi><svg><path/></svg></mi></math>", "<svg><p>x</p></svg>", "<svg><g></svg>", "<svg>"):
            self.assertTrue(cl.scan(page + text(20)).ambiguous, page)
        self.write(ASM, text(100) + "<svg><foreignObject><div>x</div></foreignObject></svg>")
        self.assertEqual(self.gate("--raise-floor"), 1)

    def test_moves_must_name_library_paths_and_the_portal_must_exist(self) -> None:
        self.write(cl.MOVES_REL, json.dumps({"moves": [{"from": ["foo/big-docs/"], "to": [ASM], "why": "y"}]}))
        self.assertEqual(self.gate(), 1)
        self.remove(cl.MOVES_REL)
        self.assertEqual(cl.connections(self.root), [])
        self.write("library/home-reference/index.html", '<a href="../index.html">Library</a>')
        self.assertIn("index.html: the library portal is missing", cl.connections(self.root))

    def test_the_repository_library_meets_its_floor(self) -> None:
        self.assertEqual(cl.main(["--root", str(ROOT)]), 0)


if __name__ == "__main__":
    unittest.main()
