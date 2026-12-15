{ config, lib, pkgs, ... }:

let
  cfg = config.workstation.khAssets;
  soundPackage = pkgs.callPackage ./sound-theme.nix { };
  soundTheme = soundPackage.index;
  stageScript = pkgs.writeShellApplication {
    name = "kh-stage-assets";
    runtimeInputs = [ pkgs.coreutils pkgs.fontconfig ];
    text = ''
      set -euo pipefail
      if [ "$#" -lt 1 ] || [ "$1" = "--help" ] || [ "$1" = "-h" ]; then
        printf '%s\n' "Usage: kh-stage-assets <kingdom-hearts-dir> [wallpaper-filename]"
        exit 0
      fi
      src="$1"
      wallpaper="''${2:-${cfg.wallpaper}}"
      pack="$src/Kingdom Hearts ReCollection"
      if [ ! -d "$pack" ]; then
        printf '%s\n' "Missing Kingdom Hearts ReCollection under $src" >&2
        exit 1
      fi
      data_home="''${XDG_DATA_HOME:-$HOME/.local/share}"
      mkdir -p \
        "$data_home/fonts/kingdom-hearts" \
        "$data_home/backgrounds/kingdom-hearts" \
        "$data_home/icons/kingdom-hearts" \
        "$data_home/sounds/kingdom-hearts/stereo"
      cp -f "$pack"/Fonts/*.otf "$data_home/fonts/kingdom-hearts/" || true
      find "$src" -maxdepth 2 -type f \( -iname "OpenMono*.ttf" -o -iname "OpenMono*.otf" \) -exec cp -f {} "$data_home/fonts/kingdom-hearts/" \;
      if [ -f "$pack/Wallpapers/$wallpaper" ]; then
        cp -f "$pack/Wallpapers/$wallpaper" "$data_home/backgrounds/kingdom-hearts/active.jpg"
      fi
      if [ -d "$pack/Minimal" ]; then
        cp -rf "$pack/Minimal/." "$data_home/icons/kingdom-hearts/"
      fi
      sounds="$pack/Sound Effects/Menu"
      [ -d "$sounds" ] || sounds="$pack/Sound Effects/User Interface"
      if [ -d "$sounds" ]; then
        cp -f "$sounds/Title Screen Start.wav" "$data_home/sounds/kingdom-hearts/stereo/service-login.wav" || true
        cp -f "$sounds/Information.wav" "$data_home/sounds/kingdom-hearts/stereo/dialog-information.wav" || true
        cp -f "$sounds/Menu Select.wav" "$data_home/sounds/kingdom-hearts/stereo/button-pressed.wav" || true
        cp -f "$sounds/Menu Open.wav" "$data_home/sounds/kingdom-hearts/stereo/window-attention.wav" || true
        cp -f "$sounds/Menu Denied.wav" "$data_home/sounds/kingdom-hearts/stereo/bell-window-system.wav" || true
        cp -f "$sounds/Menu Move.wav" "$data_home/sounds/kingdom-hearts/stereo/menu-move.wav" || true
      fi
      cat > "$data_home/sounds/kingdom-hearts/index.theme" <<'EOF'
${soundTheme}EOF
      fc-cache -f "$data_home/fonts/kingdom-hearts" >/dev/null 2>&1 || true
      printf '%s\n' "Staged Kingdom Hearts assets into $data_home"
    '';
  };
in
{
  options.workstation.khAssets = {
    sourceDir = lib.mkOption {
      type = lib.types.nullOr lib.types.path;
      default = null;
    };
    openMonoDir = lib.mkOption {
      type = lib.types.nullOr lib.types.path;
      default = null;
    };
    wallpaper = lib.mkOption {
      type = lib.types.str;
      default = "KH2FM Title Wallpaper.jpg";
    };
    enableSounds = lib.mkOption {
      type = lib.types.bool;
      default = true;
    };
  };

  config = lib.mkMerge [
    {
      home.packages = [ stageScript ] ++ lib.optional cfg.enableSounds soundPackage;
    }

    (lib.mkIf (cfg.openMonoDir != null) {
      xdg.dataFile."fonts/openmono".source = cfg.openMonoDir;
    })

    (lib.mkIf (cfg.sourceDir != null) (
      let
        pack = "${cfg.sourceDir}/Kingdom Hearts ReCollection";
      in
      {
        xdg.dataFile = lib.mkMerge [
          {
            "fonts/kingdom-hearts".source = "${pack}/Fonts";
            "backgrounds/kingdom-hearts/active.jpg".source = "${pack}/Wallpapers/${cfg.wallpaper}";
            "icons/kingdom-hearts".source = "${pack}/Minimal";
          }
          (lib.mkIf cfg.enableSounds {
            "sounds/kingdom-hearts/index.theme".text = soundTheme;
            "sounds/kingdom-hearts/stereo/service-login.wav".source = "${pack}/Sound Effects/Menu/Title Screen Start.wav";
            "sounds/kingdom-hearts/stereo/dialog-information.wav".source = "${pack}/Sound Effects/Menu/Information.wav";
            "sounds/kingdom-hearts/stereo/button-pressed.wav".source = "${pack}/Sound Effects/Menu/Menu Select.wav";
            "sounds/kingdom-hearts/stereo/window-attention.wav".source = "${pack}/Sound Effects/Menu/Menu Open.wav";
            "sounds/kingdom-hearts/stereo/bell-window-system.wav".source = "${pack}/Sound Effects/Menu/Menu Denied.wav";
            "sounds/kingdom-hearts/stereo/menu-move.wav".source = "${pack}/Sound Effects/Menu/Menu Move.wav";
          })
        ];
      }
    ))
  ];
}
