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
    niri = {
      url = "github:sodiboo/niri-flake";
      inputs.nixpkgs.follows = "nixpkgs";
    };
    mangowm = {
      url = "github:DreamMaoMao/mangowc";
      inputs.nixpkgs.follows = "nixpkgs";
    };
  };

  outputs = { self, nixpkgs, home-manager, quickshell, niri, mangowm, ... }@inputs:
    let
      khPalette = import ./theme/kingdom-hearts/palette.nix;
      mkVmSystem = compositorModule: nixpkgs.lib.nixosSystem {
        specialArgs = { inherit inputs khPalette; };
        modules = [
          ./hosts/vm/default.nix
          home-manager.nixosModules.home-manager
          {
            home-manager.useGlobalPkgs = true;
            home-manager.useUserPackages = true;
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
    in {
      nixosConfigurations = {
        vm-niri = mkVmSystem ./modules/home/compositor/niri/default.nix;
        vm-mangowm = mkVmSystem ./modules/home/compositor/mangowm/default.nix;
      };
    };
}
