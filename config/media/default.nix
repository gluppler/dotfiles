{ lib, pkgs, khPalette, ... }:

{
  programs.zathura = {
    enable = true;
    options = {
      default-bg = khPalette.surface0;
      default-fg = khPalette.textPrimary;
      statusbar-bg = khPalette.surface1;
      statusbar-fg = khPalette.textPrimary;
      inputbar-bg = khPalette.surface1;
      inputbar-fg = khPalette.textHighlight;
      highlight-color = khPalette.accentGold;
      recolor = true;
      recolor-lightcolor = khPalette.surface0;
      recolor-darkcolor = khPalette.textPrimary;
    };
  };

  programs.mpv = {
    enable = true;
    scripts = [ pkgs.mpvScripts.mpris ];
    config = {
      vo = "gpu-next";
      hwdec = "auto-safe";
    };
  };

  programs.imv = {
    enable = true;
    settings.options.background = lib.removePrefix "#" khPalette.surface0;
  };
}
