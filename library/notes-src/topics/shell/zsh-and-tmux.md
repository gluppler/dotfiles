# Zsh, tmux & foot Workflows

Interactive Zsh settings belong in the Home Manager shell module (`modules/home/shell.nix`).

## tmux Vi-Mode Keybindings (`prefix = C-Space`)

| Binding | Action |
| --- | --- |
| `C-Space c` / `C-Space n` / `C-Space p` | New window / next / previous window |
| `C-Space %` / `C-Space "` | Split pane vertically / horizontally |
| `C-Space [` | Enter vi copy-mode (`v` select, `y` copy, `Esc` exit) |
| `C-Space d` | Detach session (`tmux attach` to resume) |

## foot Terminal

`foot` runs natively on Wayland with minimal MiB RSS. Launch TUI tools directly inside `foot` via `foot -e yazi` or `foot -e tmux`.
