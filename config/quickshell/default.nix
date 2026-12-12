{ config, lib, pkgs, inputs, khPalette, ... }:

let
  quickshellPkg = pkgs.quickshell or inputs.quickshell.packages.${pkgs.stdenv.hostPlatform.system}.default;
  cfg = config.workstation.quickshell;
  defaultWallpaper = pkgs.callPackage ../../theme/kingdom-hearts/workspace-wallpaper.nix { };
  menuGlove = pkgs.callPackage ../../theme/kingdom-hearts/menu-glove.nix { };
  workspaceEmblem = pkgs.callPackage ../../theme/kingdom-hearts/workspace-emblem.nix { };
  icon = name: hash: pkgs.fetchurl {
    url = "https://raw.githubusercontent.com/Televo/kingdom-hearts-recollection/3a712e83ecbb95e871109a52396d3fda8e7cc67a/Minimal/Config/${name}.png";
    inherit hash;
  };
  overview = icon "PC%20Detected" "sha256-P8FwRyAFxErWT7FT3XH8Ch01+sYIZz59En/Hw0SJz84=";
  commands = icon "Ability" "sha256-2Hhop0/uldBp/NYzVreBM7J10iFOlLhbHTjQ8bL+UrU=";
  workspaceArt = pkgs.runCommand "workspace-art" {
    nativeBuildInputs = [ pkgs.imagemagick ];
    MAGICK_THREAD_LIMIT = 1;
  } ''
    mkdir -p "$out"
    magick -seed 32929 -size 96x96 xc:gray -colorspace Gray +noise Random -depth 8 -strip "$out/grain.png"
    magick ${overview} -resize '96x96>' -depth 8 -strip "$out/overview.png"
    magick ${commands} -resize '96x96>' -depth 8 -strip "$out/command.png"
    for image in "$out"/*.png; do
      test "$(wc -c < "$image")" -le 32768
    done
  '';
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
      workspaceOverviewIcon = "file://${workspaceArt}/overview.png";
      workspaceCommandIcon = "file://${workspaceArt}/command.png";
      workspaceGrain = "file://${workspaceArt}/grain.png";
      menuGlove = "file://${menuGlove}";
      workspaceGlassTop = "#a8345a88";
      workspaceGlassMiddle = "#e5152e50";
      workspaceGlassBottom = "#f00f233c";
      workspaceGlassBorder = "#7883bcf0";
      workspaceRailTop = "#263f64";
      workspaceRailMiddle = "#152e50";
      workspaceRailBottom = "#0f233c";
      workspaceCardFill = "#48335579";
      wallpaperTintTop = "#66081329";
      wallpaperTintMiddle = "#260d2a52";
      wallpaperTintBottom = "#8008172d";
    });
    xdg.configFile."quickshell/WorkspaceBar.qml".source = ./WorkspaceBar.qml;
    xdg.configFile."quickshell/shell.qml".source = ./shell.qml;
    xdg.configFile."quickshell/Shotlock.qml".source = ./Shotlock.qml;
    xdg.configFile."quickshell/TargetModel.qml".source = ./TargetModel.qml;
    xdg.configFile."quickshell/CommandMenu.qml".source = ./CommandMenu.qml;
    xdg.configFile."quickshell/HudGauges.qml".source = ./HudGauges.qml;
    xdg.configFile."quickshell/PauseMenu.qml".source = ./PauseMenu.qml;
    xdg.configFile."quickshell/Notifications.qml".source = ./Notifications.qml;
    xdg.configFile."quickshell/SoundCue.qml".source = ./SoundCue.qml;
    xdg.configFile."quickshell/SituationCommand.qml".source = ./SituationCommand.qml;
  };
}
