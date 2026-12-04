{ config, lib, pkgs, ... }:

{
  imports = [
    ./memory.nix
    ./vpn.nix
  ];

  nix.settings.experimental-features = [ "nix-command" "flakes" ];

  boot.loader.limine.enable = lib.mkDefault true;
  boot.loader.grub.enable = lib.mkDefault false;

  networking.networkmanager.enable = false;
  networking.wireless.iwd.enable = lib.mkDefault true;
  networking.useNetworkd = lib.mkDefault true;
  systemd.network.enable = lib.mkDefault true;
  services.resolved.enable = lib.mkDefault true;
  hardware.bluetooth.enable = lib.mkDefault true;

  services.seatd.enable = true;
  security.polkit.enable = true;
  security.rtkit.enable = true;
  hardware.graphics.enable = lib.mkDefault true;

  services.pipewire = {
    enable = true;
    alsa.enable = true;
    pulse.enable = true;
    wireplumber.enable = true;
  };

  services.upower.enable = true;
  services.udev.packages = [ pkgs.brightnessctl ];

  xdg.portal = {
    enable = true;
    config.common.default = lib.mkDefault [ "gtk" "wlr" ];
    extraPortals = [
      pkgs.xdg-desktop-portal-wlr
      pkgs.xdg-desktop-portal-gtk
    ];
  };

  programs.zsh.enable = true;
  users.defaultUserShell = pkgs.zsh;

  environment.systemPackages = with pkgs; [
    foot
    tmux
    yazi
    neovim
    git
    python3
  ];
}
