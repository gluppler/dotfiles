{
  description = "Kingdom Hearts daily-driver NixOS and Home Manager configuration";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
    home-manager = {
      url = "github:nix-community/home-manager";
      inputs.nixpkgs.follows = "nixpkgs";
    };
    rust-overlay = {
      url = "github:oxalica/rust-overlay";
      inputs.nixpkgs.follows = "nixpkgs";
    };
  };

  outputs = { self, nixpkgs, home-manager, ... }@inputs:
    let
      palette = import ./theme/kingdom-hearts/palette.nix;
      inherit (palette) plymouthOpening;
      khPalette = builtins.removeAttrs palette [ "plymouthOpening" ];
      desktopUser = "gluppler";
      defaultHomeStateVersion = "24.11";
      mkWorkstation = {
        hardwareModule, systemStateVersion, login,
        homeStateVersion ? defaultHomeStateVersion,
        hostName ? "nixos",
        extraModules ? [ ],
      }: nixpkgs.lib.nixosSystem {
        specialArgs = {
          inherit inputs khPalette plymouthOpening hardwareModule systemStateVersion;
          desktopUser = login;
        };
        modules = [
          {
            nixpkgs.hostPlatform = nixpkgs.lib.mkDefault "x86_64-linux";
            networking.hostName = nixpkgs.lib.mkDefault hostName;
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
        ] ++ extraModules;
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
      packages.x86_64-linux = {
        niri-projection = nixpkgs.legacyPackages.x86_64-linux.callPackage ./pkgs/niri-projection/override.nix { };
        workstation-install = nixpkgs.legacyPackages.x86_64-linux.callPackage ./pkgs/workstation-install {
          rev = self.rev or "";
        };
      };
      apps.x86_64-linux.install = {
        type = "app";
        program = "${self.packages.x86_64-linux.workstation-install}/bin/workstation-install";
        meta.description = "Install the workstation on an existing x86-64 UEFI NixOS system";
      };
      devShells.x86_64-linux = import ./dev/shells.nix {
        pkgs = nixpkgs.legacyPackages.x86_64-linux;
        inherit (inputs) rust-overlay;
      };
      checks = import ./dev/nixos-checks.nix {
        inherit self desktopUser mkWorkstation nixosConfigurations;
        inherit (nixpkgs) lib;
      };
    };
}
