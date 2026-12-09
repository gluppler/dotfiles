{ lib, pkgs, khPalette, ... }:

let
  icons = builtins.fromJSON (builtins.readFile ../../../config/yazi/recollection-icons.json);
  iconStyle = icon: { text = icon.glyph; fg = khPalette.${icon.color}; };
in
{
  home.packages = [ (pkgs.callPackage ../../../pkgs/recollection-yazi-icons { }) ];

  programs.yazi = {
    enable = true;
    enableZshIntegration = true;
    shellWrapperName = "y";
    keymap.mgr.prepend_keymap = [
      { on = "<C-t>"; run = "tab_create --current"; desc = "Duplicate the current folder in a new tab"; }
      { on = "<C-w>"; run = "close"; desc = "Close the current tab"; }
      { on = "<C-PageUp>"; run = "tab_switch -1 --relative"; desc = "Previous tab"; }
      { on = "<C-PageDown>"; run = "tab_switch 1 --relative"; desc = "Next tab"; }
    ];
    theme.icon = {
      globs = [ ];
      dirs = [ ];
      files = [ ];
      exts = lib.concatMap (icon: map (name: iconStyle icon // { inherit name; }) icon.extensions)
        (builtins.attrValues icons);
      conds = [
        (iconStyle icons.folder // { "if" = "dir"; })
        (iconStyle icons.file // { "if" = "!dir"; })
      ];
    };
  };
}
