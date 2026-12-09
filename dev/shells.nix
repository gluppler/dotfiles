pkgs:

with pkgs;
lib.mapAttrs (name: packages: mkShellNoCC { inherit name packages; }) {
  native = [ llvmPackages.clang llvmPackages.llvm llvmPackages.lld cmake gnumake ninja gdb ];
  kernel = [ gcc binutils gnumake bc bison flex openssl pkg-config elfutils pahole ncurses perl ];
  wasm = [ llvmPackages.clang llvmPackages.lld wabt ];
  rust = [ rustc cargo rustfmt clippy ];
  go = [ pkgs.go gopls ];
  python = [ python3 ];
  electronics = [ openocd sigrok-cli ];
  virtualization = [ qemu ];
  network = [ iproute2 ethtool tcpdump ];
}
