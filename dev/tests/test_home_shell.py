import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class HomeShellTests(unittest.TestCase):
    def test_home_shell_configures_expected_tools_and_librewolf_policy(self) -> None:
        def imports(source):
            return source.split("imports = [", 1)[1].split("];", 1)[0].split()

        config = ROOT / "config"
        entry = (config / "default.nix").read_text("utf-8")
        flake = (ROOT / "flake.nix").read_text("utf-8")
        desktop = imports(flake.split("home-manager.users.", 1)[1])
        self.assertEqual(desktop, [
            "./config", "./theme/kingdom-hearts/assets.nix", "./theme/kingdom-hearts",
            "./config/quickshell", "./config/niri",
        ])
        modules = [config / path / "default.nix" for path in imports(entry)]
        modules.extend(ROOT / path / "default.nix" for path in desktop if path.startswith("./config/"))
        self.assertCountEqual(modules, config.glob("*/default.nix"))
        src = entry + "\n" + "\n".join(path.read_text("utf-8") for path in modules)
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
            "enableDefaultConfig = false;",
            "IdentitiesOnly = true",
            "zathura",
            "mpv",
            "imv",
            "btop",
            "keepassxc",
            "restic",
        ):
            self.assertIn(token, src)
        self.assertNotIn("browser.search.defaultenginename", src)

    def test_foot_uses_dark_colors_and_monospace_text_before_symbols(self) -> None:
        src = (ROOT / "config/foot/default.nix").read_text("utf-8")
        for token in (
            'font = "monospace:size=11, ${khPalette.fontMonoFallback}:size=11"',
            'defaultFonts.monospace = [ khPalette.fontMono "Inconsolata" ]',
            "colors-dark = {",
            "alpha = 0.72;",
            "OFL.txt NERD-FONTS.md",
            'cp -r licenses "$out/share/doc/',
        ):
            self.assertIn(token, src)
        self.assertNotIn("      colors = {", src)


if __name__ == "__main__":
    unittest.main()
