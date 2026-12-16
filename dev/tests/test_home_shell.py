import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class HomeShellTests(unittest.TestCase):
    def test_font_budgets_reject_partial_directory_sizes(self) -> None:
        for folder, limit in (("config/foot", 13 * 1024 * 1024), ("pkgs/recollection-stock-typography", 524288)):
            recipe = (ROOT / folder / "default.nix").read_text()
            check = "\n".join(line for line in recipe.splitlines() if "du -sb" in line or "$fontBytes" in line)
            script = 'out=fonts; bytes=$1; status=$2; du() { printf "%s\\tfonts\\n" "$bytes"; return "$status"; }\n'
            for size, status, success in ((limit, 0, True), (limit + 1, 0, False), (15, 1, False)):
                with self.subTest(folder=folder, size=size, status=status):
                    result = subprocess.run(["bash", "-eu", "-c", script + check, "test", str(size), str(status)])
                    self.assertEqual(result.returncode == 0, success)

    def test_stock_mpv_exposes_the_desktop_media_controls(self) -> None:
        media = (ROOT / "config/media/default.nix").read_text()
        self.assertIn("scripts = [ pkgs.mpvScripts.mpris ];", media)
        self.assertIn('vo = "gpu-next";', media)
        self.assertIn('hwdec = "auto-safe";', media)

    def test_zsh_keeps_emacs_bindings_and_one_completion_initializer(self) -> None:
        shell = (ROOT / "config/zsh/default.nix").read_text("utf-8")
        self.assertIn('defaultKeymap = "emacs";', shell)
        self.assertIn('completionInit = lib.mkIf osConfig.programs.zsh.enableGlobalCompInit "";', shell)
        self.assertIn("programs.direnv", shell)
        self.assertIn("nix-direnv.enable = true;", shell)

    @unittest.skipUnless(shutil.which("tmux"), "requires tmux")
    def test_tmux_window_reorder_keeps_the_current_window_focused(self) -> None:
        source = (ROOT / "config/tmux/default.nix").read_text("utf-8")
        config = source.split("extraConfig = ''\n", 1)[1].split("\n    '';", 1)[0]
        config = re.sub(r"\$\{khPalette\.\w+\}", "#092134", config)
        prefix = re.search(r'prefix = "([^"]+)";', source)[1]
        with tempfile.TemporaryDirectory(prefix="tmux-keys-") as directory:
            profile = Path(directory) / "tmux.conf"
            profile.write_text(f"set -g prefix {prefix}\n{config}", encoding="utf-8")
            tmux = ["tmux", "-S", str(Path(directory) / "socket"), "-f", str(profile)]

            def command(*args):
                return subprocess.check_output(tmux + list(args), text=True, timeout=5)

            try:
                command("new-session", "-d", "-s", "keys", "-n", "first", "/bin/sh")
                command("new-window", "-t", "keys", "-n", "second", "/bin/sh")
                command("new-window", "-t", "keys", "-n", "third", "/bin/sh")
                command("select-window", "-t", "keys:2")
                def reorder(key):
                    result = subprocess.run(tmux + ["-C", "attach-session", "-t", "keys"],
                        input=(f"send-keys -K {prefix} {key}\n"
                               "display-message -p 'active=#{window_name}:#{window_index}'\n"
                               "detach-client\n"),
                        text=True, capture_output=True, check=True, timeout=5)
                    return [line for line in result.stdout.splitlines() if line.startswith("active=")]

                self.assertEqual(reorder("M-h"), ["active=second:1"])
                command("select-pane", "-m", "-t", "keys:3.1")
                self.assertEqual(reorder("M-l"), ["active=second:2"])
                self.assertEqual(command("list-windows", "-t", "keys", "-F", "#{window_name}").splitlines(),
                                 ["first", "second", "third"])
                bar = command("list-windows", "-t", "keys", "-F",
                              "#{?window_active,#{T:window-status-current-format},#{T:window-status-format}}")
                self.assertEqual([re.sub(r"#\[[^]]*\]", "", line).strip() for line in bar.splitlines()],
                                 ["1 first", "▶ 2 second", "3 third"])
                self.assertIn("◆ keys", command("display-message", "-p", "-t", "keys", "#{T:status-left}"))
            finally:
                subprocess.run(tmux + ["kill-server"], capture_output=True, timeout=5)

    def test_editor_loads_the_offline_palette_and_project_servers(self) -> None:
        editor = (ROOT / "config/neovim/default.nix").read_text("utf-8")
        shells = (ROOT / "dev/shells.nix").read_text("utf-8")
        self.assertIn('require("mini.base16").setup', editor)
        self.assertIn("nvim-treesitter.withPlugins", editor)
        self.assertIn("vim.treesitter.start", editor)
        self.assertIn("vim.lsp.config(", editor)
        self.assertIn("vim.lsp.enable(", editor)
        for plugin in ("fzf-lua", "blink-cmp", "gitsigns-nvim", "which-key-nvim", "conform-nvim", "mini-files", "mini-icons"):
            self.assertRegex(editor, rf"(?m)^\s+{plugin}$")
        for grammar in ("p.devicetree", "p.kconfig", "p.cmake", "p.c "):
            self.assertIn(grammar, editor)
        self.assertIn("extraPackages = with pkgs; [ git fzf ripgrep fd lazygit ];", editor)
        self.assertIn("workspace_required = true", editor)
        for server, package in (
            ("clangd", "clang-tools"),
            ("gopls", "gopls"),
            ("nixd", "nixd"),
            ("pyright-langserver", "pyright"),
            ("rust-analyzer", "rust-analyzer"),
        ):
            with self.subTest(server=server):
                self.assertIn(f'"{server}"', editor)
                self.assertIn(package, shells)

    def test_terminal_bell_only_flashes_the_window(self) -> None:
        src = (ROOT / "config/foot/default.nix").read_text("utf-8")
        bell = src.split("bell = {", 1)[1].split("};", 1)[0]
        for channel in ("system", "urgent", "notify"):
            self.assertIn(f'{channel} = "no";', bell)
        self.assertIn('visual = "yes";', bell)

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


class UserDirectoryTests(unittest.TestCase):
    def test_standard_home_folders_exist_for_screenshots_and_recordings(self) -> None:
        home = (ROOT / "config/default.nix").read_text("utf-8")
        self.assertRegex(home, r"xdg\.userDirs = \{\s*enable = true;\s*createDirectories = true;\s*setSessionVariables = true;\s*\};")
        niri = (ROOT / "config/niri/default.nix").read_text("utf-8")
        self.assertIn('dir="$HOME/Videos/Recordings"', niri)
