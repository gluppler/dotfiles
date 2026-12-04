# dotfiles

A reproducible NixOS daily driver designed around Kingdom Hearts interaction mechanics, with an offline engineering and hardware-hacking library.

**Current status:** Design-Before-Build Gate approved ([Decision 0018](docs/decisions.md#0018--compositor-selection-d18--niri-non-negotiable-4-pillar-acceptance-gate-and-design-before-build-gate-approval-accepted-by-owner-2026-12-04)). **Niri** is the approved primary compositor (MangoWM emergency fallback only; Hyprland permanently excluded). Phase 10b single-VM HVF QEMU acceptance for `vm-niri` passed and is integrated into `main`; ThinkPad T14 Gen 2 hardware discovery is recorded and owner alignment on `hosts/t14/default.nix` is next.

## Implemented Flake & Desktop Stack

- **Flake outputs (`flake.nix`):** `vm-niri`, `vm-mangowm`, `vm-niri-x86_64`, `vm-mangowm-x86_64`, `t14-niri`, and `t14-mangowm`.
- **Visuals & HUD (`theme/kingdom-hearts/palette.nix`, `modules/home/quickshell/`):** Dual Light/Dark Kingdom Hearts palette, `CommandMenu`, `HudGauges`, `PauseMenu`, and `$NIRI_SOCKET` compositor adapter.
- **Terminal & Shell (`modules/home/shell.nix`):** `foot` with `OpenMono Nerd Font` and `Symbols Nerd Font Mono`, `tmux` KH status bar, `nvim`, `yazi`, and LibreWolf privacy configuration.
- **System & Resource Efficiency (`modules/system/`):** MiB-scale RAM tuning (`zramSwap`, `vm.swappiness=10`, `kernel.nmi_watchdog=0`, `kernel.sysrq=176`) and multi-VPN switching (`modules/system/vpn.nix` / `vpn-switch`).

## Verified QEMU Acceptance (`vm-niri`)

- **Flake evaluation ([qemu-eval-report.md](docs/engineering/qemu-eval-report.md)):** `nix flake check --no-build` and all 6 NixOS system derivations evaluated cleanly (`RC=0`) in live HVF QEMU NixOS.
- **Live UEFI/Limine benchmark ([qemu-benchmark-report.md](docs/engineering/qemu-benchmark-report.md)):** `Linux 6.18.66` (`aarch64`), `niri validate` (`RC=0`), `0` failed systemd units, `4.4 GiB` closure, settled idle `360.75 MiB` (`<= 384 MiB`), core-active `375.01 MiB` (`<= 640 MiB`), `compositor` PSS `67.90 MiB`, `quickshell` PSS `76.03 MiB`, and `0.12%` idle CPU across 4 vCPUs.
- **Next milestone (ThinkPad T14 Gen 2):** NixOS minimal (`26.05`, `linuxPackages_latest` / `Linux 7.3.6`, `systemd-boot 260.5`) is already installed (`16 GB` RAM, unencrypted `1.8T` Btrfs `/` + `subvol=home` + `subvol=nix` with LUKS not activated, `16.9G` `swap`, `/boot/EFI` clean with only a stale FreeBSD NVRAM entry, Tiger Lake `i915`/`iwlwifi`/`e1000e`/`sof-audio-pci-intel-tgl`); see [t14-hardware-discovery.md](docs/engineering/t14-hardware-discovery.md) for owner alignment decisions before reconciling [hosts/t14/default.nix](hosts/t14/default.nix).

## Local Verification

```sh
python3 -m unittest discover -s tests
python3 tools/check_size.py --mode head
python3 tools/check_policy.py
```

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
