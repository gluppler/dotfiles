{ pkgs, rust-overlay }:

with pkgs;
let
  embeddedRust = (rust-overlay.lib.mkRustBin { } pkgs).stable.latest.default.override {
    extensions = [ "rust-src" "rust-analyzer" "llvm-tools" ];
    targets = [
      "thumbv6m-none-eabi"
      "thumbv7m-none-eabi"
      "thumbv7em-none-eabi"
      "thumbv7em-none-eabihf"
      "thumbv8m.main-none-eabihf"
      "riscv32imc-unknown-none-elf"
      "riscv32imac-unknown-none-elf"
    ];
  };
  zephyrPython = python3.withPackages (p: with p; [
    west pyelftools pyyaml pykwalify packaging progress psutil pyserial requests
    semver tqdm anytree intelhex jsonschema canopen pylink-square
  ]);
  shell = name: packages: mkShellNoCC { inherit name packages; };
in
lib.mapAttrs shell {
  native = [ llvmPackages.clang llvmPackages.llvm llvmPackages.lld clang-tools cmake gnumake ninja gdb nasm ];
  nix = [ nixd ];
  kernel = [ gcc binutils gnumake bc bison flex openssl pkg-config elfutils pahole ncurses perl ];
  wasm = [ (lib.getBin llvmPackages.clang-unwrapped) llvmPackages.lld wabt ];
  rust = [ rustc cargo stdenv.cc rustfmt clippy rust-analyzer gdb ];
  go = [ pkgs.go gopls delve ];
  python = [ python3 pyright ];
  electronics = [ openocd sigrok-cli ];
  embedded = [
    gcc-arm-embedded pkgsCross.riscv32-embedded.buildPackages.gcc openocd probe-rs-tools
    dfu-util picocom gdb cmake ninja gnumake python3
  ];
  rust-embedded = [ embeddedRust probe-rs-tools flip-link cargo-binutils elf2uf2-rs ];
  virtualization = [ qemu ];
  network = [ iproute2 ethtool tcpdump ];
} // {
  zephyr = mkShellNoCC {
    name = "zephyr";
    packages = [ zephyrPython cmake ninja dtc gperf ccache gcc-arm-embedded gdb openocd dfu-util picocom ];
    ZEPHYR_TOOLCHAIN_VARIANT = "gnuarmemb";
    GNUARMEMB_TOOLCHAIN_PATH = "${gcc-arm-embedded}";
  };
}
