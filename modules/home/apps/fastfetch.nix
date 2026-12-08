{ khPalette, pkgs, ... }:

{
  programs.fastfetch = {
    enable = true;
    settings = {
      logo = {
        type = "sixel";
        source = toString (pkgs.callPackage ../../../theme/kingdom-hearts/workspace-emblem.nix { });
        width = 12;
        padding.right = 2;
      };
      display.color.keys = khPalette.accentGold;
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
