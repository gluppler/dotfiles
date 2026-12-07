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

    def test_zero_inert_and_never_applied_motion_is_static(self) -> None:
        static = [
            "transition: 0.0s", "transition: all 0s", "transition: color 0s", "animation: x 0s",
            "transition: inherit", "transition: initial", "transition: unset", "transition: NONE",
            "animation: ghost 1s", "animation: go 1s; animation-play-state: paused",
        ]
        for decl in static:
            css = f".c {{ {decl}; }} @keyframes go {{}} {REDUCED}"
            self.assertEqual(check_design.html_violations("p", f"<style>{css}</style>")[0]["detail"],
                             "no transition, keyframes or animation frame", decl)
        for wrapper in ("@media print {{ {} }}", "@media (max-width: 0) {{ {} }}", "{}"):
            css = wrapper.format("@keyframes go {} ") + REDUCED
            self.assertEqual(len(check_design.html_violations("p", f"<style>{css}</style>")), 1, wrapper)
        for wrapper in ("@media print {{ {} }}", "@media (max-width: 0) {{ {} }}"):
            css = wrapper.format(".c { transition: opacity 1s; }") + REDUCED
            self.assertEqual(len(check_design.html_violations("p", f"<style>{css}</style>")), 1, wrapper)

    def test_real_motion_counts_wherever_it_is_written(self) -> None:
        live = [
            "<style>@media (prefers-reduced-motion: no-preference) { .c { transition: opacity .2s; } }</style>",
            "<style>:root { --t: 180ms; } .c { transition: opacity var(--t); } " + REDUCED + "</style>",
            "<style>" + REDUCED + "</style><script>el.style.transition = 'opacity .3s';</script>",
        ]
        for page in live:
            details = [v["detail"] for v in check_design.html_violations("p", page)]
            self.assertNotIn("no transition, keyframes or animation frame", details, page)
        inert = "<script type='text/plain'>requestAnimationFrame(f)</script><template><style>.c{transition:opacity 1s}</style></template>"
        self.assertEqual(check_design.html_violations("p", inert)[0]["detail"], "no transition, keyframes or animation frame")

    def test_figures_count_only_animation_that_runs_by_itself(self) -> None:
        css = "@keyframes go {} " + REDUCED
        never = [
            (".x:not(.spin) { animation: go 1s; }", '<g class="spin"></g>'),
            (".spin:hover { animation: go 1s; }", '<g class="spin"></g>'),
            (".spin { animation: go 1s; animation-play-state: paused; }", '<g class="spin"></g>'),
            (".spin { animation: go 0s; }", '<g class="spin"></g>'),
            (".spin { animation: missing 1s; }", '<g class="spin"></g>'),
            ("@media print { .spin { animation: go 1s; } }", '<g class="spin"></g>'),
            (".spin { animation: go 1s; }", '<g class="spin" hidden></g>'),
            (".spin { animation: go 1s; }", '<g class="spin" style="display:none"></g>'),
            (".spin { animation: go 1s; }", "<text>spin</text>"),
            ("", '<animate begin="click" dur="1s"/>'),
            ("", '<animate dur="0s"/>'),
        ]
        for rule, body in never:
            html = f"<style>{rule} {css}</style><figure><svg>{body}</svg></figure>"
            self.assertEqual(check_design.animated_figures(html), (1, 0), (rule, body))
        runs = f"<style>.spin {{ animation: go 1s; }} {css}</style><figure><svg><g class='spin'></g></svg></figure>"
        self.assertEqual(check_design.animated_figures(runs), (1, 1))
        smil = '<figure><svg><animate attributeName="x" begin="0.5s" dur="2s"/></svg></figure>'
        self.assertEqual(check_design.animated_figures(smil), (1, 1))
        v3d = f"<style>.spin {{ animation: go 1s; }} {css}</style><figure class='v3d'><g class='spin'></g></figure>"
        self.assertEqual(check_design.animated_figures(v3d), (1, 0))

    def test_3d_and_network_detection_cover_every_spelling(self) -> None:
        for css in (".c { rotate: x 30deg; }", ".c { rotate: 1 0 0 30deg; }", ".c { scale: 1 1 2; }",
                    ".c { translate: 0 0 4px; }", "navigator.gpu"):
            self.assertIn("three_d", [v["rule"] for v in check_design.html_violations("p", f"<style>{css}</style>")], css)
        for flat in (".c { rotate: 30deg; }", ".c { scale: 1.02; }", ".c { translate: 4px 2px; }"):
            self.assertNotIn("three_d", [v["rule"] for v in check_design.html_violations("p", f"<style>{flat}</style>")], flat)
        for markup in ('<img srcset="https://x/a.png 1x">', '<img src="//cdn.x/a.png">',
                       '<svg><image href="https://x/a.png"/></svg>', "<script>fetch('https://x/api')</script>"):
            self.assertIn("offline", [v["rule"] for v in check_design.html_violations("p", markup)], markup)
        self.assertEqual(len(check_design.v3d_figures('<figure title="a>b" class=v3d id=f></figure>')), 1)

    def test_qml_loop_bindings_cannot_be_constant(self) -> None:
        for running in ("true ? visible : false", "true || visible", "!false", "(true)", "1 === 1", "alwaysOn", "visible || true"):
            qml = "Item {\n property bool reducedMotion\n Behavior on x { NumberAnimation {} }\n SequentialAnimation { loops: Animation.Infinite; running: " + running + " } }"
            self.assertEqual(len(check_design.qml_violations("q", qml)), 1, running)
        for loop in ("loops: 1000000", "Timer { repeat: !false", "QtQuick.Timer { repeat: true", "FrameAnimation {"):
            qml = "Item {\n property bool reducedMotion\n Behavior on x { NumberAnimation {} }\n " + loop + " } }"
            self.assertEqual(len(check_design.qml_violations("q", qml)), 1, loop)
        strings = 'Item { property string a: "reducedMotion NumberAnimation" }'
        self.assertEqual(len(check_design.qml_violations("q", strings)), 2)

    def test_undrawn_3d_figures_cannot_hide_behind_invisible_shapes(self) -> None:
        for shape in ('<path hidden d="M0 0"/>', '<rect width="0" height="4"/>', '<template><path d="M0 0"/></template>',
                      '<path style="display:none" d="M0 0"/>'):
            self.assertFalse(check_design._drawn(check_design._markup(shape)), shape)
        self.assertTrue(check_design._drawn('<path d="M0 0L4 4"/>'))

    def test_coverage_reaches_nested_and_root_pages_and_needs_roots(self) -> None:
        self.write("loose.html", "<p></p>")
        (self.root / "notes" / "deep").mkdir()
        self.write("notes/deep/page.html", "<p></p>")
        found = {v["path"] for v in self.run_gate(manifest())["violations"] if v["rule"] == "coverage"}
        self.assertEqual(found, {"loose.html", "notes/deep/page.html"})
        excluded = manifest(coverage={"html_roots": ["."], "qml_roots": ["**/*.qml"], "excluded": [
            {"path": "loose.html", "reason": "fixture"}, {"path": "notes/deep", "reason": "fixture"}]})
        self.assertNotIn("coverage", [v["rule"] for v in self.run_gate(excluded)["violations"]])
        for bad in ({"html_roots": [], "qml_roots": ["**/*.qml"]}, {"html_roots": ["missing"], "qml_roots": ["**/*.qml"]}):
            self.assertTrue(self.run_gate(manifest(coverage=bad))["errors"], bad)
        no_cover = manifest()
        del no_cover["coverage"]
        self.assertTrue(self.run_gate(no_cover)["errors"])

    def test_one_shot_loops_and_timers_in_any_spacing_pass(self) -> None:
        for body in ("A { loops: 1 }", "A { loops:  1 }", "A { loops:\t1}", "Timer { repeat: false }", "Timer { repeat:  false; interval: 5 }"):
            qml = "Item {\n property bool reducedMotion\n Behavior on x { NumberAnimation {} }\n " + body + " }"
            self.assertEqual(check_design.qml_violations("q", qml), [], body)

    def test_one_pending_detail_covers_one_violation(self) -> None:
        loops = "Item {\n property bool reducedMotion\n Behavior on x { NumberAnimation {} }\n" + \
            " A { loops: Animation.Infinite }\n B { loops: Animation.Infinite } }"
        self.write("qml/a.qml", loops)
        detail = "repeating animation or timer without a bound running:"
        one = self.run_gate(manifest(pending=[pending("qml/a.qml", "qml_motion", detail)]))
        self.assertFalse(one["ok"])
        two = self.run_gate(manifest(pending=[pending("qml/a.qml", "qml_motion", detail, detail)]))
        self.assertTrue(two["ok"], two)

    def test_linked_stylesheet_resolution_and_pre_code_false_positives(self) -> None:
        self.write("notes/ref.css", f".a {{ transition: opacity 150ms; }} {REDUCED}")
        self.write("notes/a.html", '<link rel="stylesheet" href="ref.css"/><pre><code>src = `\n//</code></pre>')
        self.assertTrue(self.run_gate(manifest())["ok"])
        self.write("notes/ref.css", ".a { transition: opacity 150ms; }")
        self.assertEqual(self.rules(self.run_gate(manifest())), [("notes/a.html", "html_motion")])
        self.write("notes/ref.css", f".a {{ transition: opacity 150ms; }} {REDUCED}")
        self.write("notes/a.html", '<link rel="stylesheet" href="ref.css"/><img src="//example.com/a.png"/>')
        self.assertEqual(self.rules(self.run_gate(manifest())), [("notes/a.html", "offline")])

    def test_repository_gate_passes(self) -> None:
        res = subprocess.run([sys.executable, "-B", str(ROOT / "tools/check_design.py")], capture_output=True, text=True)
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)


if __name__ == "__main__":
    unittest.main()
