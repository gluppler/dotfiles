import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class SystemMemoryTests(unittest.TestCase):
    def test_memory_module_enables_zram_and_caps_idle_overhead(self) -> None:
        src = (ROOT / "modules/system/memory.nix").read_text("utf-8")
        for token in (
            "zramSwap",
            'algorithm = lib.mkDefault "zstd"',
            "services.avahi.enable = lib.mkDefault false",
            "services.printing.enable = lib.mkDefault false",
            "services.journald.settings.Journal",
            'RuntimeMaxUse = lib.mkDefault "32M"',
            "vm.swappiness",
            "kernel.sysrq",
            "kernel.nmi_watchdog",
            "auto-optimise-store",
            "MALLOC_ARENA_MAX",
            "gnome-keyring.enable = lib.mkDefault false",
        ):
            self.assertIn(token, src)

        base_src = (ROOT / "modules/system/base.nix").read_text("utf-8")
        for token in (
            "./memory.nix",
            "boot.loader.grub.enable = lib.mkDefault false",
            "config.common.default",
        ):
            self.assertIn(token, base_src)


if __name__ == "__main__":
    unittest.main()
