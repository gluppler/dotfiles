# Desktop resource budgets

The physical reference is the ThinkPad T14 Gen 2 Intel with 24 GB RAM.
These initial budgets are pending measurement and the acquisition of
authorized hardware access.

| Measure | Stretch Goal | Target | Hard Ceiling |
| --- | --- | --- | --- |
| Full idle desktop (compositor + Quickshell + system services) | `<= 256–320 MiB` | `<= 384 MiB` | `< 512 MiB` |
| Active core desktop (`foot`, `tmux`, `Zsh`, `Neovim`, `Yazi`, Quickshell Command Menu/HUD open) | `<= 512 MiB` | `<= 640 MiB` | `< 900 MiB` (strictly MiB-range) |
| Compositor (Niri or MangoWM) | `<= 64 MiB` PSS | `<= 96 MiB` PSS | `<= 128 MiB` PSS |
| Quickshell Kingdom Hearts UI | `<= 80 MiB` PSS | `<= 128 MiB` PSS | `<= 160 MiB` PSS |
| Desktop support services combined (`seatd`, `systemd`, `dbus`, `iwd`, `resolved`, `networkd`, `pipewire`, `polkit`) | `<= 80 MiB` PSS | `<= 128 MiB` PSS | `<= 160 MiB` PSS |
| Opt-in heavy workloads (multi-tab `LibreWolf`, VMs, `KiCad`) | Tracked separately | — | Must not inflate idle base |

Capture the exact system build, hardware, kernel, display and refresh rate,
power source and profile, enabled services and visual profile. Use identical
inputs and test actions on MangoWC and Niri. Compare historical Hyprland
measurements when their conditions and scope match. Run
repeated cold starts, a settled idle sample (30s post-boot), an **active core desktop**
sequence (`Command Menu` open, `foot` + `tmux` + `Zsh` + `Neovim` + `Yazi` active),
a battery run and a sustained session. Exclude unrelated foreground apps,
VMs and development workloads from idle and core-active runs, and track
`LibreWolf`, VMs, and `KiCad` as a separate opt-in workload tier. Record the measurement
method, duration, sample counts and ranges. Record unavailable counters with
their reason.

For the initial Linux measurement, use `MemTotal - MemAvailable` for the
system idle figure and report `MemAvailable`, reclaimable caches and swap
separately. Use PSS and private memory from `smaps_rollup` for process groups.
Record iGPU allocations and GPU load separately and identify any shared DRAM
in the OS accounting. Never add process PSS or shared GPU allocations to
system RAM usage. Report idle and active CPU, GPU use, wakeups, input latency,
frame times, startup latency, battery consumption and long-duration memory
growth. Compare changes across these metrics before accepting a memory saving.

Use event-driven IPC, shared state and services, lazy loading and explicit
destruction, bounded caches, efficient shared textures and assets, on-demand
execution, visibility-aware animations and suitable sampling intervals. Limit
background services, rendering of hidden surfaces, continuous animations,
blur and fullscreen effects. Use hardware acceleration where beneficial.
Support reduced motion and keep all mechanics available with effects off.
Avoid redundant processes, Qt runtimes and overlapping services. Record
per-category asset budgets in bytes before adding a deployment asset pack.
