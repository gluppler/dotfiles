{
  description = "My NixOS workstation";
  inputs.workstation.url = "github:gluppler/dotfiles";

  outputs = { workstation, ... }: {
    nixosConfigurations.workstation = workstation.lib.mkWorkstation {
      hardwareModule = ./hardware-configuration.nix;
      systemStateVersion = throw "Enter the installed system.stateVersion from your NixOS configuration";
      login = throw "Enter the desktop login for this machine";
      homeStateVersion = "24.11";
      hostName = "workstation";
      extraModules = [ ];
    };
  };
}
