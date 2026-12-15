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
      set -g status-justify left
      set -g status-left-length 32
      set -g status-right-length 64
      set -g status-left "#[bg=${khPalette.accentGold}]#[fg=${khPalette.surface0}]#[bold] ◆ #S #[default] "
      set -g window-status-separator ""
      set -g window-status-format "#[fg=${khPalette.textMuted}]  #I #W  "
      set -g window-status-current-format "#[bg=${khPalette.surface3}]#[fg=${khPalette.textHighlight}]#[bold] ▶ #I #W #[default]"
      set -g window-status-activity-style "fg=${khPalette.accentInfo}"
      set -g window-status-bell-style "fg=${khPalette.stateDanger}"
      set -g status-right "#{?client_prefix,#[fg=${khPalette.accentInfo}]#[bold]▲ PREFIX #[default]  ,}#[fg=${khPalette.textMuted}]%H:%M  %d %b #[bg=${khPalette.border}]#[fg=${khPalette.textPrimary}] #h "
      set -g message-style "bg=${khPalette.surface2},fg=${khPalette.accentGold}"
      set -g message-command-style "bg=${khPalette.surface2},fg=${khPalette.accentInfo}"
      setw -g clock-mode-colour "${khPalette.accentGold}"
      set -g display-panes-active-colour "${khPalette.accentGold}"
      set -g display-panes-colour "${khPalette.textMuted}"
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
