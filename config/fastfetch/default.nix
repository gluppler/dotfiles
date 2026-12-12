{ khPalette, pkgs, ... }:

let
  emblem = pkgs.callPackage ../../theme/kingdom-hearts/workspace-emblem.nix { };
  logo = pkgs.runCommand "fastfetch-recollection-emblem.sixel" {
    nativeBuildInputs = [ pkgs.imagemagick ];
  } ''
    magick ${emblem} -trim +repage -resize 96x96 -background none "sixel:$out"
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
        wrapProgram "$out/bin/fastfetch" --run \
          'if [ ! -t 1 ]; then set -- --logo-type builtin --logo "" "$@"; fi'
      '';
    };
    settings = {
      logo = {
        type = "raw";
        source = toString logo;
        width = 12;
        height = 6;
        padding.right = 2;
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
