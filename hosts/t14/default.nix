{ config, lib, pkgs, ... }:

{
  imports = [
    ../../modules/system/base.nix
  ];

  nixpkgs.hostPlatform = lib.mkDefault "x86_64-linux";
  networking.hostName = lib.mkDefault "nixos";

  hardware.enableRedistributableFirmware = lib.mkDefault true;
  hardware.cpu.intel.updateMicrocode = lib.mkDefault true;
  hardware.graphics = {
    enable = true;
    extraPackages = with pkgs; [
      intel-media-driver
      vpl-gpu-rt
    ];
  };

  services.thermald.enable = lib.mkDefault true;
  services.fwupd.enable = lib.mkDefault true;
  services.power-profiles-daemon.enable = lib.mkDefault false;
  services.tlp = {
    enable = lib.mkDefault true;
    settings = {
      CPU_SCALING_GOVERNOR_ON_AC = "performance";
      CPU_SCALING_GOVERNOR_ON_BAT = "powersave";
      START_CHARGE_THRESH_BAT0 = 75;
      STOP_CHARGE_THRESH_BAT0 = 80;
    };
  };

  boot.initrd.availableKernelModules = [
    "xhci_pci"
    "thunderbolt"
    "nvme"
    "usb_storage"
    "sd_mod"
  ];

  boot.loader.limine = {
    enable = lib.mkDefault true;
    efiSupport = lib.mkDefault true;
  };
  boot.loader.efi.canTouchEfiVariables = lib.mkDefault true;

  boot.initrd.luks.devices.cryptroot.device = lib.mkDefault "/dev/disk/by-label/cryptroot";

  fileSystems."/" = {
    device = lib.mkDefault "/dev/mapper/cryptroot";
    fsType = "btrfs";
    options = [ "subvol=@" "compress=zstd" "noatime" ];
  };

  fileSystems."/boot" = {
    device = lib.mkDefault "/dev/disk/by-label/ESP";
    fsType = "vfat";
    options = [ "umask=0077" ];
  };

  users.users.gluppler = {
    isNormalUser = true;
    extraGroups = [ "wheel" "video" "input" "seat" ];
  };

  system.stateVersion = "24.11";
}
