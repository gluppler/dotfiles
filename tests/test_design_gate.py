from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import check_design

REDUCED = "@media (prefers-reduced-motion: reduce) { * { transition: none; } }"
ANIMATED_FIG = '<figure><svg><g class="run"></g></svg></figure>'
STATIC_FIG = "<figure><svg><g></g></svg></figure>"
CHAPTER_STYLE = "<style>.run { animation: go 1s; } @keyframes go {} " + REDUCED + "</style>"
QML_OK = "Item { property bool reducedMotion: false\n Behavior on x { NumberAnimation { duration: reducedMotion ? 0 : 160 } } }"


def manifest(**overrides) -> dict:
    base = {
        "version": 1,
        "html_surfaces": ["mockups/*.html"],
        "flat_surfaces": ["mockups/*.html"],
        "chapters": {"glob": "ch/[0-9][0-9]-*.html", "min_animated_share": 0.25, "exempt": []},
        "qml": {"glob": "qml/*.qml", "exempt": []},
        "three_d": [],
        "pending": [],
    }
    base.update(overrides)
    return base


class DesignGateTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        for sub in ("mockups", "ch", "qml"):
            (self.root / sub).mkdir()

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def write(self, rel: str, text: str) -> None:
        (self.root / rel).write_text(text, encoding="utf-8")

    def run_gate(self, data: dict) -> dict:
        path = self.root / "manifest.json"
        path.write_text(json.dumps(data), encoding="utf-8")
        return check_design.check_design(self.root, path)

    def rules(self, result: dict) -> list[tuple[str, str]]:
        return [(v["path"], v["rule"]) for v in result["violations"]]

    def test_static_mockup_fails_and_animated_one_passes(self) -> None:
        self.write("mockups/a.html", "<p>static</p>")
        self.assertEqual(self.rules(self.run_gate(manifest())), [("mockups/a.html", "html_motion")])
        self.write("mockups/a.html", f"<style>.c {{ transition: transform 160ms; }} {REDUCED}</style>")
        self.assertTrue(self.run_gate(manifest())["ok"])

    def test_motion_without_reduced_motion_path_fails(self) -> None:
        self.write("mockups/a.html", "<style>.c { transition: opacity 120ms; }</style>")
        result = self.run_gate(manifest())
        self.assertIn("prefers-reduced-motion", result["violations"][0]["detail"])

    def test_animation_frame_loop_must_respect_visibility(self) -> None:
        loop = f"<style>{REDUCED}</style><script>requestAnimationFrame(f)</script>"
        self.write("mockups/a.html", loop)
        self.assertFalse(self.run_gate(manifest())["ok"])
        self.write("mockups/a.html", loop.replace("</script>", "document.hidden</script>"))
        self.assertTrue(self.run_gate(manifest())["ok"])

    def test_network_fetch_and_desktop_3d_fail(self) -> None:
        self.write("mockups/a.html", f'<style>{REDUCED} .c {{ transition: none; transform-style: preserve-3d; }}</style><img src="https://x/y.png">')
        self.assertEqual({r for _, r in self.rules(self.run_gate(manifest()))}, {"offline", "three_d"})

    def test_chapter_share_boundary_at_one_quarter(self) -> None:
        self.write("ch/01-a.html", CHAPTER_STYLE + ANIMATED_FIG + STATIC_FIG * 3)
        self.assertTrue(self.run_gate(manifest())["ok"])
        self.write("ch/01-a.html", CHAPTER_STYLE + ANIMATED_FIG + STATIC_FIG * 4)
        self.assertEqual(self.rules(self.run_gate(manifest())), [("ch/01-a.html", "chapter_motion")])

    def test_chapter_needs_one_animated_figure_even_when_small(self) -> None:
        self.write("ch/01-a.html", CHAPTER_STYLE + STATIC_FIG)
        self.assertFalse(self.run_gate(manifest())["ok"])

    def test_exempt_chapter_is_skipped_only_with_a_reason(self) -> None:
        self.write("ch/12-f.html", "<p>formulas</p>")
        exempt = {"glob": "ch/[0-9][0-9]-*.html", "min_animated_share": 0.25,
                  "exempt": [{"path": "ch/12-f.html", "reason": "Index without figures."}]}
        self.assertTrue(self.run_gate(manifest(chapters=exempt))["ok"])
        exempt["exempt"][0]["reason"] = " "
        self.assertTrue(self.run_gate(manifest(chapters=exempt))["errors"])

    def test_unlisted_and_missing_3d_figures_fail(self) -> None:
        self.write("ch/01-a.html", CHAPTER_STYLE + '<figure class="v3d" id="m-x-3d"></figure>')
        self.assertEqual(self.rules(self.run_gate(manifest())), [("ch/01-a.html#m-x-3d", "three_d")])
        listed = [{"page": "ch/01-a.html", "id": "m-x-3d", "reason": "Rotation in space."}]
        self.assertTrue(self.run_gate(manifest(three_d=listed))["ok"])
        listed.append({"page": "ch/01-a.html", "id": "m-gone-3d", "reason": "Removed figure."})
        self.assertEqual(self.rules(self.run_gate(manifest(three_d=listed))), [("ch/01-a.html#m-gone-3d", "three_d")])

    def test_qml_needs_motion_reduced_motion_and_bound_loops(self) -> None:
        self.write("qml/A.qml", "Item { x: 1 }")
        self.assertEqual(len(self.run_gate(manifest())["violations"]), 2)
        self.write("qml/A.qml", QML_OK)
        self.assertTrue(self.run_gate(manifest())["ok"])
        loop = QML_OK.replace("} }", "}\n SequentialAnimation { loops: Animation.Infinite\n NumberAnimation {} } }")
        self.write("qml/A.qml", loop)
        self.assertIn("running:", self.run_gate(manifest())["violations"][0]["detail"])
        self.write("qml/A.qml", loop.replace("loops: Animation.Infinite", "running: visible\n loops: Animation.Infinite"))
        self.assertTrue(self.run_gate(manifest())["ok"])

    def test_pending_entry_tracks_violation_and_goes_stale_once_fixed(self) -> None:
        self.write("mockups/a.html", "<p>static</p>")
        pending = [{"path": "mockups/*.html", "rule": "html_motion", "task": "phase-x"}]
        result = self.run_gate(manifest(pending=pending))
        self.assertTrue(result["ok"])
        self.assertEqual(result["pending"][0]["task"], "phase-x")
        self.write("mockups/a.html", f"<style>.c {{ transition: opacity 1s; }} {REDUCED}</style>")
        result = self.run_gate(manifest(pending=pending))
        self.assertFalse(result["ok"])
        self.assertEqual(result["stale_pending"], pending)

    def test_pending_entry_needs_a_task(self) -> None:
        result = self.run_gate(manifest(pending=[{"path": "x", "rule": "html_motion"}]))
        self.assertFalse(result["ok"])

    def test_repository_gate_passes(self) -> None:
        res = subprocess.run([sys.executable, "-B", str(ROOT / "tools/check_design.py")], capture_output=True, text=True)
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)


if __name__ == "__main__":
    unittest.main()
