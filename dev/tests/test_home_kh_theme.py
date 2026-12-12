import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class HomeKhThemeTests(unittest.TestCase):
    def test_browser_toolbar_and_selected_tab_use_current_palette_tokens(self) -> None:
        theme = (ROOT / "theme/kingdom-hearts/default.nix").read_text("utf-8")
        chrome = theme.split("lwUserChrome = ''", 1)[1].split("'';", 1)[0]
        for token, color in (
            ("toolbar-background-color", "surface1"),
            ("toolbar-text-color", "textPrimary"),
            ("tab-background-color-selected", "surface2"),
            ("tab-border-color-selected", "accentGold"),
            ("tab-text-color-selected", "textHighlight"),
        ):
            self.assertIn(f"--{token}: ${{khPalette.{color}}} !important;", chrome)

    def test_dark_preference_is_specific_to_the_gtk_version(self) -> None:
        theme = (ROOT / "theme/kingdom-hearts/default.nix").read_text("utf-8")
        gtk3, gtk4 = theme.split("gtk3 = {", 1)[1].split("gtk4 = {", 1)
        self.assertNotIn("gtk-application-prefer-dark-theme", gtk4)
        self.assertIn('gtk-interface-color-scheme = "dark";', gtk4)
        self.assertIn('colorScheme = "dark";', gtk3)

    def test_kh_theme_configures_gtk_cursor_qt_and_librewolf(self) -> None:
        src = (ROOT / "theme/kingdom-hearts/default.nix").read_text("utf-8")
        for token in (
            "gtk3",
            "gtk4",
            "menu-glove-cursor.nix",
            "kingdom-hearts/qt.qss",
            "toolkit.legacyUserProfileCustomizations.stylesheets",
            "userChrome",
            "userContent",
        ):
            self.assertIn(token, src)


if __name__ == "__main__":
    unittest.main()
