{ khPalette, ... }:

{
  programs.fastfetch = {
    enable = true;
    settings = {
      display.color.keys = khPalette.accentGold;
      modules = [
        "title"
        "separator"
        "os"
        "kernel"
        "uptime"
        "shell"
        "wm"
        "memory"
      ];
    };
  };
}
