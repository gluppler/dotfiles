{ config, lib, pkgs, osConfig, khPalette, ... }:

let
  cfg = config.workstation.quickshell;
  refreshShell = pkgs.callPackage ./refresh.nix { };
  defaultWallpaper = pkgs.callPackage ../../theme/kingdom-hearts/workspace-wallpaper.nix { };
  wallpapers = pkgs.callPackage ../../theme/kingdom-hearts/wallpapers.nix { };
  lockBackdrops = pkgs.callPackage ../../theme/kingdom-hearts/lock-backdrop.nix {
    inherit khPalette;
    wallpaper = defaultWallpaper;
  };
  menuGlove = pkgs.callPackage ../../theme/kingdom-hearts/menu-glove.nix { };
  workspaceEmblem = pkgs.callPackage ../../theme/kingdom-hearts/workspace-emblem.nix { };
  icon = path: hash: pkgs.fetchurl {
    url = "https://raw.githubusercontent.com/Televo/kingdom-hearts-recollection/579980371785c1d382e7d38098f86667dc3a0cba/${path}";
    inherit hash;
  };
  icons = {
    bluetooth = icon "Minimal/Config/Accessory.png" "sha256-iMBMbFPXycJWrlC3drK2n+2r98IKF8XBRHgq8kg4SaI=";
    command = icon "Minimal/Config/Ability.png" "sha256-2Hhop0/uldBp/NYzVreBM7J10iFOlLhbHTjQ8bL+UrU=";
    cross = icon "Minimal/Interface/Cross.png" "sha256-UI1ozd+K5ww8MeXY4lC+6ttbTrSmdGmGYxlUnoPEcEI=";
    drive = icon "Minimal/Key%20Items/KH2/Drive%20Form.png" "sha256-aCMc+1nGOBt3Nqc0GLxTIiUSd7TDPt5siP1Ioo+alxE=";
    item = icon "Minimal/Config/Item.png" "sha256-ylhKRFu8T4rQSI2TfSUm7Ys0d+aYvaMGWh+Lt6s3XEw=";
    network = icon "Minimal/Interface/PC%20Connected.png" "sha256-kSwWpnEJ/7b50kblGPoUaYGuAFcoAja9KcgFf6cXFYI=";
    note = icon "Progression/Atlantica/Tutorial.png" "sha256-GC1ipxJiKg0YrAEmOsTrIhLaGNJEX7sTWcjsvUYUXZQ=";
    overview = icon "Minimal/Interface/PC%20Detected.png" "sha256-P8FwRyAFxErWT7FT3XH8Ch01+sYIZz59En/Hw0SJz84=";
    pause = icon "Minimal/Magic/Stop.png" "sha256-jlVZu9J0ZhLfXIYqsT/ZTr+noEtYvqFv+c45MLdMgXA=";
    power = icon "Minimal/Magic/Thunder.png" "sha256-ePBkdEDpgOc5zpgSVyCddc8QMAfRD8VJTLd3wc6PvHw=";
    search = icon "Minimal/Interface/Searching.png" "sha256-H6IanUbRM+ZS1Jd+sjMG4kBbv9qljD7WWQncCntxs/I=";
  };
  workspaceArt = pkgs.runCommand "workspace-art" {
    nativeBuildInputs = [ pkgs.imagemagick ];
    MAGICK_THREAD_LIMIT = 1;
  } ''
    mkdir -p "$out"
    ${lib.concatStringsSep "\n" (lib.mapAttrsToList (name: image:
      ''magick ${image} -resize '96x96>' -depth 8 -strip "$out/${name}.png"''
    ) icons)}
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
    home.packages = [ pkgs.quickshell ];

    home.activation.refreshQuickshell = lib.hm.dag.entryAfter [ "linkGeneration" ] ''
      if [[ -v oldGenPath && "$oldGenPath" != "$newGenPath" ]]; then
        runtime="XDG_RUNTIME_DIR=''${XDG_RUNTIME_DIR:-/run/user/$UID}"
        if env "$runtime" ${pkgs.systemd}/bin/systemctl --user is-active --quiet niri.service; then
          relative=${lib.escapeShellArg (lib.removePrefix "${config.home.homeDirectory}/" config.xdg.configHome + "/quickshell")}
          run env "$runtime" ${pkgs.systemd}/bin/systemd-run --user --quiet --wait --collect \
            --unit=workstation-quickshell-refresh -- ${lib.getExe refreshShell} \
            ${lib.escapeShellArg (config.xdg.configHome + "/quickshell")} \
            "$oldGenPath/home-files/$relative" "$newGenPath/home-files/$relative" \
            || warnEcho "Quickshell refresh failed. Sign out and back in to load the new shell."
        fi
      fi
    '';

    xdg.configFile = lib.genAttrs' [
      ./CommandMenu.qml
      ./HudGauges.qml
      ./Lang.qml
      ./Notifications.qml
      ./PauseMenu.qml
      ./Shotlock.qml
      ./SituationCommand.qml
      ./SoundCue.qml
      ./TargetModel.qml
      ./PillInput.qml
      ./PlaybackArt.qml
      ./WallpaperPicker.qml
      ./WallpaperState.qml
      ./WallpaperView.qml
      ./WorkspaceBar.qml
      ./WorkspaceCalendar.qml
      ./WorkspaceStatus.qml
      ./WorldTravel.qml
      ./shell.qml
    ] (source: lib.nameValuePair "quickshell/${builtins.baseNameOf source}" { inherit source; }) // {
      "quickshell/strings-en.json".source = ../language/en.json;
      "quickshell/palette.json".text = builtins.toJSON (khPalette // {
        inherit (cfg) reducedMotion;
        networkManager = osConfig.networking.networkmanager.enable;
        pactl = lib.getExe' pkgs.pulseaudio "pactl";
        language = osConfig.workstation.language;
        defaultWallpaper = "file://${defaultWallpaper}";
        wallpaperDirectory = "file://${wallpapers}/";
        wallpaperDesigns = wallpapers.designs;
        lockPreview = "file://${lockBackdrops.en}/preview.png";
        workspaceEmblem = "file://${workspaceEmblem}";
        workspaceIcons = lib.mapAttrs (name: _: "file://${workspaceArt}/${name}.png") icons;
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
    };
  };
}
