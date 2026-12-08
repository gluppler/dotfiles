import re
import sys
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import build_kh_mockups
import kh_desktop_mockup as desk

PALETTE = build_kh_mockups.parse_palette(ROOT / "theme/kingdom-hearts/palette.nix")
BODY, CSS, SCRIPT = desk.render(PALETTE)


def rule(selector: str) -> str:
    match = re.search(re.escape(selector) + r"\{([^}]*)\}", CSS)
    return match.group(1) if match else ""


class DesktopMockupTests(unittest.TestCase):
    def test_mockups_use_relative_css_lengths(self) -> None:
        for render in (build_kh_mockups.render_index, build_kh_mockups.render_system_a, build_kh_mockups.render_system_b):
            with self.subTest(view=render.__name__):
                self.assertNotRegex(render(PALETTE), r"\dpx\b")

    def test_mockups_omit_machine_identity_and_sample_generation_numbers(self) -> None:
        for render in (build_kh_mockups.render_index, build_kh_mockups.render_system_a, build_kh_mockups.render_system_b):
            with self.subTest(view=render.__name__):
                self.assertNotRegex(render(PALETTE), r"(?i)\b(?:thinkpad|niri|142|143)\b|世代\s*\d+|試作番号")

    def test_desktop_uses_valid_tag_names_for_japanese_labels(self) -> None:
        tags = set()

        class Tags(HTMLParser):
            def handle_starttag(self, tag, attrs):
                tags.add(tag)

        Tags().feed(BODY)
        self.assertEqual(sorted(tag for tag in tags if not tag.isascii()), [])

    def test_command_menu_matches_the_interaction_architecture(self) -> None:
        self.assertEqual(list(desk.COMMANDS), ["起動", "窓操作", "作業領域", "機能"])
        self.assertEqual(set(desk.ROOT_DESC), set(desk.COMMANDS))
        for entries in desk.COMMANDS.values():
            for label, binding, description, _ in entries:
                self.assertTrue(label and binding and description.endswith("。"), label)

    def test_drive_forms_are_base_plus_the_four_workflow_modes(self) -> None:
        self.assertEqual([key for key, _, _, _ in desk.FORMS], ["base", "engineering", "research", "focus", "presentation"])

    def test_pause_menu_covers_the_control_center(self) -> None:
        tabs = {tab: actions for tab, actions in desk.PAUSE}
        self.assertEqual(list(tabs), ["状態", "音声", "通信", "機器", "表示", "記録", "電源"])
        commands = " ".join(cmd for actions in tabs.values() for _, _, cmd, _ in actions)
        for tool in ("wpctl", "iwctl", "bluetoothctl", "nvd diff", "systemctl suspend", "systemctl poweroff"):
            self.assertIn(tool, commands)
        self.assertEqual([command for _, _, command, kind in tabs["通信"] if kind == "vpn"],
                         ["vpn-switch on", "vpn-switch off"])
        self.assertIn("state.confirm===state.act", SCRIPT)

    def test_reference_layouts_preserve_the_desktop_and_pause_compositions(self) -> None:
        self.assertIn('id="track" inert', BODY)
        self.assertIn('aria-label="稼働状況"', BODY)
        self.assertIn("right:.85cqw", rule(".telemetry"))
        self.assertIn("inset:1cqw", rule(".pause"))
        for widget in ("clock-widget", "media-widget", "queue-widget", "route-widget"):
            self.assertIn(widget, BODY)
        for part in ('class="tabs"', 'id="acts"', 'id="desc"', 'id="work"', 'class="pause-footer"'):
            self.assertIn(part, BODY)

    def test_reference_chrome_keeps_controls_at_the_top_and_progress_with_playback(self) -> None:
        bar = BODY.split('aria-label="作業状態"', 1)[1].split("</nav>", 1)[0]
        for control in ('id="windowsView"', 'id="openCommand"', "data-open-pause"):
            self.assertIn(control, bar)
        self.assertNotIn("desktop-strip", BODY)
        for selector in ("media-widget", "hud-frame"):
            deck = BODY.split(f'class="{selector}', 1)[1].split("</section>", 1)[0]
            self.assertRegex(deck, r'<progress\b[^>]*aria-label="[^"]+"')

    def test_desktop_and_pause_roles_have_one_typography_rule(self) -> None:
        rules = [
            {selector.strip() for selector in selectors.split(",")}
            for selectors, declarations in re.findall(r"([^{}]+)\{([^{}]*)\}", CSS)
            if re.search(r"(?:^|;)\s*(?:font(?:-[\w-]+)?|line-height)\s*:", declarations)
        ]
        for role in (
            {".widget h3", ".telemetry-card h4", ".tabs button", ".acts li", ".desc h5", ".work-shell h4"},
            {".telemetry-card p", ".pause-heading p", ".desc p", ".work"},
            {".worlds li", ".clock", ".status li", ".pause-head", ".pause-footer"},
            {".clock b", ".clock span", ".pause-head time"},
            {".bar-mark", ".status .desk-button", ".pause-footer button"},
        ):
            with self.subTest(role=sorted(role)):
                self.assertEqual([rule for rule in rules if rule & role], [role])

    def test_every_documented_key_is_handled(self) -> None:
        table = SCRIPT[SCRIPT.index("const keys={"):SCRIPT.index("for(let i=1")]
        starts = [(m.start(), m.group(1)) for m in re.finditer(r"(?:\{|\n|,)(desk|cmd|map|drive|pause):\{", table)]
        modes = {name: table[pos:(starts[i + 1][0] if i + 1 < len(starts) else len(table))] for i, (pos, name) in enumerate(starts)}
        expected = {
            "desk": ["' '", "Escape", "v", "w", "d", "t", "']'", "'['", "r", "n", "h", "ArrowDown", "ArrowUp"],
            "cmd": ["ArrowDown", "j", "ArrowUp", "k", "Enter", "l", "Escape", "h"],
            "map": ["ArrowRight", "l", "ArrowLeft", "h", "Enter", "Escape"],
            "drive": ["ArrowRight", "ArrowLeft", "Enter", "Escape"],
            "pause": ["Tab", "ArrowDown", "j", "ArrowUp", "k", "h", "l", "Enter", "Escape"],
        }
        self.assertEqual(sorted(modes), sorted(expected))
        for mode, keys in expected.items():
            for key in keys:
                self.assertRegex(modes[mode], r"[{,\n]" + re.escape(key) + r":", f"{mode} {key}")
        self.assertIn("keys.desk[String(i)]", SCRIPT)
        self.assertIn("keys.drive[k]", SCRIPT)
        self.assertIn("keys.cmd[String(i+1)]", SCRIPT)

    def test_exits_are_faster_than_entries(self) -> None:
        self.assertIn("transition-duration:var(--fast)", rule(".cmd.closed"))
        self.assertIn("var(--base)", rule(".toast"))
        self.assertIn("var(--fast)", rule(".toast.out"))
        self.assertIn("450ms", rule(".g-trail"))

    def test_ambient_motion_is_opt_in_and_pauses_when_hidden(self) -> None:
        self.assertIn("display:none", rule(".mote"))
        self.assertIn('.stage[data-profile="cinematic"] .mote{display:block', CSS)
        self.assertIn('.stage:not(.on) .mote,.stage[data-ambient="paused"] .mote{animation-play-state:paused}', CSS)
        self.assertIn("IntersectionObserver", SCRIPT)
        self.assertIn("visibilitychange", SCRIPT)

    def test_reduced_motion_keeps_state_changes(self) -> None:
        self.assertIn("prefers-reduced-motion", CSS)
        self.assertIn("transition-property:opacity,color,background-color,border-color,stroke", CSS)
        self.assertIn("st.classList.toggle('rm')", SCRIPT)

    def test_gauges_map_to_system_resources(self) -> None:
        for key in ("gaugeHpEmerald", "gaugeMpCobalt", "accentGold", "stateDanger"):
            self.assertIn(PALETTE[key], BODY, key)
        self.assertIn("state.hp<15", SCRIPT)
        self.assertIn("battery", BODY)
        self.assertIn("GiB 空き", BODY)
        hud = BODY.split('id="hud"', 1)[1].split("</dl>", 1)[0]
        graphic, readings = hud.split("</svg>", 1)
        for reading in ("hpNum", "mpNum", "fcNum", "formName"):
            self.assertNotIn(reading, graphic)
            self.assertIn(f'id="{reading}"', readings)

    def test_desktop_uses_the_shared_local_asset_paths(self) -> None:
        rendered = build_kh_mockups.render_system_b(PALETTE)
        self.assertNotRegex(rendered, r'url\(["\']?reference/')
        self.assertIn(build_kh_mockups.REPO_WALLPAPER_BASE, rendered)

    def test_desktop_has_no_3d(self) -> None:
        self.assertNotRegex(CSS + SCRIPT, r"perspective|preserve-3d|rotate[XY]\(|translateZ|translate3d|webgl")


if __name__ == "__main__":
    unittest.main()
