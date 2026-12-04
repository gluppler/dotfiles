import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class HostVmTests(unittest.TestCase):
    def test_vm_host_uses_aarch64_limine_and_btrfs(self) -> None:
        src = (ROOT / "hosts/vm/default.nix").read_text("utf-8")
        for token in ("aarch64-linux", "limine", "btrfs", "kh-vm"):
            self.assertIn(token, src)


if __name__ == "__main__":
    unittest.main()
