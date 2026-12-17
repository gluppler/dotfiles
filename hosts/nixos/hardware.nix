{ lib, pkgs, ... }:

{
  hardware.cpu.intel.updateMicrocode = lib.mkDefault true;
  workstation.intelMedia.enable = lib.mkDefault true;
  hardware.graphics = {
    enable = true;
    extraPackages = [ pkgs.vpl-gpu-rt ];
  };

  services.thermald.enable = lib.mkDefault true;
  services.lvm.enable = lib.mkDefault false;
  services.power-profiles-daemon.enable = lib.mkDefault false;
  services.tlp = {
    enable = lib.mkDefault true;
    settings = {
      CPU_SCALING_GOVERNOR_ON_AC = "powersave";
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
}
