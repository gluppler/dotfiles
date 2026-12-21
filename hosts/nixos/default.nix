{ desktopUser, hardwareModule, systemStateVersion, lib, ... }:

{
  imports = [
    ../../modules/system/base.nix
    hardwareModule
  ];

  nixpkgs.overlays = [
    (_: previous: {
      niri = previous.callPackage ../../pkgs/niri-projection/override.nix { inherit (previous) niri; };
      tmux = previous.tmux.overrideAttrs (old: {
        patches = (old.patches or [ ]) ++ [ ../../pkgs/tmux-3.8-sixel-resize.patch ];
      });
      quickshell = previous.quickshell.overrideAttrs (old: {
        cmakeFlags = old.cmakeFlags ++ [
          "-DHYPRLAND=OFF"
          "-DSCREENCOPY_HYPRLAND_TOPLEVEL=OFF"
          "-DI3=OFF"
        ];
        patches = (old.patches or [ ]) ++ [
          ../../pkgs/quickshell-virtual-source.patch
          ../../pkgs/quickshell-build.patch
        ];
      });
    })
  ];
  systemd.user.services.niri.environment.NIRI_WORKSPACE_PROJECTION = "1";

  boot.loader.systemd-boot.enable = lib.mkDefault false;
  boot.loader.limine = {
    efiSupport = lib.mkDefault true;
  };
  boot.loader.efi.canTouchEfiVariables = lib.mkDefault true;
  workstation.khBoot.enableGreeter = lib.mkDefault true;

  specialisation.recovery.configuration = {
    system.nixos.tags = [ "recovery" ];
    boot.kernelParams = [ "systemd.unit=multi-user.target" ];
    boot.plymouth.enable = lib.mkForce false;
    services.displayManager.sddm.enable = lib.mkForce false;
  };

  users.users.${desktopUser} = {
    isNormalUser = true;
    extraGroups = [ "wheel" "video" "input" "seat" ];
  };

  system.stateVersion = systemStateVersion;
}
