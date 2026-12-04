{ config, lib, pkgs, khPalette, ... }:

{
  fonts.fontconfig.enable = true;

  home.packages = [
    pkgs.nerd-fonts.symbols-only
  ];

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
    extraConfig = ''
      set -g status-style "bg=${khPalette.surface1},fg=${khPalette.textPrimary}"
      set -g pane-active-border-style "fg=${khPalette.accentGold}"
      set -g pane-border-style "fg=${khPalette.border}"
      set -g mode-style "bg=${khPalette.surface3},fg=${khPalette.textHighlight}"
    '';
  };

  programs.foot = {
    enable = true;
    settings = {
      main = {
        font = "${khPalette.fontMono}:size=11, ${khPalette.fontMonoFallback}:size=11";
      };
      bell = {
        urgent = "no";
        notify = "no";
      };
      colors = {
        background = lib.removePrefix "#" khPalette.surface0;
        foreground = lib.removePrefix "#" khPalette.textPrimary;
        regular0 = lib.removePrefix "#" khPalette.ansiBlack;
        regular1 = lib.removePrefix "#" khPalette.stateDanger;
        regular2 = lib.removePrefix "#" khPalette.gaugeHpEmerald;
        regular3 = lib.removePrefix "#" khPalette.accentGold;
        regular4 = lib.removePrefix "#" khPalette.gaugeMpCobalt;
        regular5 = lib.removePrefix "#" khPalette.accentMutedGold;
        regular6 = lib.removePrefix "#" khPalette.accentInfo;
        regular7 = lib.removePrefix "#" khPalette.textPrimary;
        bright0 = lib.removePrefix "#" khPalette.ansiBrightBlack;
        bright3 = lib.removePrefix "#" khPalette.textHighlight;
        bright6 = lib.removePrefix "#" khPalette.gaugeDriveCyan;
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
      "privacy.clearOnShutdown.offlineApps" = false;
      "privacy.clearOnShutdown_v2.cookiesAndStorage" = false;
    };
  };
}
