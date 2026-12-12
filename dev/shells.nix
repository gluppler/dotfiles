pkgs:

with pkgs;
lib.mapAttrs (name: packages: mkShellNoCC { inherit name packages; }) {
  native = [ llvmPackages.clang llvmPackages.llvm llvmPackages.lld clang-tools cmake gnumake ninja gdb ];
  nix = [ nixd ];
  kernel = [ gcc binutils gnumake bc bison flex openssl pkg-config elfutils pahole ncurses perl ];
  wasm = [ llvmPackages.clang llvmPackages.lld wabt ];
  rust = [ rustc cargo rustfmt clippy rust-analyzer ];
  go = [ pkgs.go gopls ];
  python = [ python3 pyright ];
  electronics = [ openocd sigrok-cli ];
  virtualization = [ qemu ];
  network = [ iproute2 ethtool tcpdump ];
}
