import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class SystemUltraLowRamTests(unittest.TestCase):
    def test_ultra_low_ram_module_and_niri_overlay_fix(self) -> None:
        src = (ROOT / "modules/system/ultra-low-ram.nix").read_text("utf-8")
        for token in (
            "options.system.ultraLowRam",
            'services.dbus.implementation = lib.mkDefault "broker"',
            "services.lvm.enable = lib.mkDefault false",
            "services.udisks2.enable = lib.mkDefault false",
            "systemd.coredump.enable = lib.mkDefault false",
            '"4M"',
            '"vm.page-cluster" = lib.mkDefault 0',
            "structuredExtraConfig",
        ):
            self.assertIn(token, src)

        base_src = (ROOT / "modules/system/base.nix").read_text("utf-8")
        self.assertIn("./ultra-low-ram.nix", base_src)

        niri_src = (ROOT / "modules/home/compositor/niri/default.nix").read_text("utf-8")
        self.assertIn("hotkey-overlay {", niri_src)
        self.assertIn("skip-at-startup", niri_src)


if __name__ == "__main__":
    unittest.main()
