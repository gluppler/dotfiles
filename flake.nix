{
  description = "Kingdom Hearts daily-driver NixOS and Home Manager configuration";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
    home-manager = {
      url = "github:nix-community/home-manager";
      inputs.nixpkgs.follows = "nixpkgs";
    };
    quickshell = {
      url = "git+https://git.outfoxxed.me/outfoxxed/quickshell";
      inputs.nixpkgs.follows = "nixpkgs";
    };
  };

  outputs = { self, nixpkgs, home-manager, quickshell, ... }@inputs:
    let
      khPalette = import ./theme/kingdom-hearts/palette.nix;
      desktopUser = "gluppler";
      defaultHomeStateVersion = "24.11";
      mkWorkstation = {
        hardwareModule, systemStateVersion, login,
        homeStateVersion ? defaultHomeStateVersion,
      }: nixpkgs.lib.nixosSystem {
        specialArgs = {
          inherit inputs khPalette hardwareModule systemStateVersion;
          desktopUser = login;
        };
        modules = [
          {
            nixpkgs.hostPlatform = "x86_64-linux";
            system.configurationRevision = self.rev or self.dirtyRev or "dirty";
          }
          ./hosts/nixos/default.nix
          home-manager.nixosModules.home-manager
          {
            home-manager.useGlobalPkgs = true;
            home-manager.useUserPackages = true;
            home-manager.backupFileExtension = "hm-bak";
            home-manager.extraSpecialArgs = { inherit inputs khPalette; };
            home-manager.users.${login} = {
              imports = [
                ./config
                ./theme/kingdom-hearts/assets.nix
                ./theme/kingdom-hearts
                ./config/quickshell
                ./config/niri
              ];
              home.stateVersion = homeStateVersion;
            };
          }
        ];
      };
      niriSystem = mkWorkstation {
        hardwareModule = ./hosts/nixos/hardware.nix;
        login = desktopUser;
        systemStateVersion = "26.05";
      };
      nixosConfigurations = {
        niri = niriSystem;
        nixos = niriSystem;
      };
    in {
      inherit nixosConfigurations;
      lib.mkWorkstation = mkWorkstation;
      templates.workstation = {
        path = ./templates/workstation;
        description = "Niri workstation for an existing x86-64 UEFI NixOS installation";
      };
      packages.x86_64-linux.niri-projection =
        nixpkgs.legacyPackages.x86_64-linux.callPackage ./pkgs/niri-projection/override.nix { };
      devShells.x86_64-linux = import ./dev/shells.nix nixpkgs.legacyPackages.x86_64-linux;
      checks = import ./dev/nixos-checks.nix {
        inherit self desktopUser mkWorkstation nixosConfigurations;
        inherit (nixpkgs) lib;
      };
    };
}
