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
      mkSystem = {
        hostModule, compositorModule, system, login ? desktopUser,
        homeStateVersion ? defaultHomeStateVersion, hostArgs ? { },
      }: nixpkgs.lib.nixosSystem {
        specialArgs = { inherit inputs khPalette; desktopUser = login; } // hostArgs;
        modules = [
          {
            nixpkgs.hostPlatform = system;
            system.configurationRevision = self.rev or self.dirtyRev or "dirty";
          }
          hostModule
          home-manager.nixosModules.home-manager
          {
            home-manager.useGlobalPkgs = true;
            home-manager.useUserPackages = true;
            home-manager.backupFileExtension = "hm-bak";
            home-manager.extraSpecialArgs = { inherit inputs khPalette; };
            home-manager.users.${login} = {
              imports = [
                ./modules/home/apps
                ./modules/home/kh-assets.nix
                ./modules/home/kh-theme.nix
                ./modules/home/quickshell/default.nix
                compositorModule
              ];
              home.stateVersion = homeStateVersion;
            };
          }
        ];
      };
      mkWorkstation = {
        hardwareModule, systemStateVersion, login,
        homeStateVersion ? defaultHomeStateVersion,
      }: mkSystem {
        inherit login homeStateVersion;
        hostArgs = { inherit hardwareModule systemStateVersion; };
        hostModule = ./hosts/nixos/default.nix;
        compositorModule = ./modules/home/compositor/niri/default.nix;
        system = "x86_64-linux";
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
        inherit desktopUser mkSystem mkWorkstation nixosConfigurations;
        inherit (nixpkgs) lib;
      };
    };
}
