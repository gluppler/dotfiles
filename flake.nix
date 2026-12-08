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
      mkSystem = { hostModule, compositorModule, system, desktopUser ? "gluppler" }: nixpkgs.lib.nixosSystem {
        specialArgs = { inherit inputs khPalette desktopUser; };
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
            home-manager.users.${desktopUser} = {
              imports = [
                ./modules/home/apps
                ./modules/home/kh-assets.nix
                ./modules/home/kh-theme.nix
                ./modules/home/quickshell/default.nix
                ./modules/home/kh-native-shell/default.nix
                compositorModule
              ];
              home.stateVersion = "24.11";
            };
          }
        ];
      };
      niriSystem = mkSystem {
        desktopUser = "gluppler";
        hostModule = ./hosts/nixos/default.nix;
        compositorModule = ./modules/home/compositor/niri/default.nix;
        system = "x86_64-linux";
      };
      vmConfigurations = {
        vm-niri = mkSystem {
          hostModule = ./tests/fixtures/nixos/default.nix;
          compositorModule = ./modules/home/compositor/niri/default.nix;
          system = "aarch64-linux";
        };
        vm-niri-x86_64 = mkSystem {
          hostModule = ./tests/fixtures/nixos/default.nix;
          compositorModule = ./modules/home/compositor/niri/default.nix;
          system = "x86_64-linux";
        };
      };
      nixosConfigurations = {
        niri = niriSystem;
        nixos = niriSystem;
      };
      profileCheck = _: profile:
        let toplevel = profile.config.system.build.toplevel;
        in builtins.seq toplevel.drvPath toplevel;
    in {
      inherit nixosConfigurations;
      checks.aarch64-linux = nixpkgs.lib.mapAttrs profileCheck {
        inherit (vmConfigurations) vm-niri;
      };
      checks.x86_64-linux = nixpkgs.lib.mapAttrs profileCheck {
        inherit (vmConfigurations) vm-niri-x86_64;
        inherit (nixosConfigurations) nixos niri;
      };
    };
}
