import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ELEC_SRC = ROOT / "library/electronics-src"
ELEC_OUT = ROOT / "library/electronics"


class ElectronicsQuizzesTests(unittest.TestCase):
    def test_build_check_passes_and_contents_progress_matches(self) -> None:
        res = subprocess.run(
            [sys.executable, "-B", str(ELEC_SRC / "build.py"), "--check"],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(res.returncode, 0, res.stderr)

        sys.path.insert(0, str(ELEC_SRC))
        try:
            import quizzes
        finally:
            sys.path.pop(0)

        contents_html = (ELEC_OUT / "00-contents.html").read_text("utf-8")
        self.assertIn('class="forget"', contents_html)
        for name in quizzes.CHAPTER_QUIZZES:
            total = quizzes.count_for(name)
            self.assertGreater(total, 0)
            self.assertIn(f'data-progress="{name}.html" data-total="{total}"', contents_html)
            html = (ELEC_OUT / f"{name}.html").read_text("utf-8")
            self.assertIn('data-exam=', html)
            self.assertIn('class="hint"', html)
            self.assertIn('class="solution"', html)
            self.assertIn("script-src 'sha256-", html)

    def test_runtime_js_accepts_every_numeric_quiz_answer(self) -> None:
        specs = []
        for html_path in sorted(ELEC_OUT.glob("*.html")):
            text = html_path.read_text("utf-8")
            for raw in re.findall(r'data-quiz="([^"]+)"', text):
                spec = json.loads(raw.replace("&quot;", '"'))
                if spec.get("kind") == "number":
                    specs.append(spec)
        self.assertGreaterEqual(len(specs), 18)

        runtime_path = ELEC_SRC / "runtime.js"
        res = subprocess.run(
            [
                "node",
                "-e",
                r"""
const assert = require("node:assert/strict");
const core = require(process.argv[1]);
const specs = JSON.parse(process.argv[2]);
for (const s of specs) {
  const formatted = core.show([s.value, 0], s.unit || "");
  const parsed = core.typed(formatted, s.unit || "");
  assert.ok(core.near(parsed, s.value, s.tol || 0.02, s.abs), formatted);
}
""",
                str(runtime_path),
                json.dumps(specs),
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(res.returncode, 0, res.stderr)


if __name__ == "__main__":
    unittest.main()
