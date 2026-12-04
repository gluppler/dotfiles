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
    mangowm = {
      url = "github:DreamMaoMao/mangowc";
      inputs.nixpkgs.follows = "nixpkgs";
    };
  };

  outputs = { self, nixpkgs, home-manager, quickshell, mangowm, ... }@inputs:
    let
      khPalette = import ./theme/kingdom-hearts/palette.nix;
      mkSystem = { hostModule, compositorModule, system }: nixpkgs.lib.nixosSystem {
        specialArgs = { inherit inputs khPalette; };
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
            home-manager.users.gluppler = {
              imports = [
                ./modules/home/shell.nix
                ./modules/home/quickshell/default.nix
                compositorModule
              ];
              home.stateVersion = "24.11";
            };
          }
        ];
      };
      nixosConfigurations = {
        vm-niri = mkSystem {
          hostModule = ./hosts/vm/default.nix;
          compositorModule = ./modules/home/compositor/niri/default.nix;
          system = "aarch64-linux";
        };
        vm-mangowm = mkSystem {
          hostModule = ./hosts/vm/default.nix;
          compositorModule = ./modules/home/compositor/mangowm/default.nix;
          system = "aarch64-linux";
        };
        vm-niri-x86_64 = mkSystem {
          hostModule = ./hosts/vm/default.nix;
          compositorModule = ./modules/home/compositor/niri/default.nix;
          system = "x86_64-linux";
        };
        vm-mangowm-x86_64 = mkSystem {
          hostModule = ./hosts/vm/default.nix;
          compositorModule = ./modules/home/compositor/mangowm/default.nix;
          system = "x86_64-linux";
        };
        t14-niri = mkSystem {
          hostModule = ./hosts/t14/default.nix;
          compositorModule = ./modules/home/compositor/niri/default.nix;
          system = "x86_64-linux";
        };
        t14-mangowm = mkSystem {
          hostModule = ./hosts/t14/default.nix;
          compositorModule = ./modules/home/compositor/mangowm/default.nix;
          system = "x86_64-linux";
        };
      };
      profileCheck = _: profile:
        let toplevel = profile.config.system.build.toplevel;
        in builtins.seq toplevel.drvPath toplevel;
    in {
      inherit nixosConfigurations;
      checks.aarch64-linux = nixpkgs.lib.mapAttrs profileCheck {
        inherit (nixosConfigurations) vm-niri vm-mangowm;
      };
      checks.x86_64-linux = nixpkgs.lib.mapAttrs profileCheck {
        inherit (nixosConfigurations) vm-niri-x86_64 vm-mangowm-x86_64 t14-niri t14-mangowm;
      };
    };
}
