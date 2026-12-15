{ config, lib, pkgs, ... }:

{
  options.workstation.development.enable = lib.mkOption {
    type = lib.types.bool;
    default = true;
    description = "Put everyday compilers, debuggers, language servers and KiCad on every user's PATH. Embedded, Zephyr and kernel kits stay in the dev shells.";
  };

  config = lib.mkIf config.workstation.development.enable {
    environment.systemPackages = with pkgs; [
      (lib.hiPrio gcc)
      clang
      clang-tools
      gnumake
      cmake
      ninja
      pkg-config
      gdb
      nasm
      go
      gopls
      rustc
      cargo
      rustfmt
      clippy
      rust-analyzer
      python3
      kicad
    ];
  };
}
