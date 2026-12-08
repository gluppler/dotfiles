{ mkSystem, nixosConfigurations, lib }:

let
  mkGuest = system: mkSystem {
    inherit system;
    hostModule = ./tests/fixtures/nixos/default.nix;
    compositorModule = ../modules/home/compositor/niri/default.nix;
  };
  profileCheck = _: profile:
    let toplevel = profile.config.system.build.toplevel;
    in builtins.seq toplevel.drvPath toplevel;
in {
  aarch64-linux = lib.mapAttrs profileCheck {
    vm-niri = mkGuest "aarch64-linux";
  };
  x86_64-linux = lib.mapAttrs profileCheck {
    vm-niri-x86_64 = mkGuest "x86_64-linux";
    inherit (nixosConfigurations) nixos niri;
  };
}
