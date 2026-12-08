import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class HomeShellTests(unittest.TestCase):
    def test_home_shell_configures_expected_tools_and_librewolf_policy(self) -> None:
        src = "\n".join(path.read_text("utf-8") for path in sorted((ROOT / "modules/home/apps").glob("*.nix")))
        for token in (
            "zsh",
            "tmux",
            "foot",
            "fontMonoFallback",
            "nerd-fonts.symbols-only",
            "ansiBlack",
            "urgent = \"no\"",
            "yazi",
            'shellWrapperName = "y"',
            "neovim",
            "withRuby = false",
            "withPython3 = false",
            "librewolf",
            "SearchEngines",
            "DuckDuckGo",
            "khPalette",
            "fzf",
            "zoxide",
            "lazygit",
            "fastfetch",
            "programs.ssh",
            "identitiesOnly = true",
            "zathura",
            "mpv",
            "imv",
            "btop",
            "keepassxc",
            "restic",
        ):
            self.assertIn(token, src)
        self.assertNotIn("browser.search.defaultenginename", src)


if __name__ == "__main__":
    unittest.main()
