# dotfiles

NixOS dotfiles for a Kingdom Hearts desktop with Niri, Quickshell, and Home Manager.
The desktop pairs a light startup theme with a dark, keyboard-driven workspace.

## Desktop previews

![Curved desktop with the terminal and Neovim](docs/images/curved-desktop.jpg)

### Yazi file manager

[![Yazi design preview with Televo’s Re:Collection file and folder icons](docs/images/yazi-icons.png)](docs/images/curved-file-manager.png)

### Sign-in

![Japanese Kingdom Hearts sign-in screen from the installed x86-64 build](docs/images/sign-in-x86.png)

[Startup and sign-in design preview](docs/mockups/system-a-title.html) ·
[Curved desktop and Pause Menu design preview](docs/mockups/system-b-desktop.html)

Open applications from the Command Menu, switch windows with Niri, and use
the Pause Menu for session controls. The workspace includes foot, Zsh, tmux,
Yazi, Neovim, and LibreWolf.

## Install

Use an x86-64 NixOS installation with flakes enabled. The included ThinkPad
profile expects the disk layout in [hosts/nixos/hardware.nix](hosts/nixos/hardware.nix).
Set [your login](docs/guides/installation-and-provisioning.md#choose-your-login)
once if your account differs from the profile default, then run from the checkout.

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
| `Super+Alt+Space` | Show or hide the shortcut strip on the focused display. |
| `Super+Alt+E` / `Super+Alt+T` | Open Neovim or attach to the workstation tmux session. |
| `Super+Alt+A` | List audio devices and streams. |
| `Super+Alt+-` / `Super+Alt+=` | Lower or raise output volume by 5%. The media keys also work. |
| `Super+Alt+M` | Mute or unmute the microphone. |
| `Super+Alt+B` / `Super+Alt+W` | Open the Bluetooth or Wi-Fi console. |
| `Super+Alt+V` | Open the VPN menu. |
| `Super+Alt+L` | Lock the session. |
| `Super+Alt+U` | Show an attached live USB and confirm an immediate one-time boot. |
| `Super+←` / `Super+→` | Focus the column to the left or right. |
| `Super+↑` / `Super+↓` | Focus a stacked window, or travel to the next workspace at the edge. |
| `Super+Ctrl+↑` / `Super+Ctrl+↓` | Focus the workspace above or below. |
| `Super+1` through `Super+9` | Focus a numbered workspace. |
| `Super+Escape` | Open the Pause Menu and its key map. |
| `Super+S` | Open Save Point to see the running NixOS revision and the latest configured backup. |
| `Super+N` | Open notifications. |
| `Super+T` | Lock onto the focused window or release the current target. |
| `Super+]` / `Super+[` | Lock onto and focus the next or previous window. |
| `Super+Alt+I` | Refresh the workspace status rail. |
| `Super+Alt+←` / `Super+Alt+→` | Focus the adjacent monitor. |
| `Super+W` | Open the Niri overview. |
| `Print` | Select a region to capture. |
| `Super+Print` | Select and save a region. |

### Inside applications

| App | Keys |
| --- | --- |
| Neovim | In Normal mode, press `Space` then `w` to save, `q` to close the split, `e` to browse files, or `f` to open a path with `Tab` completion. Use `b` for the buffer list, `n`/`p` to switch buffers, and `x` to close the buffer. |
| Neovim | After `Space`, use `s`/`v` to split, `h/j/k/l` to focus a split, `g` to enter a grep pattern, `c` for the quickfix list, `[`/`]` for the previous or next result, and `d` for diagnostic details. |
| Yazi | `h/j/k/l` browse, `Space` selects, and `F1` opens the full key map. |
| Yazi tabs | `Ctrl+t` duplicates the current folder in a new tab. `Ctrl+w` closes the current tab. `Ctrl+PageUp` and `Ctrl+PageDown` switch tabs. |
| LibreWolf | `Ctrl+l` focuses the address bar, `Ctrl+t` opens a tab, `Ctrl+Tab` changes tabs, and `Ctrl+f` searches the page. Use `Tab` and `Shift+Tab` to move around the page. |
| tmux | Press `Ctrl+Space` first. Use `c` for a new window, `n`/`p` to switch windows, and `w`/`s` to choose a window or session. `Alt+h`/`Alt+l` reorder the current window. |
| tmux | After `Ctrl+Space`, use `\|`/`-` to split, `h/j/k/l` to move, `H/J/K/L` to resize, and `z` to zoom a pane. `[` enters copy mode, where `v` selects and `y` copies to the Wayland clipboard. Prefix then `]` pastes the tmux buffer, and prefix then `d` detaches. |

In the Bluetooth console, use `help` to list commands. Use `scan on`,
`pair ADDRESS`, and `connect ADDRESS` to set up a device. In the Wi-Fi
console, use `device list`, `station DEVICE scan`, and
`station DEVICE get-networks`. Use `station DEVICE connect NETWORK`
and enter the passphrase when prompted.

Tailscale is the default in the VPN menu. Choose **接続** to connect and
follow the Tailscale sign-in prompt on first use. The VPN starts on demand.
Choose **切断** to disconnect.

## Where to change your setup

| Change | File or directory |
| --- | --- |
| ThinkPad hardware, boot, and system settings | [hosts/nixos/](hosts/nixos/) and [modules/system/](modules/system/) |
| Niri bindings and window rules | [modules/home/compositor/niri/](modules/home/compositor/niri/) |
| Command Menu, Pause Menu, and HUD | [config/quickshell/](config/quickshell/) |
| Terminal, shell, editor, and applications | [modules/home/apps/](modules/home/apps/) |
| Colors and application theming | [theme/kingdom-hearts/](theme/kingdom-hearts/) and [modules/home/kh-theme.nix](modules/home/kh-theme.nix) |

The packages in [pkgs/](pkgs/) build the project’s fonts, icons and
other desktop components. [flake.lock](flake.lock) pins the system and
Home Manager dependencies.

[Development environments](docs/guides/development.md) · [Contributor checks](dev/) · [Offline reference library](library/index.html)
