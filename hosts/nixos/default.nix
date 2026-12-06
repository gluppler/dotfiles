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

  boot.kernelPackages = lib.mkDefault pkgs.linuxPackages_latest;

  boot.initrd.availableKernelModules = [
    "xhci_pci"
    "thunderbolt"
    "nvme"
    "usb_storage"
    "sd_mod"
    "sdhci_pci"
  ];

  boot.loader.systemd-boot.enable = lib.mkDefault false;
  boot.loader.limine = {
    enable = lib.mkDefault true;
    efiSupport = lib.mkDefault true;
    maxGenerations = lib.mkDefault 10;
  };
  boot.loader.efi.canTouchEfiVariables = lib.mkDefault true;
  workstation.khBoot.enableGreeter = lib.mkDefault true;

  fileSystems."/" = {
    device = lib.mkDefault "/dev/disk/by-label/root";
    fsType = "btrfs";
    options = [ "compress=zstd" "noatime" ];
  };

  fileSystems."/home" = {
    device = lib.mkDefault "/dev/disk/by-label/root";
    fsType = "btrfs";
    options = [ "subvol=home" "compress=zstd" "noatime" ];
  };

  fileSystems."/nix" = {
    device = lib.mkDefault "/dev/disk/by-label/root";
    fsType = "btrfs";
    options = [ "subvol=nix" "compress=zstd" "noatime" ];
  };

  fileSystems."/boot" = {
    device = lib.mkDefault "/dev/nvme0n1p1";
    fsType = "vfat";
    options = [ "fmask=0077" "dmask=0077" ];
  };

  swapDevices = lib.mkDefault [
    { device = "/dev/disk/by-label/swap"; }
  ];

  specialisation.recovery.configuration = {
    system.nixos.tags = [ "recovery" ];
    boot.kernelParams = [ "systemd.unit=multi-user.target" ];
    boot.plymouth.enable = lib.mkForce false;
    services.displayManager.sddm.enable = lib.mkForce false;
    services.greetd.enable = lib.mkForce false;
  };

  users.users.gluppler = {
    isNormalUser = true;
    extraGroups = [ "wheel" "video" "input" "seat" ];
  };

  system.stateVersion = "26.05";
}
