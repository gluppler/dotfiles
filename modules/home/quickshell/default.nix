{ config, lib, pkgs, inputs, khPalette, ... }:

let
  quickshellPkg = pkgs.quickshell or inputs.quickshell.packages.${pkgs.stdenv.hostPlatform.system}.default;
  cfg = config.workstation.quickshell;
  defaultWallpaper = pkgs.callPackage ../../../theme/kingdom-hearts/workspace-wallpaper.nix { };
  menuGlove = pkgs.callPackage ../../../theme/kingdom-hearts/menu-glove.nix { };
  workspaceEmblem = pkgs.callPackage ../../../theme/kingdom-hearts/workspace-emblem.nix { };
in
{
  imports = [ ./workspace-status.nix ];

  options.workstation.quickshell.reducedMotion = lib.mkOption {
    type = lib.types.bool;
    default = false;
    description = "Start the shell with reduced motion: no travel, colour and state changes kept. Toggle at runtime with `qs ipc call motion toggle` or the Pause Menu.";
  };

  config = {
    home.packages = [ quickshellPkg ];

    xdg.configFile."quickshell/palette.json".text = builtins.toJSON (khPalette // {
      inherit (cfg) reducedMotion;
      defaultWallpaper = "file://${defaultWallpaper}";
      workspaceEmblem = "file://${workspaceEmblem}";
      menuGlove = "file://${menuGlove}";
      workspaceGlassTop = "#a8345a88";
      workspaceGlassMiddle = "#e5152e50";
      workspaceGlassBottom = "#f00f233c";
      workspaceGlassBorder = "#7883bcf0";
      workspaceCardFill = "#48335579";
      wallpaperTintTop = "#66081329";
      wallpaperTintMiddle = "#260d2a52";
      wallpaperTintBottom = "#8008172d";
    });
    xdg.configFile."quickshell/WorkspaceBar.qml".source = ../../../config/quickshell/WorkspaceBar.qml;
    xdg.configFile."quickshell/shell.qml".source = ../../../config/quickshell/shell.qml;
    xdg.configFile."quickshell/TargetModel.qml".source = ../../../config/quickshell/TargetModel.qml;
    xdg.configFile."quickshell/CommandMenu.qml".source = ../../../config/quickshell/CommandMenu.qml;
    xdg.configFile."quickshell/HudGauges.qml".source = ../../../config/quickshell/HudGauges.qml;
    xdg.configFile."quickshell/PauseMenu.qml".source = ../../../config/quickshell/PauseMenu.qml;
    xdg.configFile."quickshell/Notifications.qml".source = ../../../config/quickshell/Notifications.qml;
    xdg.configFile."quickshell/SoundCue.qml".source = ../../../config/quickshell/SoundCue.qml;
    xdg.configFile."quickshell/SituationCommand.qml".source = ../../../config/quickshell/SituationCommand.qml;
  };
}
