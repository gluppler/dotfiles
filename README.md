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

The included host profile is for an Intel ThinkPad T14 Gen 2. Review the
[host and boot settings](hosts/nixos/default.nix) and
[disk and hardware settings](hosts/nixos/hardware.nix) before applying
the profile or adapting it to your machine.

On x86-64 NixOS with flakes enabled, build the pinned profile from the checkout.

```sh
nix build --no-link --no-write-lock-file .#nixosConfigurations.niri.config.system.build.toplevel
```

Test the profile before making it the boot default.

```sh
sudo nixos-rebuild test --flake .#niri
```

Sign in to Niri in the greeter or run `niri-session` from a text login.
Check the desktop, screen lock and unlock, audio, and the network connections
you use. Check Bluetooth pairing if you use a Bluetooth device.
When the checks pass, make the profile the boot default.

```sh
sudo nixos-rebuild switch --flake .#niri
```

The [installation guide](docs/guides/installation-and-provisioning.md) covers
fresh installs from live media and rollback. The [local theme instructions](docs/guides/installation-and-provisioning.md#stage-local-theme-assets)
show how to add assets from your copy of Televo's Kingdom Hearts Re:Collection.

## Keyboard shortcuts

| Keys | Action |
| --- | --- |
| `Super+Space` | Open the Command Menu. |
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
