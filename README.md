# dotfiles

NixOS dotfiles for a Kingdom Hearts desktop with Niri, Quickshell, and Home Manager.
The desktop pairs a light startup theme with a dark, keyboard-driven workspace.

## Desktop design preview

![Curved desktop with the terminal and Neovim](docs/images/curved-desktop.jpg)

### Yazi file manager

[![Re:Collection icons next to files and folders in Yazi](docs/images/yazi-icons.png)](docs/images/curved-file-manager.png)

The previews show the intended 1440p desktop with Televo’s Kingdom Hearts Re:Collection art.

[Startup and sign-in design preview](docs/mockups/system-a-title.html) ·
[Curved desktop and Pause Menu design preview](docs/mockups/system-b-desktop.html)

Open applications from the Command Menu, switch windows with Niri, and use
the Pause Menu for session controls. The workspace includes foot, Zsh, tmux,
Yazi, Neovim, and LibreWolf.

## Install

On the configured x86-64 ThinkPad running NixOS, run this from the checkout
with flakes enabled. The stock profile uses the `gluppler` login.

```sh
sudo nixos-rebuild switch --flake .#niri
```

The pinned flake builds and applies NixOS, the desktop applications, and
the Home Manager profile together. Sign in to Niri in the greeter.

See the [installation guide](docs/guides/installation-and-provisioning.md)
for a fresh disk, a different account or machine, or a test activation
before switching. For personal theme assets, see
[local theme customization](docs/guides/installation-and-provisioning.md#stage-local-theme-assets).

## Keyboard shortcuts

| Keys | Action |
| --- | --- |
| `Super+Space` | Open the Command Menu. In Quickshell, select with `↑`/`↓` or `j`/`k`, confirm with `Enter` or `l`, and cancel with `Escape` or `h`. |
| `Super+Enter` or `Super+Alt+1` | Open Foot. |
| `Super+Alt+2` / `Super+Alt+3` | Open Yazi / LibreWolf. |
| `Super+Alt+4` | Mute or unmute audio. |
| `Super+Alt+E` | Open Neovim in Foot. |
| `Super+Alt+L` | Lock the session. |
| `Super+←` / `Super+→` | Focus the column to the left or right. |
| `Super+↑` / `Super+↓` | Focus a stacked window, or travel to the next workspace at the edge. |
| `Super+Ctrl+↑` / `Super+Ctrl+↓` | Focus the workspace above or below. |
| `Super+1` through `Super+9` | Focus a numbered workspace. |
| `Super+Escape` | Open the Pause Menu and its key map. |
| `Super+N` | Open notifications. |
| `Super+W` | Open the Niri overview. |
| `Print` | Select a region to capture. |
| `Super+Print` | Select and save a region. |

## Configuration

| Change | File or directory |
| --- | --- |
| ThinkPad hardware, boot, and system settings | [hosts/nixos/](hosts/nixos/) and [modules/system/](modules/system/) |
| Niri bindings and window rules | [modules/home/compositor/niri/](modules/home/compositor/niri/) |
| Command Menu, Pause Menu, and HUD | [config/quickshell/](config/quickshell/) |
| Terminal, shell, editor, and applications | [modules/home/apps/](modules/home/apps/) |
| Colors and application theming | [theme/kingdom-hearts/](theme/kingdom-hearts/) and [modules/home/kh-theme.nix](modules/home/kh-theme.nix) |
