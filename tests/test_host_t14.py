import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class HostT14Tests(unittest.TestCase):
    def test_t14_host_profile_and_flake_outputs(self) -> None:
        src = (ROOT / "hosts/t14/default.nix").read_text("utf-8")
        for token in (
            "x86_64-linux",
            "hardware.enableRedistributableFirmware = lib.mkDefault true",
            "hardware.cpu.intel.updateMicrocode = lib.mkDefault true",
            "intel-media-driver",
            "services.tlp",
            "services.power-profiles-daemon.enable = lib.mkDefault false",
            "services.thermald",
            "boot.initrd.availableKernelModules",
            "boot.loader.limine",
            "boot.loader.efi.canTouchEfiVariables",
            "cryptroot",
            "btrfs",
            "compress=zstd",
        ):
            self.assertIn(token, src)

        flake_src = (ROOT / "flake.nix").read_text("utf-8")
        for target in ("vm-niri", "vm-mangowm", "vm-niri-x86_64", "vm-mangowm-x86_64", "t14-niri", "t14-mangowm"):
            self.assertIn(target, flake_src)


if __name__ == "__main__":
    unittest.main()
