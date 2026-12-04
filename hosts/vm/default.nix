{ config, lib, pkgs, modulesPath, ... }:

{
  imports = [
    (modulesPath + "/profiles/qemu-guest.nix")
    ../../modules/system/base.nix
  ];

  nixpkgs.hostPlatform = lib.mkDefault "aarch64-linux";

  boot.loader.limine.enable = lib.mkDefault true;
  boot.loader.limine.efiSupport = lib.mkDefault true;
  boot.loader.efi.canTouchEfiVariables = false;

  fileSystems."/" = {
    device = "/dev/disk/by-label/nixos";
    fsType = "btrfs";
    options = [ "compress=zstd" "noatime" ];
  };

  networking.hostName = lib.mkDefault "nixos";

  users.users.gluppler = {
    isNormalUser = true;
    extraGroups = [ "wheel" "video" "input" "seat" ];
    initialPassword = "nixos";
  };

  services.getty.autologinUser = "gluppler";

  system.stateVersion = "24.11";
}
