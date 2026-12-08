{ khPalette, ... }:

{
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
}
