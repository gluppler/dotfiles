import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class SystemDevelopmentTests(unittest.TestCase):
    def test_everyday_tools_are_global_and_gcc_owns_cc(self) -> None:
        module = (ROOT / "modules/system/development.nix").read_text("utf-8")
        self.assertIn("default = true;", module)
        self.assertIn("(lib.hiPrio gcc)", module)
        for tool in ("clang", "gnumake", "cmake", "ninja", "gdb", "nasm", "go", "gopls", "rustc", "cargo", "rust-analyzer", "kicad"):
            self.assertRegex(module, rf"\n\s+{re.escape(tool)}\n")
        self.assertIn("./development.nix", (ROOT / "modules/system/base.nix").read_text("utf-8"))

    def test_embedded_kits_live_in_shells(self) -> None:
        shells = (ROOT / "dev/shells.nix").read_text("utf-8")
        embedded = re.search(r"\n  embedded = \[(.*?)\];", shells, re.S).group(1)
        for tool in ("gcc-arm-embedded", "pkgsCross.riscv32-embedded.buildPackages.gcc", "openocd", "probe-rs-tools"):
            self.assertIn(tool, embedded)
        for target in ("thumbv6m-none-eabi", "thumbv7em-none-eabihf", "thumbv8m.main-none-eabihf", "riscv32imac-unknown-none-elf"):
            self.assertIn(f'"{target}"', shells)
        self.assertIn('ZEPHYR_TOOLCHAIN_VARIANT = "gnuarmemb";', shells)
        self.assertIn('GNUARMEMB_TOOLCHAIN_PATH = "${gcc-arm-embedded}";', shells)
        flake = (ROOT / "flake.nix").read_text("utf-8")
        self.assertIn('url = "github:oxalica/rust-overlay";', flake)
        self.assertIn("inherit (inputs) rust-overlay;", flake)


if __name__ == "__main__":
    unittest.main()
