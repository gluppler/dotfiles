{ config, lib, pkgs, khPalette, ... }:

{
  programs.zsh = {
    enable = true;
    enableCompletion = true;
    autosuggestion.enable = true;
    syntaxHighlighting.enable = true;
    shellAliases = {
      ll = "ls -la";
      v = "nvim";
    };
  };

  programs.tmux = {
    enable = true;
    terminal = "tmux-256color";
    keyMode = "vi";
    escapeTime = 0;
    mouse = false;
    prefix = "C-Space";
  };

  programs.foot = {
    enable = true;
    settings = {
      main = {
        font = "${khPalette.fontMono}:size=11";
      };
      colors = {
        background = lib.removePrefix "#" khPalette.surface0;
        foreground = lib.removePrefix "#" khPalette.textPrimary;
      };
    };
  };

  programs.yazi = {
    enable = true;
    enableZshIntegration = true;
    shellWrapperName = "y";
  };

  programs.neovim = {
    enable = true;
    defaultEditor = true;
    viAlias = true;
    vimAlias = true;
    withRuby = false;
    withPython3 = false;
  };

  programs.librewolf = {
    enable = true;
    policies.SearchEngines = {
      Default = "DuckDuckGo";
    };
    settings = {
      "privacy.resistFingerprinting" = true;
    };
  };
}
