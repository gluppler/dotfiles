import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class HostNixosTests(unittest.TestCase):
    def test_new_workstation_requires_its_own_login_and_system_version(self) -> None:
        template = (ROOT / "templates/workstation/flake.nix").read_text("utf-8")
        flake = (ROOT / "flake.nix").read_text("utf-8")
        base = (ROOT / "modules/system/base.nix").read_text("utf-8")
        kh_boot = (ROOT / "modules/system/kh-boot.nix").read_text("utf-8")
        self.assertIn("workstation.lib.mkWorkstation", template)
        self.assertIn("hardwareModule = ./hardware-configuration.nix;", template)
        self.assertIn('hostName = "workstation";', template)
        self.assertIn("extraModules = [ ];", template)
        for name in ("login", "systemStateVersion"):
            self.assertRegex(template, rf'(?m)^ +{name} = throw "[^"]+";')
        for token in ('hostName ? "nixos"', "extraModules ? [ ]", "++ extraModules;"):
            self.assertIn(token, flake)
        self.assertIn("networking.networkmanager.enable = lib.mkDefault false;", base)
        self.assertIn("hardware.enableRedistributableFirmware = lib.mkDefault true;", base)
        self.assertIn("lib.mkIf config.boot.loader.limine.enable", kh_boot)
        self.assertNotIn("networking.hostName", (ROOT / "hosts/nixos/default.nix").read_text("utf-8"))
        readme = (ROOT / "README.md").read_text("utf-8")
        self.assertIn("nixpkgs.config.allowUnfree = true;", readme)
        self.assertIn("nixpkgs.config.allowUnfreePredicate", readme)

    def test_thinkpad_allows_hardware_energy_preferences_on_ac_and_battery(self) -> None:
        hardware = (ROOT / "hosts/nixos/hardware.nix").read_text("utf-8")
        for supply in ("AC", "BAT"):
            with self.subTest(supply=supply):
                self.assertIn(f'CPU_SCALING_GOVERNOR_ON_{supply} = "powersave";', hardware)

    def test_nixos_host_profile_and_flake_outputs(self) -> None:
        host = (ROOT / "hosts/nixos/default.nix").read_text("utf-8")
        hardware = (ROOT / "hosts/nixos/hardware.nix").read_text("utf-8")
        for token in (
            "    hardwareModule",
            "boot.loader.systemd-boot.enable = lib.mkDefault false",
            "boot.loader.limine",
            "boot.loader.efi.canTouchEfiVariables",
            "specialisation.recovery.configuration",
            'system.stateVersion = systemStateVersion',
        ):
            self.assertIn(token, host)

        for token in (
            "hardware.cpu.intel.updateMicrocode = lib.mkDefault true",
            "workstation.intelMedia.enable = lib.mkDefault true",
            "vpl-gpu-rt",
            "services.tlp",
            "services.power-profiles-daemon.enable = lib.mkDefault false",
            "services.thermald",
            "linuxPackages_latest",
            "boot.initrd.availableKernelModules",
            "sdhci_pci",
            "/dev/disk/by-label/root",
            "subvol=home",
            "subvol=nix",
            "/dev/nvme0n1p1",
            "fmask=0077",
            "/dev/disk/by-label/swap",
            "btrfs",
            "compress=zstd",
        ):
            self.assertIn(token, hardware)
            self.assertNotIn(token, host)

        self.assertNotIn("cryptroot", hardware)

        flake_src = (ROOT / "flake.nix").read_text("utf-8")
        self.assertIn('nixpkgs.hostPlatform = nixpkgs.lib.mkDefault "x86_64-linux";', flake_src)
        for setting in ("nixpkgs.hostPlatform", "hardware.enableRedistributableFirmware",
                        "services.fwupd", "HandleLidSwitch", "intel-media-driver"):
            self.assertNotIn(setting, hardware)
        self.assertNotIn("t14-niri", flake_src)
        self.assertNotIn("mangowm", flake_src.lower())

    def test_stock_workstation_outputs(self) -> None:
        flake = (ROOT / "flake.nix").read_text("utf-8")
        stock = re.search(r"(?ms)^\s*nixosConfigurations = \{(.*?)^\s*\};", flake)
        self.assertIsNotNone(stock)
        self.assertCountEqual(
            re.findall(r"(?m)^\s*([\w-]+)\s*=", stock[1]),
            ("niri", "nixos"),
        )
        self.assertRegex(flake, r"(?m)^\s*inherit nixosConfigurations;$")
        self.assertNotIn("vm-niri", flake)
        self.assertIn("checks = import ./dev/nixos-checks.nix", flake)
        checks = (ROOT / "dev/nixos-checks.nix").read_text("utf-8")
        self.assertNotIn("aarch64-linux", checks)
        self.assertNotIn("vm-niri", checks)
        self.assertNotIn("mkGuest", checks)

    def test_one_desktop_login_wires_the_host_and_development_checks(self) -> None:
        flake = (ROOT / "flake.nix").read_text("utf-8")
        host = (ROOT / "hosts/nixos/default.nix").read_text("utf-8")
        checks = (ROOT / "dev/nixos-checks.nix").read_text("utf-8")
        self.assertIn('desktopUser = "gluppler";', flake)
        self.assertIn("desktopUser = login;", flake)
        self.assertNotRegex(flake, r"\bdesktopUser\s*\?")
        self.assertIn("home-manager.users.${login}", flake)
        self.assertIn("inherit self desktopUser mkWorkstation nixosConfigurations;", flake)
        self.assertIn("users.users.${desktopUser}", host)
        self.assertIn("home-manager.users.${desktopUser}", checks)

    def test_lid_action_stays_awake_only_when_docked(self) -> None:
        base = (ROOT / "modules/system/base.nix").read_text("utf-8")
        self.assertIn('HandleLidSwitch = lib.mkDefault "suspend"', base)
        self.assertIn('HandleLidSwitchDocked = lib.mkDefault "ignore"', base)
        self.assertIn('HandlePowerKey = lib.mkDefault "suspend";', base, "a short power-button press suspends instead of shutting down")


