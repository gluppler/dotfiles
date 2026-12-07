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
        subprocess.run(["git", "init", "-q", str(self.root)], check=True)
        self.write("library/assembly-reference/index.html", "<html><body><p>" + "mov x0, x1 " * 50 + "</p></body></html>")
        self.write("library/electronics-src/code/02-dc/ohm.arm.s", "ldr x0, =1\n" * 40)
        self.write("library/notes-src/build.py", "print(1)\n")
        self.track()
        self.assertEqual(self.run_gate(), 0)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def write(self, rel: str, text: str) -> None:
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)

    def track(self) -> None:
        subprocess.run(["git", "-C", str(self.root), "add", "-A"], check=True)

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
        self.write("library/assembly-reference/index.html",
                   '<p>' + 'mov x0, x1 ' * 50 + '</p><a href="../index.html">Library</a>'
                   '<h2 id="full-references">Full references</h2><a href="../electronics/00-contents.html">E</a>')
        self.assertEqual(cl.connections(self.root), [])

    def test_the_repository_library_meets_its_floor(self) -> None:
        floor = json.loads((ROOT / "library" / "content-floor.json").read_text())
        self.assertEqual(cl.compare(floor, cl.measure(ROOT)), [])
        self.assertEqual(cl.connections(ROOT), [])


if __name__ == "__main__":
    unittest.main()
