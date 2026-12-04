{ config, lib, pkgs, ... }:

{
  zramSwap = {
    enable = lib.mkDefault true;
    algorithm = lib.mkDefault "zstd";
    memoryPercent = lib.mkDefault 25;
  };

  nix.settings.auto-optimise-store = lib.mkDefault true;

  services.avahi.enable = lib.mkDefault false;
  services.printing.enable = lib.mkDefault false;
  services.speechd.enable = lib.mkDefault false;
  services.geoclue2.enable = lib.mkDefault false;
  documentation.nixos.enable = lib.mkDefault false;
  programs.command-not-found.enable = lib.mkDefault false;

  services.journald.settings.Journal = {
    RuntimeMaxUse = lib.mkDefault "32M";
    SystemMaxUse = lib.mkDefault "128M";
  };

  boot.kernel.sysctl = {
    "vm.swappiness" = lib.mkDefault 10;
    "vm.vfs_cache_pressure" = lib.mkDefault 50;
    "kernel.sysrq" = lib.mkDefault 176;
    "kernel.nmi_watchdog" = lib.mkDefault 0;
  };
}
