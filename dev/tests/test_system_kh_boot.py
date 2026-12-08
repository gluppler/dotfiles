import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class SystemKhBootTests(unittest.TestCase):
    def test_kh_boot_configures_limine_plymouth_sddm_and_recovery_disables_visuals(self) -> None:
        src = (ROOT / "modules/system/kh-boot.nix").read_text("utf-8")
        for token in (
            "workstation.khBoot.enableGreeter",
            "boot.loader.limine.style",
            "boot.plymouth",
            "kingdom-hearts",
            "services.displayManager.sddm",
            "wayland.enable = true",
            "Main.qml",
            "lightCanvas",
            "lightSelectBarStart",
            "lightCursorGlow",
            "lightDescStrip",
            "KeyNavigation.tab: sessionBox",
            "Keys.onSpacePressed",
            "Keys.onEnterPressed",
        ):
            self.assertIn(token, src)

        for host_path in ("hosts/nixos/default.nix", "dev/tests/fixtures/nixos/default.nix"):
            host_src = (ROOT / host_path).read_text("utf-8")
            self.assertIn("boot.plymouth.enable = lib.mkForce false", host_src)
            self.assertIn("services.displayManager.sddm.enable = lib.mkForce false", host_src)


if __name__ == "__main__":
    unittest.main()
