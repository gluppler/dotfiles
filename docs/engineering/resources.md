# Desktop resource budgets

> **Notice (Decision `0019`, 2026-12-07):** The numeric MiB budgets in the table below are **superseded interim baselines only**, not accepted floors. The owner rejected `384–512+ MiB` idle / `640–900 MiB` active floors and mandated `phase-20-ultra-low-ram-overhaul` to drive footprint down to the lowest achievable KiB/low-MiB range via a custom minimal kernel, daemon elimination, and a compiled native Wayland `wlr-layer-shell` Kingdom Hearts HUD.

The physical reference is the ThinkPad T14 Gen 2 Intel with 24 GB RAM.
These initial budgets are pending measurement and the acquisition of
authorized hardware access.

| Measure | Stretch Goal | Target | Hard Ceiling |
| --- | --- | --- | --- |
| Full idle desktop (compositor + Quickshell + system services) | `<= 256–320 MiB` | `<= 384 MiB` | `< 512 MiB` |
| Active core desktop (`foot`, `tmux`, `Zsh`, `Neovim`, `Yazi`, Quickshell Command Menu/HUD open) | `<= 512 MiB` | `<= 640 MiB` | `< 900 MiB` (strictly MiB-range) |
| Compositor (Niri) | `<= 64 MiB` PSS | `<= 96 MiB` PSS | `<= 128 MiB` PSS |
| Quickshell Kingdom Hearts UI | `<= 80 MiB` PSS | `<= 128 MiB` PSS | `<= 160 MiB` PSS |
| Desktop support services combined (`seatd`, `systemd`, `dbus`, `iwd`, `resolved`, `networkd`, `pipewire`, `polkit`) | `<= 80 MiB` PSS | `<= 128 MiB` PSS | `<= 160 MiB` PSS |
| Opt-in heavy workloads (multi-tab `LibreWolf`, VMs, `KiCad`) | Tracked separately | — | Must not inflate idle base |

## Whole-System Computing Resource Efficiency (Non-Negotiable, Decision 0018)

All computing resources share the exact same strict zero-spike, zero-ballooning, justified-use-only rules without sacrificing quality, interactivity, or Kingdom Hearts experience:

| Resource Dimension | Idle Rule | Multi-Process Active Rule | Anti-Ballooning / Anti-Spike Invariant |
| --- | --- | --- | --- |
| **CPU & Per-Core Utilization** | `<= 1%` total across all cores; deep C-states preserved | Lowest possible sustained CPU; zero runaway single-core pinning | Event-driven IPC (`$NIRI_SOCKET` / D-Bus); `kernel.nmi_watchdog = 0`; no background indexers/polls |
| **Timer & IRQ Wakeups** | `0` first-party polling timers; minimal OS wakeups | Coalesced vsync/event-driven wakeups only | Zero QML `Timer` polling; `Loader { active: false }` when overlays closed |
| **GPU / iGPU / VRAM** | Zero off-screen or hidden-surface rendering | Frame-paced tear-free atomic DRM/KMS presentation | Pre-scaled panel textures; no continuous fullscreen shaders/blur on idle |
| **Disk I/O & Swap** | Minimal journal writes; zero zram thrash | `zstd` zram + `compress=zstd,noatime` Btrfs | `journald` capped (`32M` runtime / `128M` system); no periodic background scans |
| **Network & VPN** | `0` active VPN tunnels or telemetry sockets | Explicit user/workspace traffic only | `vpnAlternatives` (`wireguard`, `tailscale`, `openvpn`) stay stopped at idle (`vpn-switch`) |
| **Battery & Thermals** | Minimal idle discharge & cool chassis | `thermald` + TLP governor scaling without lag | No unjustified wakeups or GPU spin keeping dGPU/iGPU awake |

Capture the exact system build, hardware, kernel, display and refresh rate,
power source and profile, enabled services and visual profile. Use the same
inputs and test actions for each Niri run. Compare earlier measurements only
when their conditions and scope match. Run
repeated cold starts, a settled idle sample (`60s` post-boot settle), an **active core desktop**
sequence (`Command Menu` open, `foot` + `tmux` + `Zsh` + `Neovim` + `Yazi` active),
a battery run and a sustained session. Exclude unrelated foreground apps,
VMs and development workloads from idle and core-active runs, and track
`LibreWolf`, VMs, and `KiCad` as a separate opt-in workload tier. Record the measurement
method, duration, sample counts and ranges. Record unavailable counters with
their reason.

For the initial Linux measurement, use `MemTotal - MemAvailable` (in **KiB** and MiB) for the
system idle figure and report `MemAvailable`, `Slab` (`SReclaimable`/`SUnreclaim`), `Shmem`,
`PageTables`, `KernelStack`, reclaimable caches, and swap separately. Use `Pss`, `Pss_Anon`,
`Pss_File`, `Pss_Shmem`, and private memory from `smaps_rollup` in **KiB** for process groups.
Record iGPU allocations and GPU load separately and identify any shared DRAM
in the OS accounting. Never add process PSS or shared GPU allocations to
system RAM usage. Report idle and active CPU, GPU use, wakeups, input latency,
frame times, startup latency, battery consumption and long-duration memory
growth. Compare changes across these metrics before accepting a memory saving.

Check captured samples using the VM evaluator.

```sh
python3 tools/qemu_eval.py --parse-meminfo idle.meminfo --memory-phase idle
python3 tools/qemu_eval.py --parse-meminfo active.meminfo --memory-phase active
python3 tools/qemu_eval.py --component compositor --parse-smaps-rollup compositor.smaps
python3 tools/qemu_eval.py --component quickshell --parse-smaps-rollup quickshell.smaps
python3 tools/qemu_eval.py --component services --parse-smaps-rollup networkd.smaps --parse-smaps-rollup pipewire.smaps
```

Use one capture per process from the same sample. The service command above
shows two input files. Include every service in the measured group in an
acceptance run. The checker sums process PSS and reports RSS separately per
process. It reports whether the target was met and exits `1` when the hard
ceiling fails. Both comparisons use the original KiB counts.

Use event-driven IPC, shared state and services, lazy loading and explicit
destruction, bounded caches, efficient shared textures and assets, on-demand
execution, visibility-aware animations and suitable sampling intervals. Limit
background services, rendering of hidden surfaces, continuous animations,
blur and fullscreen effects. Use hardware acceleration where beneficial.
Support reduced motion and keep all mechanics available with effects off.
Avoid redundant processes, Qt runtimes and overlapping services. Record
per-category asset budgets in bytes before adding a deployment asset pack.
