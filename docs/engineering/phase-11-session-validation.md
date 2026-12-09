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

### Volume and mute on an emulated x86-64 output

The later installed replay at `894dfe4c0d03` added an emulated HDA device.
The Niri volume-up and mute shortcuts changed the default sink from 50%
and unmuted to 55% and muted. The replay checked both values through
`wpctl get-volume` before its audio stage passed. The separate lock stage
on that run timed out. Physical output switching, microphone input, and dock
audio still require the authorized ThinkPad test. [WirePlumber volume and mute controls](https://pipewire.pages.freedesktop.org/wireplumber/man/wpctl.html)

The console evidence is in `post-894dfe4c0d03-replay-070444/curved-release-serial.log`
under the shared `daily-driver-state/validation/stock-x86-native-release/full-nested-runtime/`
directory.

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

### x86-64 software-rendered idle at 1440p

Candidate `d00922edb8e6` booted in the disposable x86-64 guest. The
rendered session used the installed Niri and Quickshell configuration at
2560 × 1440 inside Weston with software rendering. Five idle samples followed
a 60-second settle and spanned 24.83 seconds. Figures are in KiB.

| Measurement | Result |
| --- | ---: |
| System RAM unavailable to new allocations, median | 933,900 |
| System RAM unavailable to new allocations, range | 932,684–934,144 |
| Quickshell PSS, median | 338,421 |
| Niri PSS, median | 187,053 |
| Weston PSS, median | 45,444 |
| Swap used, final sample | 0 |

The process CPU deltas exceeded the busy ticks in their enclosing system
intervals. This run provides a memory sample for the nested guest. CPU
attribution, an equivalent active workload, and Intel GPU and power
measurements are still open. The raw sample is in
`post-d00922edb8e6/resources.log` under the shared
`daily-driver-state/validation/stock-x86-native-release/full-nested-runtime/`
directory.

## XWayland startup diagnosis

A startup trace on the same installed closure identified PipeWire 1.6.11 as the
first client to connect to Niri's X11 socket. Niri started XWayland immediately
after the connection. The running PipeWire server listed
`libpipewire-module-x11-bell` among its loaded modules.

The Phase 11 adjustment sets `module.x11.bell = false` through a NixOS PipeWire
drop-in. This turns off the legacy X11 audible bell. The targeted guest test
applied that property to the same PipeWire version, then started a new Niri
session. The trace showed zero X11 socket connections, and PipeWire and
WirePlumber stayed active. XWayland stayed stopped until XTerm connected.
Niri then listed the XTerm window. [PipeWire 1.6.11 module configuration](https://github.com/PipeWire/pipewire/blob/1.6.11/src/daemon/pipewire.conf.in#L220-L229)

Nix built the 63-byte drop-in from the candidate. The rendered VM check used
that generated file through `/etc/pipewire`. PipeWire and WirePlumber were
active and `wpctl status` succeeded. XWayland started when XTerm connected.
All four flake outputs evaluated. The AArch64 `vm-niri` closure built at
4.4 GiB and contained the same generated file.

The no-output guest used 415.84–425.71 MiB of RAM and 0.075–0.100% CPU across
three ten-second idle windows with the property set. The RAM range remains
above 384 MiB. The original samples and these samples came from separate boots
without an interleaved comparison.

The no-bell startup trace also captured one PipeWire connection from
`xdg-desktop-portal` and four from separate `xdg-desktop-portal-wlr` invocations.

The guest powered off normally. The shared evaluator removed the disposable
disk and released the VM lock. Raw sample summaries and the measurement script
are in the shared Git directory under
`daily-driver-state/validation/53ca1ae353aaec99c3204fabb1ee3f4361eb2352/`.

## Phase 11b/12/13 tuned validation

Candidate `89f629e21c760061bb8a9fc3ca7a40b8ec7b67b4` added idle RAM tuning
(`MALLOC_ARENA_MAX=2` globally and via systemd user/system manager
defaults, `lxqt-policykit-agent` replacing `polkit-gnome`,
`QT_QPA_PLATFORMTHEME=generic` on Quickshell and the polkit agent,
`xdg.portal.config.common` routed with `gtk` default and `wlr` scoped to
`ScreenCast`/`Screenshot`, `gnome-keyring` disabled, and `speechd` forced
off), Phase 12 Kingdom Hearts boot/theming (`kh-boot.nix`, `kh-assets.nix`,
`kh-theme.nix`), and Phase 13 daily tools plus event-driven
`UPower`/`Pipewire` gauges in `HudGauges.qml`.

`nix flake check --no-build --no-write-lock-file` exited `0` across all
outputs, `nixos-install --flake ...#vm-niri` succeeded (`5.5 GiB` closure),
and UEFI disk boot reported `0` failed systemd units (`NIRI_VALIDATE_RC=0`,
`polkit-agent.service` active, `swayidle.service` active, `xwayland` idle
count `0`, `gnome-keyring` idle count `0`).

| Workload | System RAM (Before -> Tuned) | Target / Ceiling | CPU busy | Status |
| --- | ---: | ---: | ---: | --- |
| Console idle | `248.14–248.43 MiB` -> `317.88 MiB` | `<= 384 MiB` / `< 512 MiB` | — | PASS |
| Live Niri + Quickshell idle (60s) | `415.84–425.71 MiB` -> **`340.97 MiB`** | `<= 384 MiB` / `< 512 MiB` | **`0.025%`** | PASS |
| Core-active workload | `718.35–720.80 MiB` (Weston) -> **`355.68 MiB`** | `<= 640 MiB` / `< 900 MiB` | `0.100%` | PASS |
| Post-interaction idle (15s) | `367.90 MiB` -> **`347.90 MiB`** | `<= 384 MiB` / `< 512 MiB` | — | PASS |

Per-component PSS at 60s idle: `compositor` (`niri`) `57.06 MiB`,
`quickshell` `71.28 MiB`, core/session `services` `125.17 MiB` excluding
`nix-daemon` (`27.28 MiB` from pre-session `nix path-info`). The disposable
QEMU disk was purged with zero stray QEMU processes remaining.

## Desktop capture portals on the nested VM

Revision `a25c86e0a8abee9a6f38e06282fb6cf55ac2d2a0` booted the
`vm-niri` profile in AArch64 QEMU. The test launched Niri 26.04 inside
Weston with software rendering and confirmed that `graphical-session.target`
was active. The installed configuration routed Screenshot and ScreenCast
requests to `xdg-desktop-portal-wlr` 0.9.0 and used GTK as the default
backend for other interfaces.

The portal frontend started. The wlroots backend exited with `SIGSEGV`
during startup. Screenshot and ScreenCast session creation both returned
response code 2, and ScreenCast advertised no source types. A separate
debugger run located the failure in `xdpw_gbm_device_create`. In the pinned
source, the software-rendering fallback passes a null device when DMA-BUF
discovery leaves the backend without a GBM device. The called function
dereferences the device before it can report the missing render node.
[Fallback call](https://github.com/emersion/xdg-desktop-portal-wlr/blob/v0.9.0/src/screencast/wlr_screencast.c#L591-L601)
· [GBM device setup](https://github.com/emersion/xdg-desktop-portal-wlr/blob/v0.9.0/src/screencast/screencast_common.c#L23-L38)

The VM reproduced the crash before and after restarting the original service.
With a null-device guard in a temporary service override, the backend stayed
active and owned `org.freedesktop.impl.portal.desktop.wlr`. The service
inherited `WAYLAND_DISPLAY=wayland-1`, `XDG_CURRENT_DESKTOP=niri`, and
`XDG_SESSION_TYPE=wayland`. A direct `grim` control captured a 1280 × 800 PNG.
The non-interactive portal Screenshot request returned a request handle, then
timed out while waiting for a response. That run had no driver for the GTK
permission dialog described by the Screenshot frontend. It did not reach
the ScreenCast call. [Screenshot frontend](https://github.com/flatpak/xdg-desktop-portal/blob/main/desktop-portal/screenshot.c)

A later run used the normal region picker for an interactive Screenshot
request. The portal returned a 189 × 136 PNG with a red center pixel
`(255, 0, 0)`. ScreenCast created a session and selected the VM output with
the default picker. `Start` returned response code 2, and systemd recorded
a second `SIGSEGV`. The backend disconnected before the client received a
stream.

`xdg-desktop-portal-wlr` also offered DMA-BUF formats when the software
renderer left its GBM device unset. The 0.9.0 package override now limits
those offers to sessions with a usable GBM device. In two VM replays, the
normal picker selected the output, `Start` returned response code 0, and
`OpenPipeWireRemote` returned a socket and a stream node. The portal accepted
`Session.Close` in both runs. The test receiver failed to link its video
filters in those replays.
[PipeWire format negotiation](https://github.com/emersion/xdg-desktop-portal-wlr/blob/v0.9.0/src/screencast/pipewire_screencast.c#L158-L192)

A later replay found the ScreenCast node in the guest PipeWire graph before
`Session.Close` and confirmed its removal after close. GStreamer reported
`target not found` on both the portal remote and the guest session connection.
Changing frames and ThinkPad validation remain open.


### Changing frames and teardown in AArch64 QEMU

The software-rendered Niri 26.04 session used the portal package from
`7d13058e0fcf41f60fa65020027269396f19cbf8`. The interactive region picker
returned a 188 × 136 PNG with center pixel `(255, 0, 0)`. The ScreenCast
picker selected the synthetic output. CreateSession, SelectSources, and
Start returned response code 0.

A native PipeWire client connected through the file descriptor returned by
OpenPipeWireRemote. It read three 1280 × 800 shared-memory frames from the
reported stream node. Frame 1 had center pixel `(255, 0, 0)`. Frame 3 had
center pixel `(0, 0, 255)` after the test window changed color. Session.Close
returned successfully. The stream node disappeared and the receiver exited
with code 0. The shared VM disk and firmware scratch file were removed.

The earlier static test window waited for the first red sample before
repainting. The portal trace showed a request for a copy with damage and no
frame dequeued during that wait. The successful fixture repainted one corner
while keeping the sampled center red until the receiver saw it. Both runs
used the same portal package.
[Cumulative screencopy damage contract](https://github.com/emersion/xdg-desktop-portal-wlr/blob/v0.9.0/src/screencast/wlr_screencopy.c#L159-L165)

The result covers one synthetic output, the normal chooser, and shared-memory
capture. ThinkPad hardware, DMA-BUF capture, and application-specific clients
remain unverified. The fixture, trace, and parsed result are under
`daily-driver-state/validation/niri-portal-native-receiver/` in the shared
Git directory.

### Patched x86-64 browser replay

The software-rendered x86-64 guest ran portal candidate
`9d9d28fb8cee56bb61b0bd9ca2243aa5b3d7dd9a`. Two consecutive LibreWolf
161.0-1 sessions selected the output with the keyboard. The rendered
video preview changed from red to blue in both sessions. Each stopped
track reached its ended state and its PipeWire node disappeared while
LibreWolf stayed open. The same portal backend process survived both
sessions.

`daily-driver-state/validation/portal-browser-keyboard-patched-twice-x86_64/`
in the shared Git directory contains the runtime input manifest,
screenshots, and `repeated-browser-result.json`. `check-result.py`
verifies the screenshots, keyboard actions, and session cleanup without
launching a VM. Asymmetric frame markers showed vertical inversion in the AArch64 software
preview. The x86-64 replay sampled center pixels and did not measure
orientation. ThinkPad capture remains unverified.
