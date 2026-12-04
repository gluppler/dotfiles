# Desktop resource budgets

The physical reference is the ThinkPad T14 Gen 2 Intel with 24 GB RAM.
These initial budgets are pending measurement and the acquisition of
authorized hardware access.

| Measure | Budget |
| --- | --- |
| Full idle system | **Updated (Decision 0015):** Well below 1 GiB (measured in hundreds of MiB on idle; prior 1.5 GiB target / 2 GiB ceiling superseded) |
| Compositor | 256 MiB PSS target ceiling |
| Quickshell and Kingdom Hearts UI | 256 MiB PSS target ceiling |
| Desktop support services combined | 256 MiB PSS target ceiling |

Capture the exact system build, hardware, kernel, display and refresh rate,
power source and profile, enabled services and visual profile. Use identical
inputs and test actions on MangoWC and Niri. Compare historical Hyprland
measurements when their conditions and scope match. Run
repeated cold starts, a settled idle sample, a scripted interaction sequence,
a battery run and a sustained session. Exclude unrelated foreground apps,
VMs and development workloads from idle desktop runs. Record the measurement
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
