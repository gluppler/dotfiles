import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class HostVmTests(unittest.TestCase):
    def test_vm_host_uses_aarch64_limine_btrfs_and_default_hostname(self) -> None:
        src = (ROOT / "dev/tests/fixtures/nixos/default.nix").read_text("utf-8")
        for token in (
            "aarch64-linux",
            "limine",
            "btrfs",
            "vfat",
            "/dev/disk/by-label/ESP",
            "console=ttyAMA0,115200",
            "console=ttyS0,115200",
            "specialisation.recovery.configuration",
            'networking.hostName = lib.mkDefault "nixos"',
        ):
            self.assertIn(token, src)
        self.assertNotIn("kh-vm", src)


if __name__ == "__main__":
    unittest.main()
