import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

APP_FILES = {
    "home-shell": [
        ".config/user-dirs.dirs",
        ".config/user-dirs.conf",
        ".zshenv",
        ".ssh/config",
        ".config/zsh/.zshenv",
        ".config/zsh/.zprofile",
        ".config/zsh/.zshrc",
        ".config/btop/btop.conf",
        ".config/direnv/lib/hm-nix-direnv.sh",
        ".config/fastfetch/config.jsonc",
        ".config/environment.d/10-home-manager.conf",
        ".config/fontconfig/conf.d/10-hm-fonts.conf",
        ".config/fontconfig/conf.d/10-hm-rendering.conf",
        ".config/fontconfig/conf.d/52-hm-default-fonts.conf",
        ".config/foot/foot.ini",
        ".config/git/config",
        ".config/imv/config",
        ".config/lazygit/config.yml",
        ".config/mpv/mpv.conf",
        ".config/tmux/tmux.conf",
        ".config/yazi/keymap.toml",
        ".config/yazi/theme.toml",
        ".config/zathura/zathurarc",
    ],
    "desktop-language": [
        ".config/quickshell/Lang.qml",
        ".config/quickshell/strings-en.json",
        ".config/fcitx5/config",
        ".config/fcitx5/profile",
        ".config/fcitx5/conf/classicui.conf",
        ".local/share/fcitx5/themes/kingdom-hearts/theme.conf",
        ".config/autostart/org.fcitx.Fcitx5.desktop",
    ],
    "home-neovim": [
        ".config/nvim/init.lua",
        ".config/nvim/lua/workstation/debugger.lua",
        ".config/nvim/lua/workstation/start.lua",
    ],
    "home-kh-theme": [
        ".gtkrc-2.0",
        ".Xresources",
        ".local/share/icons/default/index.theme",
        ".config/gtk-3.0/gtk.css",
        ".config/gtk-3.0/settings.ini",
        ".config/gtk-4.0/gtk.css",
        ".config/gtk-4.0/settings.ini",
        ".config/kingdom-hearts/qt.qss",
        ".librewolf/default/chrome/userChrome.css",
        ".librewolf/default/chrome/userContent.css",
    ],
    "librewolf-journal": [
        ".librewolf/librewolf.overrides.cfg",
        ".librewolf/profiles.ini",
        ".librewolf/default/user.js",
    ],
}
JOURNAL_FILES = ["index.html", "reference.html", "journal.css", "journal.js", "palette.css"]
GENERATED = {
    "home-shell": "bin/fastfetch",
    "desktop-language": "bin/workstation-language",
    "home-kh-theme": "hm-dconf.ini",
    "librewolf-journal": "policies.json",
}


