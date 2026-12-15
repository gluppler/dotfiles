{ config, lib, ... }:

let
  keep = config.workstation.keepGenerations;
in {
  options.workstation.keepGenerations = lib.mkOption {
    type = lib.types.ints.positive;
    default = 1;
    description = "How many system generations to keep. Each switch deletes the older ones, and the boot menu lists only these. The recovery entry belongs to the newest generation, so it stays.";
  };

  config = {
    boot.loader.limine.maxGenerations = keep;
    boot.loader.systemd-boot.configurationLimit = keep;
    nix.gc.automatic = lib.mkDefault true;
    nix.gc.dates = lib.mkDefault "weekly";
    system.activationScripts.pruneGenerations.text = ''
      (
        keep=${toString keep}
        nixEnv=${config.nix.package}/bin/nix-env
        ${builtins.readFile ./prune-generations.sh}
      )
    '';
  };
}
