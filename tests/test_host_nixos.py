import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class HostNixosTests(unittest.TestCase):
    def test_nixos_host_profile_and_flake_outputs(self) -> None:
        src = (ROOT / "hosts/nixos/default.nix").read_text("utf-8")
        for token in (
            "x86_64-linux",
            "hardware.enableRedistributableFirmware = lib.mkDefault true",
            "hardware.cpu.intel.updateMicrocode = lib.mkDefault true",
            "intel-media-driver",
            "services.tlp",
            "services.power-profiles-daemon.enable = lib.mkDefault false",
            "services.thermald",
            "linuxPackages_latest",
            "boot.initrd.availableKernelModules",
            "sdhci_pci",
            "boot.loader.systemd-boot.enable = lib.mkDefault false",
            "boot.loader.limine",
            "maxGenerations",
            "boot.loader.efi.canTouchEfiVariables",
            "/dev/disk/by-label/root",
            "subvol=home",
            "subvol=nix",
            "/dev/nvme0n1p1",
            "fmask=0077",
            "/dev/disk/by-label/swap",
            "specialisation.recovery.configuration",
            "btrfs",
            "compress=zstd",
            'system.stateVersion = "26.05"',
        ):
            self.assertIn(token, src)

        self.assertNotIn("cryptroot", src)

        flake_src = (ROOT / "flake.nix").read_text("utf-8")
        for target in ("vm-niri", "vm-niri-x86_64", "niri", "nixos"):
            self.assertIn(target, flake_src)
        self.assertNotIn("t14-niri", flake_src)
        self.assertNotIn("mangowm", flake_src.lower())


if __name__ == "__main__":
    unittest.main()
