{ lib, pkgs, khPalette, ... }:

let
  icons = builtins.fromJSON (builtins.readFile ./recollection-icons.json);
  iconStyle = icon: { text = icon.glyph; fg = khPalette.${icon.color}; };
in
{
  home.packages = [ (pkgs.callPackage ../../pkgs/recollection-yazi-icons { }) ];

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
    theme.filetype.rules = [
      { mime = "**/image/*"; fg = "yellow"; }
      { mime = "**/{audio,video}/*"; fg = "magenta"; }
      { mime = "**/application/{zip,rar,7z*,tar,gzip,xz,zstd,bzip*,lzma,compress,archive,cpio,arj,xar,ms-cab*}"; fg = "red"; }
      { mime = "**/application/{pdf,doc,rtf}"; fg = "cyan"; }
      { mime = "vfs/{absent,stale}"; fg = "gray"; }
      { url = "*"; is = "orphan"; bg = "red"; }
      { url = "*"; is = "exec"; fg = "green"; }
      { url = "*"; is = "dummy"; bg = "red"; }
      { url = "*/"; is = "dummy"; bg = "red"; }
      { url = "*/"; fg = "blue"; bold = true; }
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
