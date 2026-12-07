from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import check_library as cl

ASM = "library/assembly-reference/index.html"
PART = "library/assembly-reference/aarch64.html"
CODE = "library/electronics-src/code/02-dc/ohm.c"


class LibraryFloorTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        subprocess.run(["git", "init", "-q", "-b", "main", str(self.root)], check=True)
        self.write(ASM, "<html><body><p>" + "mov x0, x1 " * 50 + "</p></body></html>")
        self.write("library/electronics-src/code/02-dc/ohm.arm.s", "ldr x0, =1\n" * 40)
        self.write(CODE, "int main(void) { return 0; }\n" * 20)
        self.write("library/notes-src/build.py", "print(1)\n")
        self.commit()
        self.assertEqual(self.gate(), 1)
        self.assertEqual(self.gate("--init"), 0)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def write(self, rel: str, text: str) -> None:
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)

    def track(self) -> None:
        subprocess.run(["git", "-C", str(self.root), "add", "-A"], check=True)

    def commit(self) -> None:
        self.track()
        subprocess.run(["git", "-C", str(self.root), "-c", "user.name=t", "-c", "user.email=t@t",
                        "commit", "-qm", "c", "--allow-empty"], check=True)

    def gate(self, *extra: str) -> int:
        return cl.main(["--root", str(self.root), *extra])

    def floor(self) -> dict:
        return json.loads((self.root / cl.FLOOR_REL).read_text())

    def moves(self, *moves: tuple[list[str], list[str]]) -> None:
        self.write(cl.MOVES_REL, json.dumps({"moves": [{"from": f, "to": t, "why": "split"} for f, t in moves]}))

    def test_a_shorter_page_or_one_word_less_fails(self) -> None:
        self.write(ASM, "<html><body><p>" + "mov x0, x1 " * 49 + "mov x0,</p></body></html>")
        self.assertEqual(self.gate(), 1)

    def test_a_removed_assembly_source_fails(self) -> None:
        (self.root / "library/electronics-src/code/02-dc/ohm.arm.s").unlink()
        self.track()
        self.assertEqual(self.gate(), 1)

    def test_a_shrunk_code_listing_fails(self) -> None:
        self.write(CODE, "")
        self.assertEqual(self.gate(), 1)

    def test_builder_code_may_change_size(self) -> None:
        self.write("library/notes-src/build.py", "")
        self.write("library/notes-src/build_parts.py", "print(1)\n")
        self.track()
        self.assertEqual(self.gate(), 0)

    def test_markup_and_scripts_do_not_count_as_words(self) -> None:
        self.write(ASM, "<script>" + "x " * 500 + "</script><p>mov</p>" + "<div class='a b c'></div>" * 200)
        self.assertEqual(self.gate(), 1)

    def test_a_deleted_or_empty_floor_fails_once_main_has_one(self) -> None:
        self.commit()
        for broken in (None, "{}", "[]", "0", '{"shelves": {}}'):
            path = self.root / cl.FLOOR_REL
            if broken is None:
                path.unlink()
            else:
                path.write_text(broken)
            self.write(ASM, "<p>mov</p>")
            self.assertEqual(self.gate(), 1, broken)
            self.assertEqual(self.gate("--init"), 1, broken)
            subprocess.run(["git", "-C", str(self.root), "checkout", "-q", "--", cl.FLOOR_REL, ASM], check=True)

    def test_the_floor_cannot_be_lowered_below_main(self) -> None:
        self.commit()
        floor = self.floor()
        floor["shelves"]["assembly-reference"]["pages"][ASM] = 1
        (self.root / cl.FLOOR_REL).write_text(json.dumps(floor))
        self.assertEqual(self.gate(), 1)

    def test_an_unresolvable_base_fails(self) -> None:
        self.assertEqual(self.gate("--base", "no-such-branch"), 1)

    def test_a_recorded_split_keeps_every_word(self) -> None:
        half = "<p>" + "mov x0, x1 " * 25 + "</p>"
        self.write(ASM, half)
        self.write(PART, half)
        self.track()
        self.assertEqual(self.gate(), 1)
        self.moves(([ASM], [ASM, PART]))
        self.assertEqual(self.gate("--raise-floor"), 0)
        self.write(PART, "<p>mov</p>")
        self.assertEqual(self.gate(), 1)

    def test_a_moved_away_page_still_counts_in_its_group(self) -> None:
        self.commit()
        (self.root / ASM).unlink()
        self.write(PART, "<p>" + "mov x0, x1 " * 5 + "</p>")
        self.write("library/assembly-reference/unrelated.html", "<p>" + "nop " * 500 + "</p>")
        self.track()
        self.moves(([ASM], [PART]))
        self.assertEqual(self.gate(), 1)
        self.assertEqual(self.gate("--raise-floor"), 1)
        self.assertIn(ASM, self.floor()["shelves"]["assembly-reference"]["pages"])
        self.write(PART, "<p>" + "mov x0, x1 " * 50 + "</p>")
        self.assertEqual(self.gate("--raise-floor"), 0)
        self.assertNotIn(ASM, self.floor()["shelves"]["assembly-reference"]["pages"])

    def test_one_gain_cannot_cover_two_moves(self) -> None:
        other = "library/assembly-reference/x86.html"
        target = "library/assembly-reference/all.html"
        self.write(other, "<p>" + "add " * 100 + "</p>")
        self.track()
        self.assertEqual(self.gate("--raise-floor"), 0)
        self.write(ASM, "<p>mov</p>")
        self.write(other, "<p>add</p>")
        self.write(target, "<p>" + "mov x0, x1 " * 50 + "</p>")
        self.track()
        self.moves(([ASM], [target]), ([other], [target]))
        self.assertEqual(self.gate(), 1)

    def test_malformed_or_self_moves_fail(self) -> None:
        for bad in ('{"moves": [{"from": "abc", "to": ["x"], "why": "y"}]}',
                    json.dumps({"moves": [{"from": [ASM], "to": [ASM], "why": "y"}]}),
                    json.dumps({"moves": [{"from": [ASM], "to": [PART], "why": " "}]}),
                    json.dumps({"moves": [{"from": ["library/assembly-reference/never.html"], "to": [ASM], "why": "y"}]})):
            self.write(cl.MOVES_REL, bad)
            self.assertEqual(self.gate(), 1, bad)

    def test_a_shelf_keeps_its_unit_when_it_outgrows_word_counting(self) -> None:
        self.write("library/assembly-reference/big.html", "<p>" + "ldr x1 " * 300 + "</p>")
        self.track()
        limit = cl.WORD_SHELF_MAX
        cl.WORD_SHELF_MAX = 10
        try:
            self.assertEqual(self.gate("--raise-floor"), 0)
        finally:
            cl.WORD_SHELF_MAX = limit
        self.assertEqual(self.floor()["shelves"]["assembly-reference"]["unit"], "words")

    def test_growth_raises_the_floor_and_it_never_lowers(self) -> None:
        self.write(ASM, "<p>" + "add x0, x0, #1 " * 100 + "</p>")
        self.assertEqual(self.gate("--raise-floor"), 0)
        raised = self.floor()["shelves"]["assembly-reference"]["pages"][ASM]
        self.assertEqual(raised, 400)
        self.write(ASM, "<p>" + "mov x0, x1 " * 50 + "</p>")
        self.assertEqual(self.gate("--raise-floor"), 1)
        self.assertEqual(self.floor()["shelves"]["assembly-reference"]["pages"][ASM], raised)

    def test_a_shelf_without_a_way_back_or_full_references_fails(self) -> None:
        self.write("library/notes-src/topics/asm/topic.json", json.dumps({"dir_name": "assembly-reference"}))
        self.write("library/index.html", '<a href="assembly-reference/index.html">Assembly</a><a href="electronics/00-contents.html">E</a>')
        self.write("library/electronics/00-contents.html", '<a href="../index.html">Library</a>')
        self.track()
        self.assertEqual(len(cl.connections(self.root)), 3)
        self.write("library/assembly-reference/x86.html", "<p>no references here</p>")
        self.assertEqual(len(cl.connections(self.root)), 4)
        self.write("library/assembly-reference/x86.html", '<h2 id="full-references">Full references</h2>')
        self.write(ASM, '<p>' + 'mov x0, x1 ' * 50 + '</p><a href="../index.html">Library</a>'
                   '<h2 id="full-references">Full references</h2><a href="../electronics/00-contents.html">E</a>')
        self.assertEqual(cl.connections(self.root), [])

    def test_the_repository_library_meets_its_floor(self) -> None:
        self.assertEqual(cl.main(["--root", str(ROOT)]), 0)


if __name__ == "__main__":
    unittest.main()
