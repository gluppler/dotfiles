# Performance verification

See [Development environments](development.md) for the available x86-64 shells.

## Verify performance on the ThinkPad

Use the Intel ThinkPad T14 Gen 2 and record its actual memory and GPU.
The inventory of the installed NixOS system reports 16 GB RAM.
[ThinkPad hardware inventory](../engineering/t14-hardware-discovery.md)

Use [Decision 0019](../decisions.md#0019--rejection-of-500-mib--384640-mib-ram-floors-and-mandate-for-kib-level-footprint-overhaul-owner-directive-2026-12-07)
for current resource requirements. Earlier figures are historical
comparison points. Keep Niri and Quickshell, the same desktop functions,
and the same visual and motion settings in both runs. Final acceptance
requires authorized physical hardware testing.

### Match the workload

1. Record the exact system build, kernel, display resolution and refresh
   rate, renderer, power source and profile, enabled services, and theme
   settings. Use the same setup before and after each change.
2. Measure the graphical session after a fixed settling period for idle.
   Repeat the sample with the same duration and report the sample count
   and range.
3. Repeat the same active keyboard sequence with the Command Menu open and
   foot, tmux, Zsh, Neovim, and Yazi active. Track browser workloads and
   other heavier applications in separate runs.
4. Repeat cold startup, sustained use, and battery measurements. Check
   frame pacing and input responsiveness under the same interactions.

### Record and compare the counters

| Measure | Evidence |
| --- | --- |
| Whole-system memory in KiB | `MemTotal - MemAvailable` from `/proc/meminfo`. Record `MemAvailable`, reclaimable cache, `Slab`, `SReclaimable`, `SUnreclaim`, `PageTables`, `KernelStack`, `Shmem`, and swap separately. |
| Process memory in KiB | `Pss`, `Pss_Anon`, `Pss_File`, `Pss_Shmem`, and private memory from `/proc/<pid>/smaps_rollup` when exported. Account for Niri, Quickshell, and the same support service group in both runs. |
| Integrated graphics | GPU load, frame times, and available allocation counters. Report shared GPU memory separately to avoid counting the same RAM twice. |
| Responsiveness and system load | CPU use, wakeups, startup and input latency, disk activity, and long-duration memory growth. |
| Power and thermal behavior | Battery draw, GPU activity, thermals, and suspend and resume behavior under the recorded power profile. |

Mark unavailable counters with the reason. Keep process PSS out of the
whole-system total. Compare savings against responsiveness, power, and
visual quality before accepting a change.

Evaluate kernel, `zram`, filesystem, and daemon changes separately.
Use `systemd-analyze blame` to identify boot delays, then measure services
under the matched desktop workload. Keep the session capabilities,
firewall, and kernel protections enabled throughout the comparison.