if __name__ == "__main__":
    unittest.main()


class GreeterScreenTests(unittest.TestCase):
    def test_sign_in_screen_runs_on_weston_that_honours_each_windows_screen(self) -> None:
        boot = (ROOT / "modules/system/kh-boot.nix").read_text("utf-8")
        patch = (ROOT / "pkgs/weston-kiosk-requested-output.patch").read_text("utf-8")
        self.assertIn("++ [ ../../pkgs/weston-kiosk-requested-output.patch ]", boot)
        self.assertIn('wayland.compositorCommand = "${lib.getExe greeterWeston} --shell=kiosk -c ${greeterWestonIni}";', boot)
        self.assertIn("inherit (config.services.xserver) xkb;", boot)
        for field in ("model", "layout", "variant", "options"):
            self.assertIn(f"keymap_{field} = xkb.{field};", boot)
        self.assertIn("enable-tap = config.services.libinput.mouse.tapping;", boot)
        self.assertIn("+\tif (shoutput)\n+\t\tshsurf->appid_output_assigned = true;\n", patch)
        self.assertIn("--- a/kiosk-shell/kiosk-shell.c", patch)


class GreeterSoundTests(unittest.TestCase):
    def test_sign_in_screen_plays_the_menu_cues_for_what_the_user_does(self) -> None:
        boot = (ROOT / "modules/system/kh-boot.nix").read_text("utf-8")
        for cue in ("menu-move.wav", "button-pressed.wav", "bell-window-system.wav"):
            self.assertIn(f'source: "file://${{khSounds}}/{cue}"', boot)
        self.assertIn("import QtMultimedia", boot)
        self.assertIn("function moved() { if (cuesReady) moveCue.play() }", boot)
        self.assertEqual(boot.count("onActiveFocusChanged: if (activeFocus) root.moved()"), 3)
        self.assertIn("deniedCue.play()", boot)
        self.assertIn("pkgs.kdePackages.qtmultimedia", boot)
