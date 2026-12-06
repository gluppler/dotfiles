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

REDUCED = "@media (prefers-reduced-motion: reduce) { * { transition: none; animation: none; } }"
MOTION = f"<style>.c {{ transition: transform 160ms; }} {REDUCED}</style>"
ANIMATED_FIG = '<figure><svg><g class="run"></g></svg></figure>'
STATIC_FIG = "<figure><svg><g></g></svg></figure>"
CHAPTER_STYLE = "<style>.run { animation: go 1s; } @keyframes go {} " + REDUCED + "</style>"
QML_OK = "Item { property bool reducedMotion: false\n Behavior on x { NumberAnimation { duration: reducedMotion ? 0 : 160 } } }"


def manifest(**overrides) -> dict:
    base = {
        "version": 2,
        "html_surfaces": ["mockups/*.html", "notes/*.html"],
        "chapters": {"glob": "ch/[0-9][0-9]-*.html", "min_animated_share": 0.25, "exempt": []},
        "qml": {"glob": "qml/*.qml", "exempt": []},
        "three_d": [],
        "pending": [],
        "coverage": {"html_roots": ["."], "qml_roots": ["**/*.qml"], "excluded": []},
    }
    base.update(overrides)
    return base


def pending(path: str, rule: str, *details: str) -> dict:
    return {"path": path, "rule": rule, "task": "phase-x", "details": list(details)}


class DesignGateTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        for sub in ("mockups", "notes", "ch", "qml"):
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

    def details(self, html: str) -> list[str]:
        return [v["detail"] for v in check_design.html_violations("a.html", html)]

    def test_static_page_fails_and_animated_one_passes(self) -> None:
        self.write("mockups/a.html", "<p>static</p>")
        self.assertEqual(self.rules(self.run_gate(manifest())), [("mockups/a.html", "html_motion")])
        self.write("mockups/a.html", MOTION)
        self.assertTrue(self.run_gate(manifest())["ok"])

    def test_reduced_motion_block_and_comments_are_not_motion(self) -> None:
        self.assertEqual(self.details(f"<style>{REDUCED}</style>"), ["no transition, keyframes or animation frame"])
        commented = f"<!-- transition: x --><style>/* animation: go 1s */ .a {{ transition: none }} {REDUCED}</style>"
        self.assertEqual(self.details(commented), ["no transition, keyframes or animation frame"])

    def test_motion_without_reduced_motion_path_fails(self) -> None:
        self.assertIn("prefers-reduced-motion", self.details("<style>.c { transition: opacity 120ms; }</style>")[0])

    def test_animation_frame_loop_must_respect_visibility(self) -> None:
        loop = f"<style>{REDUCED}</style><script>requestAnimationFrame(f)</script>"
        self.assertEqual(self.details(loop), ["animation frame loop not bound to visibility"])
        self.assertEqual(self.details(loop.replace("</script>", "document.hidden</script>")), [])

    def test_only_loads_count_as_network_fetches(self) -> None:
        self.assertEqual(self.details(MOTION + '<a href="https://example.org/">site</a>'), [])
        for tag in ('<img src="http://x/y.png">', '<link rel="stylesheet" href="https://x/c.css">'):
            self.assertEqual(self.details(MOTION + tag), ["fetches a network resource"])

    def test_3d_css_fails_on_every_surface_but_prose_does_not(self) -> None:
        tilted = MOTION.replace("160ms;", "160ms; perspective: 600px; transform: rotateY(25deg);")
        self.assertEqual(self.details(tilted), ["3D transform or WebGL outside a listed figure"])
        self.write("notes/a.html", tilted)
        self.assertEqual(self.rules(self.run_gate(manifest())), [("notes/a.html", "three_d")])
        self.assertEqual(self.details(MOTION + "<p>Historical perspective (1970s)</p>"), [])

    def test_chapter_share_uses_exact_ceiling(self) -> None:
        self.assertEqual([check_design.needed_animated(t, s) for t, s in ((25, 0.28), (4, 0.25), (5, 0.25), (0, 0.25))],
                         [7, 1, 2, 1])
        self.write("ch/01-a.html", CHAPTER_STYLE + ANIMATED_FIG + STATIC_FIG * 3)
        self.assertTrue(self.run_gate(manifest())["ok"])
        self.write("ch/01-a.html", CHAPTER_STYLE + ANIMATED_FIG + STATIC_FIG * 4)
        self.assertEqual(self.rules(self.run_gate(manifest())), [("ch/01-a.html", "chapter_motion")])

    def test_only_running_animation_subjects_count(self) -> None:
        ancestor = "<style>.fig .never { animation: go 1s } " + REDUCED + "</style>"
        self.assertEqual(check_design.animated_figures(ancestor + '<figure class="fig"></figure>'), (1, 0))
        self.assertEqual(check_design.animated_figures(CHAPTER_STYLE + '<figure><g class="none"></g></figure>'), (1, 0))
        idle = '<figure><animate begin="indefinite"/></figure>'
        self.assertEqual(check_design.animated_figures(idle), (1, 0))

    def test_3d_figure_is_not_motion_and_nested_figures_count_once(self) -> None:
        nested = ('<figure class="views"><figure class="v3d" id="m-a"><svg><path/></svg></figure>'
                  '<figure><g class="run"></g></figure></figure>')
        self.assertEqual(check_design.animated_figures(CHAPTER_STYLE + nested + STATIC_FIG), (2, 1))
        lone_3d = '<figure class="v3d" id="m-b"><svg><path/></svg></figure>'
        self.assertEqual(check_design.animated_figures(CHAPTER_STYLE + lone_3d), (1, 0))

    def test_unlisted_reordered_missing_and_undrawn_3d_figures_fail(self) -> None:
        self.write("ch/01-a.html", CHAPTER_STYLE + ANIMATED_FIG + '<figure id="m-x" class="v3d wide"><svg><path/></svg></figure>')
        self.assertEqual(self.rules(self.run_gate(manifest())), [("ch/01-a.html#m-x", "three_d")])
        listed = [{"page": "ch/01-a.html", "id": "m-x", "reason": "Rotation in space."}]
        self.assertTrue(self.run_gate(manifest(three_d=listed))["ok"])
        self.write("ch/01-a.html", CHAPTER_STYLE + ANIMATED_FIG + '<figure class="v3d" id="m-x"><svg><g class="scene"></g></svg></figure>')
        self.assertEqual([v["detail"] for v in self.run_gate(manifest(three_d=listed))["violations"]],
                         ["3D figure without a static drawing"])
        listed.append({"page": "ch/01-a.html", "id": "m-gone", "reason": "Removed figure."})
        self.assertIn(("ch/01-a.html#m-gone", "three_d"), self.rules(self.run_gate(manifest(three_d=listed))))

    def test_qml_loops_need_their_own_bound_running(self) -> None:
        self.write("qml/A.qml", "Item { x: 1 }")
        self.assertEqual(len(self.run_gate(manifest())["violations"]), 2)
        self.write("qml/A.qml", QML_OK)
        self.assertTrue(self.run_gate(manifest())["ok"])
        bad = {
            "unbound": "SequentialAnimation { loops: Animation.Infinite; NumberAnimation {} }",
            "literal": "SequentialAnimation { loops: Animation.Infinite; running: true }",
            "child": "SequentialAnimation { loops: Animation.Infinite; NumberAnimation { running: visible } }",
            "comment": "SequentialAnimation { loops: Animation.Infinite // running: visible\n }",
            "minus one": "NumberAnimation { loops: -1 }",
            "timer": "Timer { interval: 16; repeat: true; running: true }",
        }
        for name, loop in bad.items():
            self.write("qml/A.qml", QML_OK.replace("} }", "}\n " + loop + " }"))
            self.assertIn("running:", self.run_gate(manifest())["violations"][0]["detail"], name)
        self.write("qml/A.qml", QML_OK.replace("} }", "}\n NumberAnimation { loops: -1; running: root.visible } }"))
        self.assertTrue(self.run_gate(manifest())["ok"])

    def test_exemptions_need_reasons(self) -> None:
        self.write("ch/12-f.html", "<p>formulas</p>")
        exempt = {"glob": "ch/[0-9][0-9]-*.html", "min_animated_share": 0.25,
                  "exempt": [{"path": "ch/12-f.html", "reason": "Index without figures."}]}
        self.assertTrue(self.run_gate(manifest(chapters=exempt))["ok"])
        exempt["exempt"][0]["reason"] = " "
        self.assertTrue(self.run_gate(manifest(chapters=exempt))["errors"])

    def test_pending_is_exact_and_can_only_shrink(self) -> None:
        self.write("notes/a.html", "<p>static</p>")
        tracked = [pending("notes/a.html", "html_motion", "no transition, keyframes or animation frame")]
        result = self.run_gate(manifest(pending=tracked))
        self.assertTrue(result["ok"])
        self.assertEqual(result["pending"][0]["task"], "phase-x")
        self.write("notes/new.html", "<p>new static page</p>")
        self.assertEqual(self.rules(self.run_gate(manifest(pending=tracked))), [("notes/new.html", "html_motion")])
        (self.root / "notes/new.html").unlink()
        self.write("notes/a.html", MOTION)
        result = self.run_gate(manifest(pending=tracked))
        self.assertFalse(result["ok"])
        self.assertEqual(result["stale_pending"][0]["path"], "notes/a.html")

    def test_pending_detail_swap_is_caught(self) -> None:
        self.write("qml/A.qml", "Item { property bool reducedMotion\n Behavior on x {} }")
        tracked = [pending("qml/A.qml", "qml_motion", "no animation or Behavior on state changes")]
        self.write("qml/A.qml", QML_OK.replace("} }", "}\n NumberAnimation { loops: -1 } }"))
        result = self.run_gate(manifest(pending=tracked))
        self.assertEqual([v["detail"] for v in result["violations"]], ["repeating animation or timer without a bound running:"])
        self.assertTrue(result["stale_pending"])

    def test_pending_entries_must_be_exact_and_complete(self) -> None:
        for entry in ({"path": "x", "rule": "html_motion", "task": "t"}, pending("notes/*.html", "html_motion", "d")):
            self.assertTrue(self.run_gate(manifest(pending=[entry]))["errors"])

    def test_uncovered_pages_and_qml_fail(self) -> None:
        (self.root / "shelf").mkdir()
        self.write("shelf/a.html", MOTION)
        self.write("qml/../Adapter.qml", "QtObject {}")
        self.assertEqual(sorted(self.rules(self.run_gate(manifest()))),
                         [("Adapter.qml", "coverage"), ("shelf/a.html", "coverage")])
        cover = {"html_roots": ["."], "qml_roots": ["**/*.qml"],
                 "excluded": [{"path": "shelf", "reason": "Fixture shelf."}]}
        qml = {"glob": "qml/*.qml", "exempt": [{"path": "Adapter.qml", "reason": "No visual output."}]}
        self.assertTrue(self.run_gate(manifest(coverage=cover, qml=qml))["ok"])

    def test_repository_gate_passes(self) -> None:
        res = subprocess.run([sys.executable, "-B", str(ROOT / "tools/check_design.py")], capture_output=True, text=True)
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)


if __name__ == "__main__":
    unittest.main()
