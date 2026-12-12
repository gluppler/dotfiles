import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class HomeKhThemeTests(unittest.TestCase):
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
