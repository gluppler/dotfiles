{ desktopUser, lib, ... }:

{
  imports = [
    ../../modules/system/base.nix
    ./hardware.nix
  ];

  networking.hostName = lib.mkDefault "nixos";

  boot.loader.systemd-boot.enable = lib.mkDefault false;
  boot.loader.limine = {
    enable = lib.mkDefault true;
    efiSupport = lib.mkDefault true;
    maxGenerations = lib.mkDefault 10;
  };
  boot.loader.efi.canTouchEfiVariables = lib.mkDefault true;
  workstation.khBoot.enableGreeter = lib.mkDefault true;

  specialisation.recovery.configuration = {
    system.nixos.tags = [ "recovery" ];
    boot.kernelParams = [ "systemd.unit=multi-user.target" ];
    boot.plymouth.enable = lib.mkForce false;
    services.displayManager.sddm.enable = lib.mkForce false;
    services.greetd.enable = lib.mkForce false;
  };

  users.users.${desktopUser} = {
    isNormalUser = true;
    extraGroups = [ "wheel" "video" "input" "seat" ];
  };

  system.stateVersion = "26.05";
}
