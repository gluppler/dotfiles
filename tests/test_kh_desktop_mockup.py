import re
import sys
import unittest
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
    def test_command_menu_matches_the_interaction_architecture(self) -> None:
        self.assertEqual(list(desk.COMMANDS), ["Launch", "Windows", "Workspaces", "System"])
        self.assertEqual(set(desk.ROOT_DESC), set(desk.COMMANDS))
        for entries in desk.COMMANDS.values():
            for label, binding, description, _ in entries:
                self.assertTrue(label and binding and description.endswith("."), label)

    def test_drive_forms_are_base_plus_the_four_workflow_modes(self) -> None:
        self.assertEqual([name for _, name, _, _ in desk.FORMS], ["Base", "Engineering", "Research", "Focus", "Presentation"])

    def test_pause_menu_covers_the_control_center(self) -> None:
        tabs = {tab: actions for tab, actions in desk.PAUSE}
        self.assertEqual(list(tabs), ["Status", "Audio", "Network", "Bluetooth", "Display", "Save Point", "Power"])
        commands = " ".join(cmd for actions in tabs.values() for _, _, cmd, _ in actions)
        for tool in ("wpctl", "iwctl", "bluetoothctl", "nvd diff", "systemctl suspend", "systemctl poweroff"):
            self.assertIn(tool, commands)
        self.assertIn("state.confirm===state.act", SCRIPT)

    def test_every_documented_key_is_handled(self) -> None:
        table = SCRIPT[SCRIPT.index("const keys={"):SCRIPT.index("for(let i=1")]
        starts = [(m.start(), m.group(1)) for m in re.finditer(r"(?:\{|\n|,)(desk|cmd|map|drive|pause):\{", table)]
        modes = {name: table[pos:(starts[i + 1][0] if i + 1 < len(starts) else len(table))] for i, (pos, name) in enumerate(starts)}
        expected = {
            "desk": ["' '", "Escape", "w", "d", "t", "']'", "'['", "r", "n", "h", "ArrowDown", "ArrowUp"],
            "cmd": ["ArrowDown", "j", "ArrowUp", "k", "Enter", "l", "Escape", "h"],
            "map": ["ArrowRight", "l", "ArrowLeft", "h", "Enter", "Escape"],
            "drive": ["ArrowRight", "ArrowLeft", "Enter", "Escape"],
            "pause": ["Tab", "ArrowDown", "j", "ArrowUp", "k", "Enter", "Escape"],
        }
        self.assertEqual(sorted(modes), sorted(expected))
        for mode, keys in expected.items():
            for key in keys:
                self.assertRegex(modes[mode], r"[{,\n]" + re.escape(key) + r":", f"{mode} {key}")
        self.assertIn("keys.desk[String(i)]", SCRIPT)
        self.assertIn("keys.drive[k]", SCRIPT)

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
        self.assertIn("GiB free", BODY)

    def test_desktop_has_no_3d(self) -> None:
        self.assertNotRegex(CSS + SCRIPT, r"perspective|preserve-3d|rotate[XY]\(|translateZ|translate3d|webgl")


if __name__ == "__main__":
    unittest.main()
