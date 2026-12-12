{ desktopUser, lib, pkgs, modulesPath, ... }:

{
  imports = [
    (modulesPath + "/profiles/qemu-guest.nix")
    ../../../../modules/system/base.nix
  ];

  nixpkgs.hostPlatform = lib.mkDefault "aarch64-linux";
  services.lvm.enable = lib.mkDefault false;

  boot.loader.limine.enable = lib.mkDefault true;
  boot.loader.limine.efiSupport = lib.mkDefault true;
  boot.loader.efi.canTouchEfiVariables = false;
  workstation.khBoot.enableGreeter = lib.mkDefault false;
  boot.kernelParams = lib.mkDefault (
    if pkgs.stdenv.hostPlatform.isAarch64 then
      [ "console=ttyAMA0,115200" ]
    else
      [ "console=ttyS0,115200" ]
  );

  fileSystems."/" = {
    device = lib.mkDefault "/dev/disk/by-label/nixos";
    fsType = "btrfs";
    options = [ "compress=zstd" "noatime" ];
  };

  fileSystems."/boot" = {
    device = lib.mkDefault "/dev/disk/by-label/ESP";
    fsType = "vfat";
    options = [ "umask=0077" ];
  };

  networking.hostName = lib.mkDefault "nixos";

  users.users.${desktopUser} = {
    isNormalUser = true;
    extraGroups = [ "wheel" "video" "input" "seat" ];
    initialPassword = "nixos";
  };

  services.getty.autologinUser = desktopUser;

  specialisation.recovery.configuration = {
    boot.plymouth.enable = lib.mkForce false;
    services.displayManager.sddm.enable = lib.mkForce false;
  };

  system.stateVersion = "24.11";
}
