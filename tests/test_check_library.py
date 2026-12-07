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


class LibraryFloorTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        subprocess.run(["git", "init", "-q", "-b", "main", str(self.root)], check=True)
        self.write("library/assembly-reference/index.html", "<html><body><p>" + "mov x0, x1 " * 50 + "</p></body></html>")
        self.write("library/electronics-src/code/02-dc/ohm.arm.s", "ldr x0, =1\n" * 40)
        self.write("library/notes-src/build.py", "print(1)\n")
        self.track()
        self.assertEqual(self.run_gate(), 1)
        self.assertEqual(self.run_gate("--init"), 0)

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
        subprocess.run(["git", "-C", str(self.root), "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "c"], check=True)

    def run_gate(self, *extra: str) -> int:
        return cl.main(["--root", str(self.root), *extra])

    def floor(self) -> dict:
        return json.loads((self.root / "library" / "content-floor.json").read_text())

    def test_a_shorter_page_fails(self) -> None:
        self.write("library/assembly-reference/index.html", "<p>mov x0, x1</p>")
        self.assertEqual(self.run_gate(), 1)

    def test_a_removed_assembly_source_fails(self) -> None:
        (self.root / "library/electronics-src/code/02-dc/ohm.arm.s").unlink()
        self.track()
        self.assertEqual(self.run_gate(), 1)

    def test_markup_and_scripts_do_not_count_as_words(self) -> None:
        self.write("library/assembly-reference/index.html",
                   "<script>" + "x " * 500 + "</script><p>mov</p>" + "<div class='a b c'></div>" * 200)
        self.assertEqual(self.run_gate(), 1)

    def test_moving_text_between_files_keeps_the_shelf_total(self) -> None:
        self.write("library/notes-src/build.py", "")
        self.write("library/notes-src/build_parts.py", "print(1)\n")
        self.track()
        self.assertEqual(self.run_gate(), 0)

    def test_one_word_less_fails(self) -> None:
        self.write("library/assembly-reference/index.html", "<html><body><p>" + "mov x0, x1 " * 49 + "mov x0,</p></body></html>")
        self.assertEqual(self.run_gate(), 1)

    def test_a_deleted_floor_fails_instead_of_regenerating(self) -> None:
        self.commit()
        (self.root / cl.FLOOR_REL).unlink()
        self.write("library/assembly-reference/index.html", "<p>mov</p>")
        self.assertEqual(self.run_gate(), 1)
        self.assertEqual(self.run_gate("--init"), 1)
        self.assertFalse((self.root / cl.FLOOR_REL).exists())

    def test_the_floor_cannot_be_lowered_below_main(self) -> None:
        self.commit()
        floor = self.floor()
        floor["shelves"]["assembly-reference"]["pages"]["library/assembly-reference/index.html"] = 1
        floor["shelves"]["assembly-reference"]["total"] = 1
        (self.root / cl.FLOOR_REL).write_text(json.dumps(floor))
        self.write("library/assembly-reference/index.html", "<p>mov</p>")
        self.assertEqual(self.run_gate(), 1)

    def test_a_recorded_move_keeps_every_word_and_a_lossy_one_fails(self) -> None:
        old = "library/assembly-reference/index.html"
        half = "<p>" + "mov x0, x1 " * 25 + "</p>"
        self.write("library/assembly-reference/index.html", half)
        self.write("library/assembly-reference/aarch64.html", half)
        self.track()
        self.assertEqual(self.run_gate(), 1)
        moves = {"moves": [{"from": [old], "to": [old, "library/assembly-reference/aarch64.html"], "why": "split"}]}
        self.write(cl.MOVES_REL, json.dumps(moves))
        self.assertEqual(self.run_gate("--raise-floor"), 0)
        self.write("library/assembly-reference/aarch64.html", "<p>mov</p>")
        self.assertEqual(self.run_gate(), 1)

    def test_a_shelf_keeps_its_unit_when_it_outgrows_word_counting(self) -> None:
        self.write("library/assembly-reference/big.html", "<p>" + "ldr x1 " * 300 + "</p>")
        self.track()
        limit = cl.WORD_SHELF_MAX
        cl.WORD_SHELF_MAX = 10
        try:
            self.assertEqual(self.run_gate("--raise-floor"), 0)
        finally:
            cl.WORD_SHELF_MAX = limit
        self.assertEqual(self.floor()["shelves"]["assembly-reference"]["unit"], "words")

    def test_growth_raises_the_floor_and_it_never_lowers(self) -> None:
        self.write("library/assembly-reference/index.html", "<p>" + "add x0, x0, #1 " * 100 + "</p>")
        self.assertEqual(self.run_gate("--raise-floor"), 0)
        page = "library/assembly-reference/index.html"
        raised = self.floor()["shelves"]["assembly-reference"]["pages"][page]
        self.assertEqual(raised, 400)
        self.write(page, "<p>" + "mov x0, x1 " * 50 + "</p>")
        self.assertEqual(self.run_gate("--raise-floor"), 1)
        self.assertEqual(self.floor()["shelves"]["assembly-reference"]["pages"][page], raised)

    def test_a_shelf_without_a_way_back_or_full_references_fails(self) -> None:
        self.write("library/notes-src/topics/asm/topic.json", json.dumps({"dir_name": "assembly-reference"}))
        self.write("library/index.html", '<a href="assembly-reference/index.html">Assembly</a><a href="electronics/00-contents.html">E</a>')
        self.write("library/electronics/00-contents.html", '<a href="../index.html">Library</a>')
        self.track()
        self.assertEqual(len(cl.connections(self.root)), 3)
        self.write("library/assembly-reference/x86.html", "<p>no references here</p>")
        self.assertEqual(len(cl.connections(self.root)), 4)
        self.write("library/assembly-reference/x86.html", '<h2 id="full-references">Full references</h2>')
        self.write("library/assembly-reference/index.html",
                   '<p>' + 'mov x0, x1 ' * 50 + '</p><a href="../index.html">Library</a>'
                   '<h2 id="full-references">Full references</h2><a href="../electronics/00-contents.html">E</a>')
        self.assertEqual(cl.connections(self.root), [])

    def test_the_repository_library_meets_its_floor(self) -> None:
        self.assertEqual(cl.main(["--root", str(ROOT)]), 0)


if __name__ == "__main__":
    unittest.main()
