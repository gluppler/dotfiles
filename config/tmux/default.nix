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
      set -as terminal-features "foot*:sixel"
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
      bind -r H resize-pane -L 5
      bind -r J resize-pane -D 5
      bind -r K resize-pane -U 5
      bind -r L resize-pane -R 5
      bind M-h run-shell -C "swap-window -d -s '#{session_id}:#{window_index}' -t '#{session_id}:-1'"
      bind M-l run-shell -C "swap-window -d -s '#{session_id}:#{window_index}' -t '#{session_id}:+1'"
      bind -T copy-mode-vi v send -X begin-selection
      bind -T copy-mode-vi y send -X copy-pipe-and-cancel "wl-copy"
    '';
  };
}
