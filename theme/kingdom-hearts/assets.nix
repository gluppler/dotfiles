{ config, lib, pkgs, ... }:

let
  cfg = config.workstation.khAssets;
  soundTheme = ''
    [Sound Theme]
    Name=Kingdom Hearts
    Directories=stereo

    [stereo]
    OutputProfile=stereo
  '';
  sound = name: hash: pkgs.fetchurl {
    url = "https://raw.githubusercontent.com/Televo/kingdom-hearts-recollection/3a712e83ecbb95e871109a52396d3fda8e7cc67a/Sound%20Effects/User%20Interface/${lib.escapeURL name}.wav";
    inherit hash;
  };
  soundPackage = pkgs.runCommand "kh-sound-theme" { } ''
    dir=$out/share/sounds/kingdom-hearts
    mkdir -p "$dir/stereo"
    cp ${pkgs.writeText "index.theme" soundTheme} "$dir/index.theme"
    cp ${sound "Information" "sha256-uf74HYtj6iP/CQSi9SdXjOiIhlvNAfjAZpSRXbGe5CY="} "$dir/stereo/dialog-information.wav"
    cp ${sound "Menu Select" "sha256-yS1WZR29yPPoScUfgxglG5X8cf7Jg4244fRDvjeH64E="} "$dir/stereo/button-pressed.wav"
    cp ${sound "Menu Open" "sha256-5y0M32Q0xXSndPXrje5BAHlPlGzwEsgA1Hc8wJQIFUM="} "$dir/stereo/window-attention.wav"
    cp ${sound "Menu Denied" "sha256-D7Aoyb8RBOcaecou7c5S1tdH0Zaq6mL5kZt8O3TO5OM="} "$dir/stereo/bell-window-system.wav"
    cp ${sound "Menu Move" "sha256-qmp5b9bugebtbgsvmmZZ8BvbhEtMGnBQoui+W1AJZqg="} "$dir/stereo/menu-move.wav"
  '';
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
