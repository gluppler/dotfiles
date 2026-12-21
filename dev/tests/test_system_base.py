import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class SystemBaseTests(unittest.TestCase):
    def test_system_base_imports_vpn_and_core_services(self) -> None:
        src = (ROOT / "modules/system/base.nix").read_text("utf-8")
        for token in (
            "./vpn.nix",
            "flakes",
            "useNetworkd",
            "iwd",
            "zsh",
            "services.pipewire",
            "wireplumber.enable = true",
            "module.x11.bell",
            "services.upower.enable = true",
            "security.pam.services.swaylock",
            "keepassxc",
            "brightnessctl",
            "./kh-boot.nix",
            "ScreenCast",
            "Screenshot",
            "efibootmgr",
            "pciutils",
            "usbutils",
        ):
            self.assertIn(token, src)

    def test_networkd_defaults_off_when_networkmanager_enabled(self) -> None:
        base_src = (ROOT / "modules/system/base.nix").read_text("utf-8")
        checks_src = (ROOT / "dev/nixos-checks.nix").read_text("utf-8")
        self.assertIn(
            "networking.useNetworkd = lib.mkDefault (!config.networking.networkmanager.enable);",
            base_src,
        )
        self.assertIn(
            "systemd.network.enable = lib.mkDefault (!config.networking.networkmanager.enable);",
            base_src,
        )
        self.assertIn(
            "assert !amdCfg.networking.useNetworkd && !amdCfg.systemd.network.enable;",
            checks_src,
        )
        self.assertIn(
            "assert cfg.networking.useNetworkd && cfg.systemd.network.enable;",
            checks_src,
        )

    def test_user_bus_deduplication_and_override_guards(self) -> None:
        base_src = (ROOT / "modules/system/base.nix").read_text("utf-8")
        for token in (
            "options.workstation.systemFcitxService",
            "fcitx5-dbus-service",
            "workstation-user-bus",
            'environment.etc."dbus-broker/launch"',
            '"Environment"',
            '"EnvironmentFile"',
            '"UnsetEnvironment"',
            '"PassEnvironment"',
            "environment.XDG_DATA_DIRS",
            "environment.XDG_DATA_HOME",
        ):
            self.assertIn(token, base_src)


if __name__ == "__main__":
    unittest.main()
