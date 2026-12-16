{ config, khPalette, pkgs, ... }:

let
  emblem = pkgs.callPackage ../../theme/kingdom-hearts/workspace-emblem.nix { };
  pixels = 96;
  insetTop = 9;
  insetHeight = pixels + 12;
  dimensions = "${toString pixels}x${toString pixels}";
  modules = [
    "title"
    "separator"
    "os"
    "host"
    "kernel"
    "uptime"
    "shell"
    "wm"
    "memory"
  ];
  logo = pkgs.runCommand "fastfetch-recollection-emblem" {
    nativeBuildInputs = [ pkgs.imagemagick ];
  } ''
    mkdir "$out"
    magick ${emblem} -trim +repage -resize ${dimensions} -gravity center -background none \
      -extent ${dimensions} -write "sixel:$out/standard.sixel" \
      -gravity south -extent ${toString pixels}x${toString (pixels + insetTop)} \
      -gravity north -extent ${toString pixels}x${toString insetHeight} "sixel:$out/inset.sixel"
    test -s "$out/standard.sixel"
    test -s "$out/inset.sixel"
    test "$(cat "$out"/*.sixel | wc -c)" -le 16384
  '';
in
{
  programs.fastfetch = {
    enable = true;
    package = pkgs.symlinkJoin {
      name = "fastfetch-stock";
      paths = [ pkgs.fastfetch ];
      nativeBuildInputs = [ pkgs.stdenv.cc ];
      postBuild = ''
        $CC -std=c17 -Os -s -Wall -Wextra -Werror \
          '-DFASTFETCH="${pkgs.fastfetch}/bin/fastfetch"' \
          '-DTMUX_BIN="${config.programs.tmux.package}/bin/tmux"' \
          '-DEMBLEM="${emblem}"' -DEMBLEM_SIZE=${toString pixels} \
          '-DINSET="${logo}/inset.sixel"' -DINSET_TOP=${toString insetTop} -DINSET_HEIGHT=${toString insetHeight} \
          -DTEXT_ROWS=${toString (builtins.length modules)} \
          ${./terminal.c} -o fastfetch
        test "$(wc -c < fastfetch)" -le 65536
        mv -T fastfetch "$out/bin/fastfetch"
      '';
    };
    settings = {
      logo = {
        type = "raw";
        source = "${logo}/standard.sixel";
        width = 11;
        height = 5;
        padding = {
          top = 2;
          left = 2;
          right = 2;
        };
      };
      display.color.keys = khPalette.accentGold;
      display.color.title = khPalette.accentInfo;
      inherit modules;
    };
  };
}
