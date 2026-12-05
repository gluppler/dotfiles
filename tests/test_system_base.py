import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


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
            "brightnessctl",
            "./kh-boot.nix",
            "ScreenCast",
            "Screenshot",
            "efibootmgr",
            "pciutils",
            "usbutils",
        ):
            self.assertIn(token, src)


if __name__ == "__main__":
    unittest.main()
