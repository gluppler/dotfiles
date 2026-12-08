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
