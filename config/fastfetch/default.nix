{ khPalette, pkgs, ... }:

let
  emblem = pkgs.callPackage ../../theme/kingdom-hearts/workspace-emblem.nix { };
  logoRows = 5;
  logo = pkgs.runCommand "fastfetch-recollection-emblem.sixel" {
    nativeBuildInputs = [ pkgs.imagemagick ];
  } ''
    magick ${emblem} -trim +repage -resize 96x96 -gravity center -background none -extent 96x96 "sixel:$out"
    test -s "$out"
    test "$(wc -c < "$out")" -le 16384
  '';
in
{
  programs.fastfetch = {
    enable = true;
    package = pkgs.symlinkJoin {
      name = "fastfetch-stock";
      paths = [ pkgs.fastfetch ];
      nativeBuildInputs = [ pkgs.makeWrapper ];
      postBuild = ''
        wrapProgram "$out/bin/fastfetch" --run '
          if [ ! -t 1 ]; then
            set -- --logo-type builtin --logo "" "$@"
          elif [ "$#" -eq 0 ] && [ -n "''${TMUX-}" ]; then
            set -- --logo-type chafa --logo ${emblem} --logo-width 14 --logo-height 7 --logo-padding-top 1
          fi'
      '';
    };
    settings = {
      logo = {
        type = "raw";
        source = toString logo;
        width = 11;
        height = logoRows;
        padding = {
          top = 2;
          left = 2;
          right = 2;
        };
      };
      display.color.keys = khPalette.accentGold;
      display.color.title = khPalette.accentInfo;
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
    };
  };
}
