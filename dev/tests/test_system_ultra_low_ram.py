import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class SystemUltraLowRamTests(unittest.TestCase):
    def test_ultra_low_ram_module_and_niri_overlay_fix(self) -> None:
        src = (ROOT / "modules/system/ultra-low-ram.nix").read_text("utf-8")
        for token in (
            "options.system.ultraLowRam",
            'services.dbus.implementation = lib.mkDefault "broker"',
            "services.udisks2.enable = lib.mkDefault false",
            '"4M"',
            '"vm.page-cluster" = lib.mkDefault 0',
            "structuredExtraConfig",
        ):
            self.assertIn(token, src)

        base_src = (ROOT / "modules/system/base.nix").read_text("utf-8")
        self.assertIn("./ultra-low-ram.nix", base_src)
        self.assertNotIn("services.lvm.enable", src)
        for path in ("hosts/nixos/hardware.nix", "dev/tests/fixtures/nixos/default.nix"):
            self.assertIn("services.lvm.enable = lib.mkDefault false", (ROOT / path).read_text("utf-8"))

        niri_src = (ROOT / "modules/home/compositor/niri/default.nix").read_text("utf-8")
        self.assertIn("hotkey-overlay {", niri_src)
        self.assertIn("skip-at-startup", niri_src)


    def test_memory_profile_leaves_diagnostics_to_nixos(self) -> None:
        src = (ROOT / "modules/system/ultra-low-ram.nix").read_text("utf-8")
        for option in (
            "security.audit.enable",
            "security.auditd.enable",
            "systemd.coredump.enable",
            "services.logrotate.enable",
        ):
            with self.subTest(option=option):
                self.assertFalse(option in src, f"Memory profile sets {option}")

    def test_retired_shell_option_points_to_quickshell(self) -> None:
        src = (ROOT / "modules/system/ultra-low-ram.nix").read_text("utf-8")
        removal = 'lib.mkRemovedOptionModule [ "system" "ultraLowRam" "disableResidentQtShell" ]'
        self.assertTrue(removal in src, "The native shell option must raise the NixOS removal error")
        self.assertIn("Remove this setting. The workstation uses Quickshell and QML", src)


if __name__ == "__main__":
    unittest.main()
