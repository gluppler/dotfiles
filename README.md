# Kingdom Hearts · NixOS dotfiles

A keyboard-driven x86-64 desktop with [Niri](config/niri/),
[Quickshell](config/quickshell/) and Home Manager. The Command Menu launches
apps, the Pause Menu controls the system and the Journal opens in LibreWolf.

[Install](#install) · [Keyboard shortcuts](docs/guides/keyboard.md) ·
[Configuration](#configuration) · [Recovery](docs/guides/maintenance-and-recovery.md)

[![Yazi and Neovim side by side on the curved desktop](docs/images/workspace-x86.png)](docs/images/workspace-x86.png)

These 2560 × 1440 PNGs show earlier installed x86-64 builds.
[Capture notes](dev/README.md#niri-workspace-projection-comparison)

<details>
<summary>Sign-in, Yazi and the Pause Menu</summary>

[![Sign-in screen](docs/images/sign-in-x86.png)](docs/images/sign-in-x86.png)

[![Yazi with Re:Collection file and folder icons](docs/images/yazi-x86.png)](docs/images/yazi-x86.png)

[![Audio controls in the Pause Menu](docs/images/pause-x86.png)](docs/images/pause-x86.png)

</details>

## Install

Start with an installed x86-64 UEFI NixOS system. The
[installation guide](docs/guides/installation-and-provisioning.md#adopt-the-desktop-on-minimal-nixos)
covers a minimal system, including how to get Git and enable flakes.
With those tools available, create a separate configuration from the
[workstation template](templates/workstation/).

```sh
nix flake new ./workstation --template github:gluppler/dotfiles#workstation
cd workstation
cp /etc/nixos/hardware-configuration.nix .
```

In `flake.nix`, set `login` to your username and `systemStateVersion` to
your installed `system.stateVersion`. If you already use Home Manager,
keep your existing `home.stateVersion` as `homeStateVersion`. Preserve
any extra boot, storage and account settings your machine needs.

```sh
nix flake lock
nix build --no-link --no-update-lock-file .#nixosConfigurations.workstation.config.system.build.toplevel
```

This builds the desktop without activating it. Keep the machine flake
and its lock file. Review the [EFI, backup and test activation steps](docs/guides/installation-and-provisioning.md#adopt-the-desktop-on-minimal-nixos)
before switching. One rebuild applies the system and user configuration
together.

The repository’s `niri` and `nixos` aliases use the
[recorded ThinkPad disk layout](hosts/nixos/hardware.nix).
Use the [matching host instructions](docs/guides/installation-and-provisioning.md#apply-to-an-existing-nixos-installation)
only on that machine. For a new disk, start with the
[live USB guide](docs/guides/installation-and-provisioning.md#install-from-a-live-usb).

## Keyboard shortcuts

| Keys | Action |
| --- | --- |
| `Super+Space` | Open the Command Menu. Use arrows, `Enter` and `Esc`. |
| `Super+Esc` / `Super+F1` | Open Pause / show the Key Map. |
| `Super+Enter` | Start foot with Zsh. |
| `Super+Alt+2` / `Super+Alt+3` | Open Yazi / LibreWolf. |
| `Super+Alt+E` / `Super+Alt+T` | Open Neovim / attach to tmux. |
| `Super+J` | Search the offline Journal. |
| `Super+←` / `Super+→` | Move through tiled columns. |
| `Super+F` / `Super+Ctrl+F` | Fill the work area / enter fullscreen. |
| `Super+Alt+L` | Lock the local screen. |

The [keyboard guide](docs/guides/keyboard.md) covers window targeting,
Drive Forms, notifications, application shortcuts, sound, networking,
Bluetooth, Tailscale, screen sharing and session controls.

## Configuration

| Area | Files |
| --- | --- |
| Machine and system | [Host](hosts/nixos/) · [System modules](modules/system/) · [Flake](flake.nix) |
| Windows and displays | [Niri](config/niri/) · [Display scaling and docks](docs/guides/installation-and-provisioning.md#check-displays-clamshell-mode-and-peripherals) |
| Menus and dashboard | [Quickshell](config/quickshell/) · [Theme](theme/kingdom-hearts/) |
| Shell and terminal | [Zsh](config/zsh/) · [foot](config/foot/) · [tmux](config/tmux/) · [Fastfetch](config/fastfetch/) |
| Files and development | [Yazi](config/yazi/) · [Neovim](config/neovim/) · [Git](config/git/) · [SSH](config/ssh/) |
| Web and media | [LibreWolf](config/librewolf/) · [Journal](config/librewolf/journal/) · [mpv, imv and Zathura](config/media/) |

The default build fetches pinned [Re:Collection](https://github.com/Televo/kingdom-hearts-recollection)
artwork, fonts and icons. [Local customization](docs/guides/installation-and-provisioning.md#stage-local-theme-assets)
adds personal artwork and menu sounds.

[Development environments](docs/guides/development.md) · [Packages](pkgs/) ·
[Contributor checks](dev/) · [Offline library](library/index.html)
