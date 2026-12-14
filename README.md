# Kingdom Hearts · NixOS dotfiles

A keyboard-driven x86-64 desktop with [Niri](config/niri/),
[Quickshell](config/quickshell/) and Home Manager. The Command Menu launches
apps, the Pause Menu controls the system and the Journal opens in LibreWolf.

[Install](#install) · [Keyboard shortcuts](docs/guides/keyboard.md) ·
[Configuration](#configuration) · [Recovery](docs/guides/maintenance-and-recovery.md)

[![Yazi and Neovim tiled beside the system dashboard](docs/images/workspace-x86.png)](docs/images/workspace-x86.png)

Click any screenshot for the full 2560 × 1440 PNG. [Capture details](dev/README.md#desktop-captures)

<details>
<summary>Fastfetch</summary>

Run `fastfetch` in Foot. The hardware and memory readings describe the capture system.

[![Fastfetch in Foot with the Re:Collection emblem](docs/images/fastfetch-x86.png)](docs/images/fastfetch-x86.png)

</details>

<details>
<summary>Sign-in, boot splash, idle desktop and lock screen</summary>

**Sign-in**

[![Japanese sign-in screen with the password field selected](docs/images/sign-in-x86.png)](docs/images/sign-in-x86.png)

**Boot splash**

[![Plymouth boot artwork and progress bar](docs/images/splash-x86.png)](docs/images/splash-x86.png)

**Idle desktop**

[![Desktop with floating workspace, clock and status islands beside the system dashboard](docs/images/idle-x86.png)](docs/images/idle-x86.png)

**Lock screen**

[![Lock screen with Re:coded heart crest, Keyblade lock badge and live clock ring over the wallpaper](docs/images/lock-x86.png)](docs/images/lock-x86.png)

</details>

<details>
<summary>Yazi, Command Menu and Pause Menu</summary>

**Yazi · `Super+Alt+2`**

[![Yazi showing Re:Collection icons and a source preview](docs/images/yazi-x86.png)](docs/images/yazi-x86.png)

**Command Menu · `Super+Space`**

[![Command Menu open over the tiled workspace](docs/images/command-menu-x86.png)](docs/images/command-menu-x86.png)

**Pause Menu · `Super+Escape`**

[![Pause Menu with the keyboard guide selected](docs/images/pause-x86.png)](docs/images/pause-x86.png)

</details>

<details>
<summary>LibreWolf, Journal and web search</summary>

**Journal · `Super+J`**

[![The offline Journal open in LibreWolf](docs/images/librewolf-x86.png)](docs/images/librewolf-x86.png)

**Web search · `Ctrl+L` in LibreWolf**

[![LibreWolf offering a DuckDuckGo No-AI search from the address bar](docs/images/web-search-x86.png)](docs/images/web-search-x86.png)

</details>

<details>
<summary>Floating islands and optional Destiny Islands artwork</summary>

The top bar renders floating workspace, clock and status islands above tiled windows.
The two `imv` windows show optional [Re:Collection](https://github.com/Televo/kingdom-hearts-recollection) artwork by Televo (Detailed Destiny Islands emblem and Minimal Paopu Fruit) staged locally.
The source artwork files are not in this repository; see [Stage local theme assets](docs/guides/installation-and-provisioning.md#stage-local-theme-assets).

[![Live floating workspace, clock and status islands above optional Detailed Destiny Islands and Minimal Paopu Fruit artwork in imv](docs/images/islands-x86.png)](docs/images/islands-x86.png)

</details>

<details>
<summary>World switcher and arrival banner</summary>

Press `Super+Shift+W` or click `世界` on the top-left island to open the interactive world switcher (`世界選択`), showing each active workspace, its world label and open windows.
Switching workspaces also displays a brief non-blocking arrival banner below the floating islands.

[![Interactive world switcher popup below the floating islands showing active worlds and open windows](docs/images/world-travel-x86.png)](docs/images/world-travel-x86.png)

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