class DesktopConfigSizeTests(unittest.TestCase):
    def setUp(self):
        bash = shutil.which("bash")
        if not bash or subprocess.run([bash, "-c", "(( BASH_VERSINFO[0] >= 4 ))"]).returncode:
            self.skipTest("requires Bash 4+")

        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.home = self.root / "home-files"
        self.deployed = self.home / ".config"
        self.journal = self.root / "librewolf-journal"
        self.settings = self.root / "settings"
        self.payload = self.root / "payload"
        self.payload.write_bytes(b"x")
        self.command = [
            bash, str(ROOT / "dev/desktop-config-size.sh"), str(self.deployed),
            str(self.home), str(self.journal), str(self.settings),
        ]

        desktop_files = [f"quickshell/{path.name}" for path in (ROOT / "config/quickshell").glob("*.qml")
                         if path.name != "Lang.qml"]
        desktop_files += [
            "quickshell/Adapter.qml",
            "quickshell/WorkspaceReadings.js",
            "quickshell/spectrum.conf",
            "quickshell/palette.json",
            "niri/config.kdl",
            "niri/mic-mute.lua",
            "swaylock/config",
            "xdg-desktop-portal-wlr/config",
            "xdg-desktop-portal-wlr/picker.ini",
            "systemd/user/polkit-agent.service",
            "systemd/user/tray.target",
            "systemd/user/swayidle.service",
            "systemd/user/swaylock.service",
            "systemd/user/workstation-awake.service",
        ]
        for file in desktop_files:
            self.link(self.deployed / file)
        for files in APP_FILES.values():
            for file in files:
                self.link(self.home / file)
        for file in JOURNAL_FILES:
            self.link(self.journal / file)
        for file in GENERATED.values():
            self.link(self.settings / file)

        self.link(self.settings / "bin/workstation-network-status")
        self.link(self.settings / "bin/workstation-refresh-quickshell")
        self.link(self.settings / "bin/workstation-keep-awake")
        self.link(self.settings / "bin/kh-swaylock")
        self.link(self.settings / "kh-swaylock-session.conf")
        self.link(self.settings / "bin/kh-stage-assets")
        self.link(self.settings / "bin/kh-packages")
        self.link(self.settings / "bin/kh-workstation-update")

        cursor_alias = self.home / ".icons/default/index.theme"
        cursor_alias.parent.mkdir(parents=True)
        cursor_alias.symlink_to(self.home / ".local/share/icons/default/index.theme")

    def link(self, path):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.symlink_to(self.payload)

    def run_check(self):
        return subprocess.run(self.command, capture_output=True, text=True)

    def test_counts_deployed_symlink_targets_and_rejects_incomplete_accounting(self):
        workspace = self.deployed / "quickshell/WorkspaceStatus.qml"
        workspace.unlink()
        workspace.write_bytes(b"x" * 65531)
        result = self.run_check()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("quickshell-workspace-chrome\t65536\ttotal\n", result.stdout)
        self.assertIn("quickshell-workspace-chrome\t1\tquickshell/HudGauges.qml\n", result.stdout)
        self.assertIn("quickshell-workspace-chrome\t1\tquickshell/PlaybackArt.qml\n", result.stdout)
        metrics_files = {
            "quickshell/AudioSpectrum.qml", "quickshell/DashboardState.qml", "quickshell/WorkspaceMetrics.qml",
            "quickshell/WorkspaceReadings.js", "quickshell/spectrum.conf", "bin/workstation-network-status",
        }
        metrics_lines = {line for line in result.stdout.splitlines() if line.startswith("quickshell-workspace-metrics\t")}
        self.assertEqual(metrics_lines, {
            f"quickshell-workspace-metrics\t1\t{path}" for path in metrics_files
        } | {f"quickshell-workspace-metrics\t{len(metrics_files)}\ttotal"})
        self.assertIn("home-quickshell\t1\tbin/workstation-refresh-quickshell\n", result.stdout)
        self.assertIn("home-kh-assets\t1\ttotal\n", result.stdout)
        self.assertIn("kh-launcher\t3\ttotal\n", result.stdout)
        self.assertIn("workspace-calendar\t1\ttotal\n", result.stdout)
        self.assertIn("quickshell-pause\t1\ttotal\n", result.stdout)
        self.assertIn("compositor-niri\t1\txdg-desktop-portal-wlr/config\n", result.stdout)
        self.assertIn("compositor-niri\t1\txdg-desktop-portal-wlr/picker.ini\n", result.stdout)
        self.assertIn("compositor-niri\t1\tniri/mic-mute.lua\n", result.stdout)
        self.assertIn("compositor-niri\t1\tbin/kh-swaylock\n", result.stdout)
        self.assertIn("compositor-niri\t1\tkh-swaylock-session.conf\n", result.stdout)
        self.assertIn("quickshell-shotlock\t1\ttotal\n", result.stdout)
        self.assertIn("quickshell-notifications\t1\ttotal\n", result.stdout)

        workspace.write_bytes(b"x" * 65532)
        result = self.run_check()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("quickshell-workspace-chrome deployment uses 65537 bytes", result.stderr)

        unclassified = self.deployed / "quickshell/Unclassified.qml"
        self.link(unclassified)
        result = self.run_check()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Unclassified desktop configuration file: quickshell/Unclassified.qml", result.stderr)

        unclassified.unlink()
        (self.deployed / "swaylock/config").unlink()
        result = self.run_check()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Missing or empty desktop configuration file: swaylock/config", result.stderr)

    def test_reports_stock_app_configurations_and_excludes_unowned_payloads(self):
        (self.home / ".librewolf/default/.keep").touch()
        upstream = self.home / ".local/share/nvim/site/pack/hm/start/plugin"
        upstream.mkdir(parents=True)
        (upstream / "plugin.lua").write_bytes(b"x" * 65537)
        (self.journal / "emblem.png").write_bytes(b"x" * 65537)
        (self.journal / "KHData.otf").write_bytes(b"x" * 65537)

        result = self.run_check()
        self.assertEqual(result.returncode, 0, result.stderr)
        for module, files in APP_FILES.items():
            paths = [file.removeprefix(".config/") for file in files]
            if module == "librewolf-journal":
                paths += [f"librewolf-journal/{file}" for file in JOURNAL_FILES]
            if module in GENERATED:
                paths.append(GENERATED[module])
            expected = {f"{module}\t1\t{path}" for path in paths}
            expected.add(f"{module}\t{len(paths)}\ttotal")
            actual = {line for line in result.stdout.splitlines() if line.startswith(f"{module}\t")}
            self.assertEqual(actual, expected)

        stray = self.deployed / "yazi/init.lua"
        self.link(stray)
        result = self.run_check()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Unclassified desktop configuration file: yazi/init.lua", result.stderr)

        stray.unlink()
        (self.home / ".ssh/config").unlink()
        result = self.run_check()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Missing or empty desktop configuration file: .ssh/config", result.stderr)

    def test_rejects_unclassified_settings_and_invalid_exemptions(self):
        for file in (self.settings / "extra.ini", self.home / ".librewolf/default/.keep",
                     self.home / ".icons/default/index.theme"):
            with self.subTest(file=file.name):
                file.unlink(missing_ok=True)
                file.write_bytes(b"new configuration")
                result = self.run_check()
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(file.name, result.stderr)
                file.unlink()

    def test_can_include_or_omit_fallback_fcitx_service(self):
        service = self.home / ".local/share/dbus-1/services/org.fcitx.Fcitx5.service"
        self.assertFalse(service.exists())
        result = self.run_check()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotIn("org.fcitx.Fcitx5.service", result.stdout)
        self.link(service)
        result = self.run_check()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("desktop-language\t1\t.local/share/dbus-1/services/org.fcitx.Fcitx5.service\n", result.stdout)
        service.unlink()
        service.touch()
        result = self.run_check()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("org.fcitx.Fcitx5.service", result.stderr)

    def test_can_omit_disabled_fontconfig_rendering(self):
        rendering = self.deployed / "fontconfig/conf.d/10-hm-rendering.conf"
        rendering.unlink()
        result = self.run_check()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotIn(rendering.name, result.stdout)
        rendering.touch()
        self.assertNotEqual(self.run_check().returncode, 0)

    def test_counts_session_services_once_and_rejects_a_different_alias(self):
        link = self.deployed / "systemd/user/graphical-session.target.wants/swayidle.service"
        link.parent.mkdir(parents=True)
        link.symlink_to(self.deployed / "systemd/user/swayidle.service")
        result = self.run_check()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.count("swayidle.service"), 1)
        link.unlink()
        link.write_bytes(b"different service")
        result = self.run_check()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("swayidle.service", result.stderr)

    def test_rejects_unclassified_deployments_at_any_depth(self):
        for path in (self.journal / "scripts/extra.js", self.journal / "share/doc/extra.js",
                     self.deployed / "systemd/user/extra.service", self.deployed / "newapp/settings",
                     self.home / ".config/dconf/.keep", self.home / ".config/extra.sh",
                     self.home / ".unclassified"):
            with self.subTest(file=path):
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(b"x" * 65537)
                result = self.run_check()
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(path.name, result.stderr)
                path.unlink()

    def test_spectrum_configuration_is_required_and_nonempty(self):
        config = self.deployed / "quickshell/spectrum.conf"
        config.unlink()
        for exists in (False, True):
            with self.subTest(exists=exists):
                if exists:
                    config.touch()
                result = self.run_check()
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("Missing or empty desktop configuration file: quickshell/spectrum.conf", result.stderr)

    def test_generated_settings_are_required_and_nonempty(self):
        for name in GENERATED.values():
            with self.subTest(name=name):
                settings = self.settings / name
                settings.unlink()
                settings.touch()
                result = self.run_check()
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(name, result.stderr)
                settings.unlink()
                self.link(settings)

    def test_caps_module_totals(self):
        cases = [
            ("quickshell-workspace-metrics", self.deployed / "quickshell/spectrum.conf", 6),
            ("home-shell", self.deployed / "yazi/theme.toml", len(APP_FILES["home-shell"]) + 1),
            ("home-neovim", self.deployed / "nvim/init.lua", len(APP_FILES["home-neovim"])),
            ("home-kh-theme", self.settings / "hm-dconf.ini", len(APP_FILES["home-kh-theme"]) + 1),
            ("librewolf-journal", self.journal / "journal.js",
             len(APP_FILES["librewolf-journal"]) + len(JOURNAL_FILES) + 1),
        ]
        for module, file, file_count in cases:
            file.unlink()
            for size in (65535, 65536, 65537):
                with self.subTest(module=module, size=size):
                    file.write_bytes(b"x" * (size - file_count + 1))
                    result = self.run_check()
                    self.assertIn(f"{module}\t{size}\ttotal\n", result.stdout)
                    self.assertEqual(result.returncode, int(size > 65536), result.stderr)
                    if size > 65536:
                        self.assertIn(f"{module} deployment uses {size} bytes", result.stderr)
            file.unlink()
            self.link(file)
