{ config, lib, pkgs, khPalette, ... }:

{
  fonts.fontconfig.enable = true;

  home.packages = with pkgs; [
    nerd-fonts.symbols-only
    inter
    libcanberra-gtk3
    keepassxc
    restic
    file-roller
    ripgrep
    fd
    jq
  ];

  programs.zsh = {
    enable = true;
    dotDir = "${config.xdg.configHome}/zsh";
    enableCompletion = true;
    autosuggestion.enable = true;
    syntaxHighlighting.enable = true;
    history = {
      size = 10000;
      save = 10000;
      path = "${config.xdg.dataHome}/zsh/history";
      share = true;
      ignoreDups = true;
      ignoreAllDups = true;
      ignoreSpace = true;
      expireDuplicatesFirst = true;
    };
    shellAliases = {
      ll = "ls -la";
      v = "nvim";
    };
    initContent = ''
      setopt NO_BEEP
      PROMPT='%F{yellow}%~%f %(?.%F{cyan}.%F{red})❯%f '
    '';
  };

  programs.fzf = {
    enable = true;
    enableZshIntegration = true;
  };

  programs.zoxide = {
    enable = true;
    enableZshIntegration = true;
  };

  programs.tmux = {
    enable = true;
    terminal = "tmux-256color";
    keyMode = "vi";
    escapeTime = 0;
    mouse = false;
    prefix = "C-Space";
    extraConfig = ''
      set -g history-limit 10000
      set -g base-index 1
      setw -g pane-base-index 1
      set -g renumber-windows on
      set -g bell-action none
      set -g status-style "bg=${khPalette.surface1},fg=${khPalette.textPrimary}"
      set -g pane-active-border-style "fg=${khPalette.accentGold}"
      set -g pane-border-style "fg=${khPalette.border}"
      set -g mode-style "bg=${khPalette.surface3},fg=${khPalette.textHighlight}"
      bind | split-window -h -c "#{pane_current_path}"
      bind - split-window -v -c "#{pane_current_path}"
      bind c new-window -c "#{pane_current_path}"
      bind h select-pane -L
      bind j select-pane -D
      bind k select-pane -U
      bind l select-pane -R
      bind -T copy-mode-vi v send -X begin-selection
      bind -T copy-mode-vi y send -X copy-pipe-and-cancel "wl-copy"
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
    initLua = ''
      vim.opt.number = true
      vim.opt.relativenumber = true
      vim.opt.termguicolors = true
      vim.opt.clipboard = "unnamedplus"
      vim.opt.expandtab = true
      vim.opt.shiftwidth = 2
      vim.opt.tabstop = 2
      vim.opt.ignorecase = true
      vim.opt.smartcase = true
      vim.opt.signcolumn = "yes"
      vim.opt.updatetime = 250
      vim.opt.scrolloff = 6
      vim.opt.visualbell = false
      vim.opt.errorbells = false
      local hi = vim.api.nvim_set_hl
      hi(0, "Normal", { fg = "${khPalette.textPrimary}", bg = "${khPalette.surface0}" })
      hi(0, "NormalFloat", { fg = "${khPalette.textPrimary}", bg = "${khPalette.surface1}" })
      hi(0, "FloatBorder", { fg = "${khPalette.accentGold}", bg = "${khPalette.surface1}" })
      hi(0, "CursorLine", { bg = "${khPalette.surface2}" })
      hi(0, "LineNr", { fg = "${khPalette.textMuted}" })
      hi(0, "CursorLineNr", { fg = "${khPalette.accentGold}", bold = true })
      hi(0, "StatusLine", { fg = "${khPalette.textPrimary}", bg = "${khPalette.surface1}" })
      hi(0, "Visual", { bg = "${khPalette.surface3}" })
      hi(0, "Search", { fg = "${khPalette.surface0}", bg = "${khPalette.accentGold}" })
      hi(0, "Comment", { fg = "${khPalette.textMuted}", italic = true })
      hi(0, "String", { fg = "${khPalette.gaugeHpEmerald}" })
      hi(0, "Keyword", { fg = "${khPalette.accentInfo}", bold = true })
      hi(0, "Function", { fg = "${khPalette.accentGold}" })
      hi(0, "Type", { fg = "${khPalette.textHighlight}" })
      hi(0, "DiagnosticError", { fg = "${khPalette.stateDanger}" })
      hi(0, "DiagnosticWarn", { fg = "${khPalette.accentGold}" })
      hi(0, "DiagnosticInfo", { fg = "${khPalette.accentInfo}" })
    '';
  };

  programs.git = {
    enable = true;
    settings = {
      init.defaultBranch = "main";
      pull.rebase = true;
      fetch.prune = true;
      diff.colorMoved = "default";
    };
  };

  programs.lazygit = {
    enable = true;
    settings.gui.theme = {
      activeBorderColor = [ khPalette.accentGold "bold" ];
      inactiveBorderColor = [ khPalette.border ];
      selectedLineBgColor = [ khPalette.surface2 ];
      defaultFgColor = [ khPalette.textPrimary ];
    };
  };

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

  programs.ssh = {
    enable = true;
    enableDefaultConfig = false;
    matchBlocks."*" = {
      identitiesOnly = true;
      forwardAgent = false;
      forwardX11 = false;
      serverAliveInterval = 60;
      serverAliveCountMax = 3;
      hashKnownHosts = true;
    };
  };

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
    config = {
      vo = "gpu-next";
      hwdec = "auto-safe";
    };
  };

  programs.imv = {
    enable = true;
    settings.options.background = lib.removePrefix "#" khPalette.surface0;
  };

  programs.btop = {
    enable = true;
    settings = {
      vim_keys = true;
      update_ms = 2000;
    };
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
