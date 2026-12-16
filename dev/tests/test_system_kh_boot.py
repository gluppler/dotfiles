import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class SystemKhBootTests(unittest.TestCase):
    def test_kh_boot_configures_limine_plymouth_sddm_and_recovery_disables_visuals(self) -> None:
        src = (ROOT / "modules/system/kh-boot.nix").read_text("utf-8")
        for token in (
            "workstation.khBoot.enableGreeter",
            "boot.loader.limine.style",
            "boot.plymouth",
            'font = lib.mkDefault "${stockFonts}/share/fonts/opentype/KHData.otf"',
            'logo = Image("emblem.png")',
            "fill_sprite.SetImage(fill.Scale(width, bar_h))",
            "Plymouth.SetDisplayNormalFunction",
            "kingdom-hearts",
            "services.displayManager.sddm",
            "wayland.enable = true",
            "Main.qml",
            "lightCanvas",
            "lightSelectBarStart",
            "lightCursorGlow",
            "lightDescStrip",
            "KeyNavigation.tab: sessionBox",
            "Keys.onSpacePressed",
            "Keys.onEnterPressed",
        ):
            self.assertIn(token, src)

        host_src = (ROOT / "hosts/nixos/default.nix").read_text("utf-8")
        self.assertIn("boot.plymouth.enable = lib.mkForce false", host_src)
        self.assertIn("services.displayManager.sddm.enable = lib.mkForce false", host_src)

    def test_stock_world_illustrations_are_pinned_and_private_portraits_are_opt_in(self) -> None:
        boot = (ROOT / "modules/system/kh-boot.nix").read_text("utf-8")
        for filename, hashed in (
            ("Dive%20to%20the%20Heart%20No%20Logo.png", "sha256-3a5XVClvHQA/kAAx4RVyjz9hxO52Q0UFe7tObZcOB+M="),
            ("Twilight%20Town%20KH2%20No%20Logo.png", "sha256-UmnxbMGqHRL3khZDfg/oJptB0/jVOacQ2l8YE3p2RLI="),
        ):
            with self.subTest(asset=filename):
                url = f"${{artworkSource}}/Detailed/Worlds/No%20Logo%20Versions/{filename}"
                self.assertIn((url, hashed), re.findall(r'url = "([^"]+)";\s*hash = "([^"]+)";', boot))
        self.assertIn("privateOpening = name: hash: pkgs.requireFile", boot)
        self.assertIn("lib.optionals config.workstation.khBoot.usePrivateOpeningArt", boot)
        self.assertIn("options.workstation.khBoot.usePrivateOpeningArt = lib.mkEnableOption", boot)

    def test_sddm_and_desktop_share_the_stock_cursor(self) -> None:
        boot = (ROOT / "modules/system/kh-boot.nix").read_text("utf-8")
        home = (ROOT / "theme/kingdom-hearts/default.nix").read_text("utf-8")
        cursor = (ROOT / "theme/kingdom-hearts/menu-glove-cursor.nix").read_text("utf-8")
        self.assertIn("callPackage ../../theme/kingdom-hearts/menu-glove-cursor.nix", boot)
        self.assertIn("callPackage ./menu-glove-cursor.nix", home)
        self.assertIn('GreeterEnvironment = "XCURSOR_PATH=${cursorPackage}/share/icons:${pkgs.bibata-cursors}/share/icons"', boot)
        self.assertIn("CursorTheme = cursorPackage.themeName;", boot)
        self.assertIn("CursorSize = cursorPackage.size;", boot)
        self.assertIn("name = cursorPackage.themeName;", home)
        self.assertIn("inherit (cursorPackage) size;", home)
        self.assertTrue((ROOT / "theme/kingdom-hearts/pointer-glove.svg").is_file())
        self.assertIn("${./pointer-glove.svg}", cursor)
        for art, role, aliases in (("grab-glove-open", "grab", ("openhand",)), ("grab-glove-closed", "grabbing", ("closedhand", "dnd-move"))):
            self.assertTrue((ROOT / f"theme/kingdom-hearts/{art}.svg").is_file())
            self.assertIn(f"build_cursor {role} ${{./{art}.svg}} 0 50", cursor)
            for alias in aliases:
                self.assertRegex(cursor, rf"for alias in [^;]*\b{alias}\b[^;]*; do\n    ln -s {role} ")
        self.assertIn("Bibata-Modern-Amber", cursor)
        self.assertIn('ln -s left_ptr "$theme/cursors/$alias"', cursor)
        self.assertIn('for alias in pointer pointing_hand hand1; do\n    ln -s hand2', cursor)

    def test_sddm_uses_stock_typography_for_the_session_selector(self) -> None:
        theme = (ROOT / "modules/system/kh-boot.nix").read_text("utf-8")
        selector = re.search(r"FormRow \{(?:[^{}]|\$\{[^{}]*\})*Controls\.ComboBox \{.*?\n                \}", theme, re.DOTALL)
        self.assertIsNotNone(selector)
        self.assertIn('font.family: "${khPalette.fontData}"', selector.group())
        self.assertIn("visible: sessionModel.count > 1", selector.group())
        self.assertEqual(theme.count("visible: sessionModel.count > 1"), 1)
        self.assertIn('textRole: "name"', selector.group())
        self.assertIn("KeyNavigation.tab: sessionBox.visible ? sessionBox : loadBtn", theme)
        self.assertIn("KeyNavigation.backtab: sessionBox.visible ? sessionBox : passwordInput", theme)

    def test_sddm_login_uses_the_selected_session_index(self) -> None:
        theme = (ROOT / "modules/system/kh-boot.nix").read_text("utf-8")
        calls = re.findall(r"sddm\.login\([^\n]+\)", theme)
        self.assertEqual(len(calls), 1)
        self.assertEqual(theme.count("root.submit()"), 3)
        self.assertIn("currentIndex: Math.max(0, sessionModel.lastIndex)", theme)
        result = subprocess.run(
            ["node", "-e", 'const sddm = {login: (user, password, index) => {if (index !== 2) process.exit(1)}}; '
             'const userInput = {text: "test"}, passwordInput = {text: "fixture"}, sessionBox = {currentIndex: 2}; '
             + calls[0]],
            text=True, capture_output=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_sddm_row_highlights_follow_the_focused_control(self) -> None:
        theme = (ROOT / "modules/system/kh-boot.nix").read_text("utf-8")
        for field in ("userInput", "passwordInput", "sessionBox"):
            self.assertIn(f"selected: {field}.activeFocus", theme)
        self.assertIn("selected: activeFocus", theme)
        self.assertIn("visible: row.selected", theme)
        self.assertIn("if (!userInput.text.length)", theme)

    def test_sddm_offers_only_available_power_actions(self) -> None:
        theme = (ROOT / "modules/system/kh-boot.nix").read_text("utf-8")
        for button, capability in (("powerOffBtn", "canPowerOff"), ("rebootBtn", "canReboot")):
            body = theme.split(f"id: {button}", 1)[1].split("}", 1)[0]
            self.assertIn(f"visible: sddm.{capability}", body)


if __name__ == "__main__":
    unittest.main()
