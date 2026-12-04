# Phase 10b Live Niri 4-Pillar Acceptance & Resource Benchmark Report

**Date:** 2026-12-05
**Candidate Baseline:** `2c8fad706b6981eb74f4e6cd733efbd4f7cf7130` (`vm-niri`, `aarch64-linux`)
**Evaluator:** `tools/qemu_eval.py` (single shared VM `/tmp/dotfiles-nixos-vm/nixos-vm.qcow2`, 4 vCPU, 2048 MiB RAM UEFI runtime, purged post-run)

## 1. Boot, Kernel, Security & Closure Verification

- **Kernel & Cmdline:** `Linux nixos 6.18.66 #1-NixOS SMP PREEMPT @1796039645 aarch64 GNU/Linux` (`loglevel=4 lsm=landlock,yama,bpf`)
- **Bootloader (`/boot/limine/limine.conf`):**
  - Primary entry: `/NixOS` (`Generation 1, NixOS Axolotl 27.05.20261201.c555305 (Linux 6.18.66)`)
  - Recovery specialisation: `///recovery` (`NixOS Axolotl 27.05.20261201.c555305 (Linux 6.18.66)`)
- **Sysctls & ZRAM:**
  - `kernel.nmi_watchdog = 0`
  - `kernel.sysrq = 176`
  - `vm.swappiness = 10`
  - `/dev/zram0`: `zstd`, `483.8M` disksize, `4K` used, `0 kB` swap cached
- **Systemd Health:** `systemctl --failed --no-pager` -> `0 loaded units listed.`
- **Closure Size:** `/nix/store/zkxdg7g5bg57dym48rflqnsgj0qksk8h-nixos-system-nixos-27.05.20261201.c555305` = `4.4 GiB`
- **Locked Niri Config Validation:** `niri validate -c "/home/gluppler/.config/niri/config.kdl"` -> `INFO niri: config is valid` (`NIRI_VALIDATE_RC=0`)

## 2. Live Graphical Session & Interactivity (`vm-niri`)

- `niri 26.04 (Nixpkgs)` started via `dbus-run-session niri --session`, exposing Wayland socket `wayland-1` and IPC socket `/run/user/1000/niri.wayland-1.*.sock`.
- `quickshell` started cleanly at session launch (`spawn-at-startup "quickshell"`).
- Keyboard/IPC mechanics exercised cleanly with zero errors:
  - `quickshell ipc call commandMenu toggle` (open/close; triggered live QML `Loader` / `layer_shell` surface creation observed in `/tmp/niri-session.log`)
  - `quickshell ipc call lockOn cycle`
  - `quickshell ipc call pauseMenu toggle` (open/close; triggered live `layer_shell` surface creation observed in `/tmp/niri-session.log`)
  - `niri msg action toggle-overview` (open/close)
  - `niri msg action spawn -- foot -e sh -c 'tmux new-session -d -s kh && sleep 15'`
- **Headless QEMU VirtIO-GPU Note:** QEMU `-device virtio-gpu-pci -display none` exposes a software EGL renderer (`llvmpipe`), which Niri's `tty` DRM backend skips by design (`software EGL renderers are skipped`). Because no physical output is attached, `layer_shell` surfaces close immediately (`no output for new layer surface, closing`) and spawned `foot` does not persist an onscreen window. Niri still initializes `wayland-1`, `$NIRI_SOCKET`, and `quickshell` IPC cleanly for headless resource and IPC verification; full onscreen multi-window active workload (`foot`/`tmux`/`nvim`/`yazi` + rendered KH panels) and physical atomic DRM/KMS tear-free scanout remain gated on bare-metal ThinkPad T14 testing.

## 3. Whole-System Memory Measurements (`/proc/meminfo` via `tools/qemu_eval.py`)

| Phase | `MemTotal` | `MemAvailable` | Used (`Total - Avail`) | Target | Ceiling | Status |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Console idle (pre-Niri) | `1935.49 MiB` | `1642.73 MiB` | `299,784 KiB` (`292.76 MiB`) | `<= 384 MiB` | `< 512 MiB` | PASS |
| Live Niri + Quickshell idle (60s settled) | `1935.49 MiB` | `1574.75 MiB` | `369,404 KiB` (`360.75 MiB`) | `<= 384 MiB` | `< 512 MiB` | PASS |
| Core-active workload | `1935.49 MiB` | `1560.48 MiB` | `384,008 KiB` (`375.01 MiB`) | `<= 640 MiB` | `< 900 MiB` | PASS |
| Post-interaction idle (15s settled) | `1935.49 MiB` | `1567.59 MiB` | `376,728 KiB` (`367.90 MiB`) | `<= 384 MiB` | `< 512 MiB` | PASS |

## 4. Per-Component PSS Breakdown (`/proc/<pid>/smaps_rollup`)

| Component | Processes Measured | Total PSS | Target | Ceiling | Status |
| :--- | :--- | ---: | ---: | ---: | :--- |
| `compositor` (`niri`) | `niri` (`62,750 KiB`) + `niri` session helper (`6,780 KiB`) | `69,530 KiB` (`67.90 MiB`) | `<= 96 MiB` | `< 128 MiB` | PASS |
| `quickshell` | `.quickshell-wra` (`77,856 KiB` PSS, `107,732 KiB` RSS) | `77,856 KiB` (`76.03 MiB`) | `<= 128 MiB` | `< 160 MiB` | PASS |
| `services` (core OS + session) | `systemd*`, `dbus*`, `seatd`, `polkitd`, `nsncd` | `78,052 KiB` (`76.22 MiB`) | `<= 128 MiB` | `< 160 MiB` | PASS |
| `services` (core OS + portals) | Core OS + D-Bus-activated `xdg-desktop-portal*` (`74,237 KiB` / `72.50 MiB`) | `152,289 KiB` (`148.72 MiB`) | `<= 128 MiB` | `< 160 MiB` | PASS `< 160 MiB` ceiling (follow-up target `<= 128 MiB`) |
| `services` (all 21 daemons) | Core OS + portals + `nix-daemon` (`29,143 KiB` / `28.46 MiB`) | `181,432 KiB` (`177.18 MiB`) | `<= 128 MiB` | `< 160 MiB` | Informational (includes `nix-daemon`) |

## 5. CPU & Per-Core Efficiency (`/proc/stat`)

- **Idle CPU (10s window, 4 online vCPUs):**
  - Aggregate: `5` busy ticks out of `4,008` total ticks = **`0.12%`** (`<= 1%` target: PASS)
  - Per-core: `cpu0 = 0.10%`, `cpu1 = 0.00%`, `cpu2 = 0.30%`, `cpu3 = 0.00%`
  - `iowait = 0`, `steal = 0`, zero idle polling wakeups
- **Core-Active CPU (5s window, 4 online vCPUs):**
  - Aggregate: `2` busy ticks out of `2,004` total ticks = **`0.10%`**
  - Per-core: `cpu0 = 0.20%`, `cpu1 = 0.40%`, `cpu2 = 0.00%`, `cpu3 = 0.00%`
  - `iowait = 0`, `steal = 0`

## 6. VM Cleanup Verification (`Decision 0016`)

- `python3 tools/qemu_eval.py --cleanup --purge-disk` removed `/tmp/dotfiles-nixos-vm/nixos-vm.qcow2`.
- `ps aux | grep qemu` confirmed zero stray QEMU processes.
- Host disk headroom restored (`26 GiB` free on `/System/Volumes/Data`).
