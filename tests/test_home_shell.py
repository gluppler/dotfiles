import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class HomeShellTests(unittest.TestCase):
    def test_home_shell_configures_expected_tools(self) -> None:
        src = (ROOT / "modules/home/shell.nix").read_text("utf-8")
        for token in ("zsh", "tmux", "foot", "yazi", "neovim", "librewolf", "khPalette"):
            self.assertIn(token, src)


if __name__ == "__main__":
    unittest.main()
