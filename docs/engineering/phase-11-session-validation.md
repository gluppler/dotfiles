# Phase 11 session validation

This run tested implementation commit `53ca1ae353aaec99c3204fabb1ee3f4361eb2352`
against main baseline `e7462360ad44d13fb61c9a1ad6234e1634326f85`. The lockfile
pinned Nixpkgs to `c555305170f8`. The guest ran Niri 26.04 and Quickshell 0.3.2.

## Build and boot

`nixos-install --flake path:/tmp/phase11-flake#vm-niri` built and installed the
candidate on the disposable QEMU disk. The command exited 0. The system closure
was 4.4 GiB. The installed system booted through Limine on AArch64 HVF with four
vCPUs, 2,048 MiB of assigned RAM, and Linux 6.18.66. Home Manager activated
successfully, `niri validate` exited 0, and systemd listed zero failed system
units after boot.

## Installed desktop checks

The `niri-session` command started Niri, `graphical-session.target`, swayidle,
the graphical polkit agent, PipeWire, and WirePlumber. The native QEMU
VirtIO-GPU exposed a software EGL renderer, which Niri's DRM backend skipped.
Niri reported an empty output map.

For rendered checks, the guest ran Niri inside a Weston headless compositor at
1280 × 800 and 60 Hz. The test retained the installed software and configuration.
It set `WSL_DISTRO_NAME` for the nested launch because Niri 26.04 otherwise
clears the parent display when it starts as a session. [Niri 26.04 session entry point](https://github.com/niri-wm/niri/blob/v26.04/src/main.rs#L73-L95)

| Check | Observed result |
| --- | --- |
| Wallpaper | Niri reported the wallpaper on the background layer with keyboard interactivity disabled. |
| Clipboard and screenshot | The Wayland clipboard returned the sent text. `grim` wrote a 1280 × 800 PNG. |
| XWayland | An XTerm window appeared in Niri. The rendered session process listing showed no XWayland before the test launched XTerm. The native session without output did start XWayland at idle. |
| Pause Menu lock | Enter on **Lock** started the installed swaylock service. The guest password unlocked the session. |
| logind lock | A lock request for the logind display session started swaylock. PAM rejected an incorrect password, then accepted the guest password. The guest's separate serial session did not trigger the lock. |
| Graphical authorization | The polkit agent opened a focused **Authenticate** window for a process in the display session. The keyboard test timed out before authorization completed. |
| Suspend | logind listed swayidle's sleep-delay inhibitor. The guest RTC rejected a wake alarm, so the suspend and resume test remains open. |
| Audio | The configured `wpctl` executable connected to PipeWire. The guest had no audio devices, sinks, or sources. |

## Resource measurements

Whole-system memory is `MemTotal - MemAvailable`. Each CPU sample covers ten
seconds across four vCPUs. Idle sessions settled for 60 seconds before three
sampling windows. The memory ranges include the start and end of each window.
Swap use was zero. [Resource budgets and measurement protocol](resources.md)

| Workload | Sample count | System RAM | CPU busy |
| --- | ---: | ---: | ---: |
| Console after login | 1 | 248.14–248.43 MiB | 0.375% |
| Native Niri idle without a display output | 3 | 433.80–445.21 MiB | 0.100–0.200% |
| Rendered Niri idle inside Weston | 3 | 611.34–616.33 MiB | 0.100–0.225% |
| Rendered core workload inside Weston | 1 | 718.35–720.80 MiB | 0.625% |

The rendered core workload opened the Command Menu and two foot windows. One
ran Neovim through tmux and the other ran Yazi. Niri reported both windows.
The sample includes XWayland, which the XTerm check started earlier in that
session.

Native idle met the 1% CPU target and exceeded the 384 MiB RAM target. The
native sample had no rendered desktop. The rendered measurements include
Weston and Mesa software rendering. Weston and its two helper processes
accounted for 133.24 MiB PSS at rendered idle. Niri and its helpers used
171.00 MiB PSS, and Quickshell used 55.32 MiB PSS. The whole-system figures
already account for system memory, so use PSS to describe process groups
separately. Direct rendered idle acceptance and the ThinkPad power, GPU, and
latency measurements remain open.

The guest powered off normally. The shared evaluator removed the disposable
disk and released the VM lock. Raw sample summaries and the measurement script
are in the shared Git directory under
`daily-driver-state/validation/53ca1ae353aaec99c3204fabb1ee3f4361eb2352/`.
