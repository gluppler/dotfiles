import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class ElectronicsPartsQuizzesTests(unittest.TestCase):
    def test_all_chapters_14_to_23_have_quizzes_and_unique_ids(self) -> None:
        contents_html = (ROOT / "library/electronics/00-contents.html").read_text("utf-8")
        for chapter in (
            "01-symbols.html",
            "11-badges.html",
            "14-resistors.html",
            "15-capacitors.html",
            "16-inductors.html",
            "17-discretes.html",
            "18-ics.html",
            "19-memory.html",
            "20-parts.html",
            "21-smith-chart.html",
            "22-rf-and-em.html",
            "23-verilog-and-fpgas.html",
        ):
            self.assertIn(f'data-progress="{chapter}"', contents_html)

        seen: set[str] = set()
        for html in sorted((ROOT / "library/electronics").glob("*.html")):
            for qid in re.findall(r'class="quiz" id="([^"]+)"', html.read_text("utf-8")):
                self.assertNotIn(qid, seen, f"duplicate quiz id {qid}")
                seen.add(qid)
        self.assertGreaterEqual(len(seen), 52)


if __name__ == "__main__":
    unittest.main()
