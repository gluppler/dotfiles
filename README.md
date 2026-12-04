# dotfiles

A reproducible NixOS daily driver designed around Kingdom Hearts interaction mechanics, with an offline engineering and hardware-hacking library.

**Current status:** Design-Before-Build Gate approved ([Decision 0018](docs/decisions.md#0018--compositor-selection-d18--niri-non-negotiable-4-pillar-acceptance-gate-and-design-before-build-gate-approval-accepted-by-owner-2026-12-04)). **Niri** is the sole active compositor (MangoWM retired per owner 2026-12-05; Hyprland permanently excluded). Phase 10b single-VM HVF QEMU acceptance for `vm-niri` passed and is integrated into `main`; [hosts/nixos/default.nix](hosts/nixos/default.nix) (`niri` / `nixos` targets, Limine, LUKS2 deferred) is reconciled with the ThinkPad T14 Gen 2 hardware.

## Implemented Flake & Desktop Stack

- **Flake outputs (`flake.nix`):** `niri` (default `nixos`), `vm-niri`, and `vm-niri-x86_64`.
- **Visuals & HUD (`theme/kingdom-hearts/palette.nix`, `modules/home/quickshell/`):** Dual Light/Dark Kingdom Hearts palette, `CommandMenu`, `HudGauges`, `PauseMenu`, and `$NIRI_SOCKET` compositor adapter.
- **Terminal & Shell (`modules/home/shell.nix`):** `foot` with `OpenMono Nerd Font` and `Symbols Nerd Font Mono`, `tmux` KH status bar, `nvim`, `yazi`, and LibreWolf privacy configuration.
- **System & Resource Efficiency (`modules/system/`):** MiB-scale RAM tuning (`zramSwap`, `vm.swappiness=10`, `kernel.nmi_watchdog=0`, `kernel.sysrq=176`) and multi-VPN switching (`modules/system/vpn.nix` / `vpn-switch`).

## Verified QEMU Acceptance (`vm-niri`)

- **Flake evaluation ([qemu-eval-report.md](docs/engineering/qemu-eval-report.md)):** `nix flake check --no-build` and all active Niri NixOS system derivations (`niri`, `nixos`, `vm-niri`, `vm-niri-x86_64`) evaluated cleanly (`RC=0`) in live HVF QEMU NixOS.
- **Live UEFI/Limine benchmark ([qemu-benchmark-report.md](docs/engineering/qemu-benchmark-report.md)):** `Linux 6.18.66` (`aarch64`), `niri validate` (`RC=0`), `0` failed systemd units, `4.4 GiB` closure, settled idle `360.75 MiB` (`<= 384 MiB`), core-active `375.01 MiB` (`<= 640 MiB`), `compositor` PSS `67.90 MiB`, `quickshell` PSS `76.03 MiB`, and `0.12%` idle CPU across 4 vCPUs.
- **Next milestone (Bare-metal Niri deployment):** [hosts/nixos/default.nix](hosts/nixos/default.nix) is reconciled for the installed NixOS minimal system (`26.05`, `linuxPackages_latest`, `16 GB` RAM, unencrypted `1.8T` Btrfs `/` + `subvol=home` + `subvol=nix` with LUKS2 deferred, `16.9G` `swap`, Limine, `/boot/EFI` and UEFI NVRAM clean of FreeBSD after `Boot0000` removal, Tiger Lake `i915`/`iwlwifi`/`e1000e`/`sof-audio-pci-intel-tgl`/`sdhci-pci`); see [t14-hardware-discovery.md](docs/engineering/t14-hardware-discovery.md) for bare-metal deployment readiness.

## Local Verification

```sh
python3 -m unittest discover -s tests
python3 tools/check_size.py --mode head
python3 tools/check_policy.py
```

## Desktop controls

| Input | Action |
| --- | --- |
| `Super+Escape` | Open the Pause Menu. Choose **Lock** or **Suspend**. |
| `Super+N` | Open pending notifications. Use the arrow keys to browse, Delete to dismiss, and Escape to close. |
| Volume up, volume down, speaker mute, microphone mute | Control the default PipeWire audio devices. |
| Brightness up and down | Adjust the local backlight. |
| `Print` | Open Niri's screenshot selection. |
| `Ctrl+Print` | Capture the current output. |
| `Alt+Print` | Capture the focused window. |
| `Super+Print` | Select a region with `slurp` and save it with `grim`. |

Use `wl-copy` and `wl-paste` from the terminal. Niri starts
`xwayland-satellite` when the first X11 client connects.

Start the desktop with `niri-session` from a text login. The session locks
after five minutes of inactivity. Use your login password to unlock it.

## Documentation & Library

- [Constitution](docs/CONSTITUTION.md): sole authoritative engineering constitution
- [Charter](docs/CHARTER.md): historical requirements and owner amendments A1–A15
- [Decisions](docs/decisions.md): architectural and policy decisions (`0001`–`0018`)
- [Progress](docs/PROGRESS.md): current state and next executable actions
- [Architecture proposal](docs/proposal/architecture-proposal.md) and [Kingdom Hearts visual design](docs/proposal/kingdom-hearts-visual-design.md)
- [Engineering standards](docs/engineering/sizecoding.md), [model routing](docs/engineering/model-routing.md), and [agent evaluation](docs/engineering/agent-evaluation.md)
- Technical guides: [installation & provisioning](docs/guides/installation-and-provisioning.md), [development & optimization](docs/guides/development-and-optimization.md), [maintenance & recovery](docs/guides/maintenance-and-recovery.md)
- [Historical audit](docs/audit/historical-audit.md)
- [Offline library](library/README.md)
