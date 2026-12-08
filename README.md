# dotfiles

A declarative NixOS workstation with a keyboard-driven Kingdom Hearts desktop.
The flake pins NixOS, Home Manager, and Quickshell. Niri manages windows and
workspaces. The primary hardware target is the Intel ThinkPad T14 Gen 2.

## Desktop

| Preview | What it shows |
| --- | --- |
| [Startup and sign-in](docs/mockups/system-a-title.html) | The light title-screen design for startup and login. |
| [Desktop and Pause Menu](docs/mockups/system-b-desktop.html) | The dark workstation design with the Command Menu, HUD, Pause Menu, and application layouts. |

These are interactive design previews. See the
[visual specification](docs/proposal/kingdom-hearts-visual-design.md) for the
1440p layout and the [session validation report](docs/engineering/phase-11-session-validation.md)
for behavior observed in the VM.

The running shell uses the Command Menu to launch applications, the Pause Menu
for session controls, and Quickshell panels for status, notifications, and
contextual actions. Home Manager configures foot, Zsh, tmux, Yazi, Neovim, and
LibreWolf. The full visual and hardware acceptance work is tracked in
[project progress](docs/PROGRESS.md).

## Install

Start from a local checkout with its original `flake.lock`. Use a Linux
builder with Nix and flakes enabled.

| Flake target | Use |
| --- | --- |
| `niri`, also available as `nixos` | x86-64 ThinkPad T14 Gen 2 configuration. Review the host's account, storage, and boot settings before use. |
| `vm-niri` | AArch64 Linux test guest. |
| `vm-niri-x86_64` | x86-64 Linux test guest. |

Evaluate the flake and build the ThinkPad system on an x86-64 Linux builder
before activation.

```sh
nix flake check --no-build --no-write-lock-file
nix build --no-link --no-write-lock-file .#nixosConfigurations.niri.config.system.build.toplevel
```

For an existing NixOS installation, follow the [host preflight and activation
steps](docs/guides/installation-and-provisioning.md#apply-to-an-existing-nixos-installation).
They cover a temporary test generation before changing the boot default.
For a fresh install, use the [live USB procedure](docs/guides/installation-and-provisioning.md#install-from-a-live-usb)
with a matching, mounted filesystem layout. The [recovery
instructions](docs/guides/installation-and-provisioning.md#first-login-and-recovery)
cover the first login and rollback.

Sign in to Niri in the greeter. From a text login, run `niri-session`.
The flake builds with fallback assets. After the first login, use the
[local asset procedure](docs/guides/installation-and-provisioning.md#stage-local-theme-assets)
to add your copy of Televo's Kingdom Hearts Re:Collection.

## Keyboard controls

| Input | Action |
| --- | --- |
| `Super+Space` or `Super+D` | Toggle the Command Menu. |
| `Super+Escape` | Open the Pause Menu and its key map. |
| `Super+N` or `Super+Shift+N` | Open notifications or toggle notification sounds. |
| `Super+R` or `Super+Shift+R` | Run or dismiss the current Situation Command. |
| `Super+T` or `Super+Shift+F` | Cycle the Lock-On target or Drive Form. |
| `Super+W` | Toggle the Niri overview. |
| `Print`, `Ctrl+Print`, or `Alt+Print` | Select a region, capture the current output, or capture the focused window. |
| `Super+Print` | Select and save a region with slurp and grim. |
| Audio and brightness keys | Control the default audio devices and the local backlight. |

Use `wl-copy` and `wl-paste` from the terminal. The session locks after five
minutes of inactivity and unlocks with the NixOS login password.

## Repository layout

- [hosts/](hosts/) contains the ThinkPad and VM configurations.
- [modules/system/](modules/system/) contains system services and boot settings.
- [modules/home/](modules/home/) contains the desktop and application configuration.
- [theme/](theme/) contains the shared Kingdom Hearts palette.
- [library/](library/README.md) contains the offline engineering references.

Run the local project tests and configuration gates from the checkout.

```sh
python3 -B -m unittest discover -s tests
python3 -B tools/check_size.py --mode head
python3 -B tools/check_policy.py
```

See the [architecture](docs/proposal/architecture-proposal.md),
[maintenance guide](docs/guides/maintenance-and-recovery.md),
[engineering constitution](docs/CONSTITUTION.md), and
[decision record](docs/decisions.md) for project details.
