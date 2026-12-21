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

### Direct x86-64 lock readiness

At `56d3397ce`, the stock lock service returned success twice on the direct
VirGL display. Both immediate checks found the unit inactive. A third start
went straight from `start` to `stop-post` without reaching `running`.
No locker process remained 400 ms later. Checking the start job alone missed
the failure.

A temporary unit override moved the Quickshell sampling marker from
`ExecStartPre` to `ExecStartPost`. With that change alone, the unit stayed
active, the wallpaper and ring appeared at 2560 × 1440 and PAM returned the
user to the same desktop after authentication. The exact cause of the early
service exit remains unconfirmed.

The stock unit now follows that order. [swaylock 1.8.6](https://github.com/swaywm/swaylock/blob/v1.8.6/main.c#L1228-L1245)
waits for compositor confirmation before daemonizing. For a forking service,
[systemd](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html#ExecStartPost=)
runs the post-start command after the parent exits successfully. Only the
desktop sampler uses the marker. It cannot establish that the screen is locked.

At `5e8cacfbf` and `a4dc5085a`, the
installed lock screen passed
the same test without an override. The service remained active with
`SubState=running` and the sampling marker present. After authentication,
the desktop returned, the unit became inactive and the marker disappeared.
Both Linux marker tests passed. Check all three states on future releases.

The four-second start timeout is unchanged. A nested software-rendered
run timed out on an earlier build. The direct guest result does not cover
the ThinkPad.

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

### Stock keyboard tiling and the right dashboard

The installed `7f3c63245` x86-64 guest tiled three windows into adjacent
columns. Keyboard actions moved the editor column, maximized it, cycled
the preset width in both directions, joined and split a stack, and moved
the editor within that stack. The column measured 1,033 logical pixels
before maximizing, 2,075 when maximized, and 1,380 at the next preset.
The 1440p fixture showed no red test pixels in the right dashboard.

The modified mouse-wheel action timed out before the expected focus
change. The input trace and the captures are in `post-7f3c63245830/`
under the shared x86-64 validation directory.

### Pause Menu at 125% display scale

The installed `21afb8ef33f8` x86-64 replay applied 125% scale to a
2560 × 1440 output. Niri reported 2048 × 1152 logical pixels. The capture
shows all seven Pause Menu tabs and the current selection. Escape closed
the menu, and the replay continued after restoring 100% scale.

The nested capture shows two cursor images. It establishes menu layout
and dismissal at 125%. The newer replay checks terminal focus restoration
and 150% scale. The following test covers mixed scales.
The screenshot and output report are in `post-21afb8ef33f8-replay-102517/`
under the shared x86-64 validation directory. [Niri output scaling](https://niri-wm.github.io/niri/Configuration:-Outputs.html#scale)

### Commands on two displays

At `1fadaaba3`, the installed x86-64 guest drove a 2560 × 1440 primary
at 100% and a 1920 × 1080 secondary at 125% through virtual DRM outputs.
The [Commands check](acceptance.md#dashboard-and-multi-display-checks) opened
the second display’s menu and moved focus to the primary. Activating
**次の世界** once through AT-SPI advanced only the secondary, from
`research` to `focus`. The primary stayed on `engineering`.

The first probe stopped because Qt 6.12.0 listed two identical
`Press` actions. The [menu item role](https://github.com/qt/qtdeclarative/blob/v6.12.0/src/quick/accessible/qaccessiblequickitem.cpp#L476-L508)
and [attached handler](https://github.com/qt/qtdeclarative/blob/v6.12.0/src/quick/items/qquickaccessibleattached.cpp#L507-L510)
can each add the action. [Qt dispatches by name](https://github.com/qt/qtbase/blob/v6.12.0/src/gui/accessible/linux/atspiadaptor.cpp#L1968-L1975).
The successful probe sent one request after matching the name, description
and key binding of both entries. Different descriptors still fail the check.

After reconnecting the secondary at 150%, the test opened Commands
there and disconnected the display. The menu moved to the primary.
Pressing `3` then `2` advanced it to `presentation`. Both workspace
transitions and the output scales are recorded in
`parent-dual-action-20261213/post-1fadaaba3196-replay-231438/` under
the shared `daily-driver-state/validation/stock-x86-native-release/`
directory. The owner later completed the
[physical lid and dock test](t14-hardware-discovery.md#docked-lid-and-locked-resume-on-21-december-2026)
on the ThinkPad at `59c22d36d`.

### Installed application appearance

The nested x86-64 session at `1fadaaba3` loaded the supplied wallpaper
on first use. GTK 3.24.52 and 4.24.1 both reported a dark appearance,
`KHData 10`, the size 32 glove cursor, the `kingdom-hearts` sound theme
and disabled event sounds. The focused Foot terminal attached two
Wayland buffers after BEL. The visual bell was enabled and the system bell,
notifications and urgency were disabled.

The browser test used two local pages in a fresh LibreWolf profile
with the managed chrome and preferences. In the two 2560 × 1440 captures,
the gold tab edge moved with selection. The active tab measured
`#202d4a`, the inactive tab `#10182b` and the toolbar `#18233c`.
The replay also logged two browser cache key diagnostics, a BlueZ
lookup diagnostic and a portal registration diagnostic. Their impact
on a normal login remains open. See `parent-exact-consumer-20261213/1fadaaba3-api.json`
under `daily-driver-state/validation/stock-x86-native-release/`.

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
| Quickshell anonymous PSS, median | 233,880 |
| Quickshell file-backed PSS, median | 85,693 |
| Quickshell shared-memory PSS, median | 18,848 |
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

Anonymous pages account for most of Quickshell's PSS in this software-rendered
run. The component totals come from the same five `smaps_rollup` snapshots.
The samples do not identify the allocating code or the footprint on Intel
graphics.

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
orientation. That run did not include the ThinkPad.

### Stock x86-64 frame orientation

The installed stock candidate `8058513f5cc1c17042aeae5e640a602c88dd7b05`
used a 2560 × 1440 software-rendered Niri output with the `Flipped180`
transform. The desktop showed red and green above blue and yellow.
LibreWolf's preview showed blue and yellow above red and green. A change
from red to magenta appeared in the preview's lower-left quadrant.
Stopping the browser track removed its PipeWire node, kept LibreWolf
open, and left the same portal backend process running.

The native receiver independently received the same vertically flipped
quadrants and reported PipeWire transform 6, `Flipped180`. It received
changing frames, closed the session, and verified node removal and
backend continuity. This shows that the producer flagged the flip and
the browser preview retained it.
[PipeWire video transform metadata](https://docs.pipewire.org/group__spa__buffer.html)

The corresponding samples, screenshots, and service results are in
`daily-driver-state/validation/stock-x86-native-release/full-nested-runtime/`
in the shared Git directory.

A separate nested software control reported `Normal`, but its raw scanout
showed the entire test page vertically inverted before the browser requested
capture. The test stopped without sending input. Reflecting the saved frame
for recognition recovered the expected button at the same logical coordinates
as the stock control. This verifies the screenshot recognition step. The
normal-transform browser capture and the Intel display path remain open.

The installed `12c7011ed25e` replay reached the normal-transform output
picker through LibreWolf's keyboard-activated test page and consent dialog.
The test pointer then timed out waiting for a Wayland synchronization reply.
The click did not complete. The portal backend retained the same process ID
through guest teardown. Frame delivery and stream removal remain unverified
for this output transform. The input trace and service logs are in
`post-12c7011ed25e-replay-124044/` under the shared validation directory above.

A second run with the same source used the emulated tablet after the picker
appeared. LibreWolf remained in the requesting state until the replay timed
out. The picker process closed during teardown and the same backend process
was still active. The run did not record a browser stream or verify frame
orientation or stream-node removal. See `post-12c7011ed25e-replay-131422/`
under the shared validation directory.

### Output capture on the Niri workstation

The workstation candidate applies the upstream [shared memory layout fix](https://github.com/niri-wm/niri/commit/de3b9b4663d8ffb9331ff4d14547ddc2aded5076)
and [output capture implementation](https://github.com/niri-wm/niri/commit/849c576ffc902c9a6f249d9371a1e95fb63cf553)
to Niri 26.04. The replacement uses the same client filter as Niri's other
capture interfaces. The workstation stops advertising [deprecated wlr
screencopy](https://gitlab.freedesktop.org/wlroots/wlr-protocols/-/commit/a741f0ac5d655338a5100fc34bc8cec87d237346).
Applications that only understand the older protocol will need an update.

[Niri's nested Winit backend](https://github.com/niri-wm/niri/blob/8ed0da44d974c32c6877d2f4630c314da0717ecb/src/niri.rs#L1737-L1744)
uses `Flipped180` to present its window. The candidate keeps that transform
for presentation. It treats the scene as upright for the workspace effect,
captured pixels, damage rectangles and frame metadata. Physical outputs
retain their configured transform. Verify the display and the received
frame independently, without flipping either image in the test.

Verify both the [grim 1.5.0 region capture](https://gitlab.freedesktop.org/emersion/grim/-/blob/v1.5.0/main.c)
and [portal capture](https://github.com/emersion/xdg-desktop-portal-wlr/blob/v0.9.0/src/screencast/wlr_screencast.c).
Record the protocol selected on the wire. Use an asymmetric test image so
that a vertical flip is visible. Check the crop against the approved region
and compare the curved edges against the display. Start a browser share
through the normal chooser, change the image and stop sharing. Require the
stream node to disappear while the same backend stays alive. Keep the
software and Intel results separate.

### Installed x86-64 portal replay on December 12

The installed build at `eb18b2e61239` ran Niri 26.04 in a software-rendered
Winit session at 2560 × 1440, 60 Hz and scale 1. Winit reported
`Flipped180`. The test read both frames directly from the visible LibreWolf
161.0-1 preview without flipping them.

| Action | Observed result |
| --- | --- |
| Select a region with the Screenshot picker | Status 0, 258 × 146 image, test pixel RGB (255, 0, 0). |
| Press Escape in the monitor chooser | The browser received `NotAllowedError`. No video node appeared. |
| Request sharing again and confirm the displayed monitor | The top-left sample changed from (254, 1, 0) to (254, 2, 253). Green, blue and yellow stayed in their expected corners. Both previews were upright. |
| Stop sharing | The track ended, node 53 disappeared, and the browser stayed open. The backend retained PID 1518. The final systemd state was active with result `success`. |

The backend logged `no output found` during the cancelled request. [The
0.9.0 chooser path](https://github.com/emersion/xdg-desktop-portal-wlr/blob/v0.9.0/src/screencast/screencast.c#L153-L175)
logs that message when it has no selected target. The nested shell also
reported BlueZ discovery and duplicate portal application-ID warnings.
After the sign-in check, the harness terminated QEMU when shutdown timed
out. This run provides no shutdown or Bluetooth assurance.

The private replay directory `post-eb18b2e61239-replay-143032` contains
the picker input log, the two full-resolution previews, terminal receipts
and final service states. The portal client protocol still needs a separate
trace. The following test records the protocol used by grim.

### Direct x86-64 region capture on December 12

The same installed build ran Niri directly on a 2560 × 1440 VirGL display
at scale 1 with a normal transform. After inspecting a four-color test
pattern, the operator pressed Enter to capture `3,5 1885x1067` with
grim 1.5.0. The trace recorded the output source manager, the
[`ext-image-copy-capture-v1` manager and frame-ready event](https://wayland.app/protocols/ext-image-copy-capture-v1).

All 2,011,295 RGB pixels matched the same rectangle in the independent
display frames taken immediately before and after capture. Neither image
needed a flip. The original fixture placed the prompt on the last line,
so Enter scrolled the pattern by one terminal row. Moving the prompt up
one line kept the region stable. The guest shut down cleanly.

The private evidence is in
`parent-region-20261212/post-eb18b2e61239-replay-151706`. The region PNG
has SHA-256 `824c0cfda8e2d50a279d5753947cdec9eb02d8cfb4b75c149b896ab6758df830`.
The [ThinkPad replay](#thinkpad-portal-replay-on-december-17) covers
the next round of testing.

### ThinkPad portal replay on December 17

The ThinkPad ran the x86-64 build at `9b088b762` on a private 2560 × 1440
Niri output at 60 Hz and scale 1. Each session had its own D-Bus, PipeWire
and browser profile. The test started the built portal binaries directly.
It left the installed system and the signed-in desktop alone.

The two sessions used Niri 26.04, LibreWolf 161.0-1, xdg-desktop-portal
1.22.1 and the [workstation build of the wlr backend](../../modules/system/base.nix)
at 0.9.0. The software session used Xvfb and Weston with Pixman. In the
second session Weston reported Mesa Intel Iris Xe, and the Niri and
Quickshell processes each reported an i915 client.

| Private display | Successful browser shares | PipeWire nodes removed | Same wlr backend PID across both shares |
| --- | ---: | --- | ---: |
| Software | 2 | 53, 55 | 210162 |
| Intel graphics | 2 | 53, 55 | 216263 |

Both runs covered the following [portal checks](acceptance.md#screenshots-and-screen-sharing).
The interactive screenshot check sampled the center pixel. The full
rectangle comparison below used a separate capture.

1. The interactive [Screenshot](https://flatpak.github.io/xdg-desktop-portal/docs/doc-org.freedesktop.portal.Screenshot.html)
   picker returned status 0 and a 262 × 142 region with center RGB (255, 0, 0).
2. A local page requested [ScreenCast](https://flatpak.github.io/xdg-desktop-portal/docs/doc-org.freedesktop.portal.ScreenCast.html)
   through LibreWolf. The browser permission dialog and the workstation
   source picker both appeared. Escape in the picker returned
   `NotAllowedError` with no video node.
3. After a fresh request and browser consent, Enter selected the only
   monitor. The visible preview's top left changed from RGB (254, 1, 0)
   to (254, 2, 253). Green stayed at top right, blue at bottom left and
   yellow at bottom right. The test read the eight preview images as displayed.
4. Stopping the track ended it and removed its node while the browser
   remained open. The next run used a fresh browser profile on the same
   portal processes.

A separate grim crop at `3,5 1885x1067` matched all 2,011,295 RGB pixels
in Niri's full capture on both rendering paths. The same rectangle on
the enclosing display was stable before and after capture. Within it, 912
pixels differed on the software path and 2,267 on Intel. No channel
differed by more than one level. The cause is unresolved.

The local evidence directory is
`stock-x86-native-release/codex-20261216/thinkpad-live/`. The paired logs
and preview images are in `portal-twice` and `portal-intel-pixels`.
`portal-sw-pixels` records the additional software crop.
The checks cover one nested output. Direct display transforms, choosing
among physical monitors and activation by the signed-in user manager
still need a test on the installed build.

### ThinkPad portal replay on December 20

A fresh Intel graphics run used the same stock NixOS output
(`ijg5j06g`) as the build at `b34a16e29`. It ran on one private
2560 × 1440 output. Two LibreWolf 161.0-1 sessions shared one running
portal backend. In both sessions the region picker produced a
262 × 142 image with a red centre. Escape cancelled source selection
without creating a video node. After a fresh consent prompt the browser
showed upright frames. The top left changed from red to magenta and
the other three corners held their colours.

Stopping each track removed its node while the browser stayed open.
The backend kept its process ID through both runs. A separate 1885 × 1067
`grim` crop matched all 2,011,295 corresponding pixels in Niri's full
capture. Within that rectangle, the independent capture of the enclosing
display differed from the crop at 2,267 pixels by at most one level per
channel. Physical monitor selection, direct display transforms and
activation by the signed-in user manager remain unverified.
The local log is `portal-dec20/evidence.log` under
`daily-driver-state/validation/codex-resume-20261220/` in the Git common directory.

### Installed portal services on December 20

At `4662da5f3` the user manager and all three portal processes agreed on
the Wayland display and Niri session. The portal, GTK and wlr service
processes owned their D-Bus names and had zero automatic restarts.
The installed configuration routed both capture interfaces to wlr.
With automatic activation disabled for these queries, the frontend and
backend reported Screenshot version 2 and ScreenCast version 6. Their
owners stayed the same. These queries checked running services. Starting
them on demand and sharing a physical display remain open.

### User bus policy

The installed user broker logged two warnings at startup. The NixOS
[configuration builder](https://github.com/NixOS/nixpkgs/blob/c555305170f8bdcc9d420912c04cdf3d6d61d08c/pkgs/by-name/ma/makeDBusConf/package.nix)
includes two `eavesdrop` attributes from the classic session policy.
[Broker 37](https://github.com/bus1/dbus-broker/blob/v37/src/launch/policy.c#L415-L420)
ignores these attributes and keeps the send and
[receive rules](https://github.com/bus1/dbus-broker/blob/v37/src/launch/policy.c#L499-L520).

The new user unit loads `/etc/dbus-broker/session.conf` through
[`--config-file`](https://github.com/bus1/dbus-broker/blob/v37/docs/dbus-broker-launch.rst).
It keeps the original send rule and explicitly accepts messages from any
sender, which the broker already allowed. The Nix check compares every
other line against the original. The system bus, classic daemon and
original session file keep their NixOS defaults.

On the ThinkPad, a private broker using the built policy answered four
calls and rediscovered the service list across two reloads. A temporary
entry appeared and disappeared. Both dconf and the portal were listed.
There were no deprecation or policy errors. The same test with the
original policy repeated the warnings on reload. The service and socket
passed `systemd-analyze verify`.

After a reboot, compare the running broker command and startup journal
with the [installed result](#after-reboot-at-3b52d9d8d). Exercise dconf,
Japanese input and both portal pickers in the installed desktop.

```sh
systemctl --user show dbus-broker.service -p ExecStart -p ActiveState -p NRestarts
journalctl --user --boot --unit=dbus-broker.service --no-pager
```

The private logs are `audit4/portal-properties.log`, `audit4/reload-baseline.log`
and `bus1/fix-c.log` under `daily-driver-state/validation/codex-resume-20261220/`
in the Git common directory.

### After reboot at `3b52d9d8d`

On 21 December the ThinkPad switched to `3b52d9d8d` before the owner
rebooted it. The booted revision was still `4662da5f3`. The old
Quickshell process and broker stayed up through the switch.

After reboot, both revisions matched. The running Quickshell executable
and the profile launcher came from the same store package. The installed
dashboard, media card, gauges, Pause Menu and shell QML matched the
build. Niri reported a bar, wallpaper and dashboard on each of three
outputs. Neither service manager reported failed units. Keep awake was
active before the reboot. After login it was inactive and swayidle
was active. A [sign-out without reboot](acceptance.md#keep-awake) still
needs a separate check.

The broker used `--config-file=/etc/dbus-broker/session.conf` and reported
zero restarts. The policy matched the installed session file with only
the two intended rule changes. Comparing against the stock build directly
gave a different result because the installed profile supplies different
package directories.

**The old policy warnings cleared.** The startup journal still recorded
19 duplicate registrations for 12 service names. Eleven pointed to the
system profile, seven to individual package directories and one to the
user profile. Both paths to the Fcitx 5 service resolved to the same file.
The desktop portal and wlr backend owned their bus names. The portal
reported Screenshot version 2 and ScreenCast version 6. Actual picker
use, Japanese input and dconf activation remain open on this login.

The [physical memory run](resources.md#fresh-boot-at-3b52d9d8d)
followed login. The [SEN4 thermal zone](t14-hardware-discovery.md#acpi-thermal-zone-error)
was still disabled. The private records are `gy/updated-generation.log`,
`hr/post-boot-one.log`, `hr/broker-check-installed.log`, `hr/diagnostic.log`
and `hr/thermal-source.log` in the same validation directory.

### Duplicate service directories

[Broker 37](https://github.com/bus1/dbus-broker/blob/v37/src/launch/launcher.c#L834-L859)
searches the session's data directories. NixOS also supplies
[explicit package paths](https://github.com/NixOS/nixpkgs/blob/c555305170f8bdcc9d420912c04cdf3d6d61d08c/nixos/modules/services/system/dbus.nix#L136-L145).
On the ThinkPad these repeated eleven system profile files and seven
package entries. Home Manager linked the Fcitx service a second time.

The system profile stays in the policy, so a broker that survives
an update or rollback can still activate services. At build time we drop
a second package directory only if it contains service files and **every**
file resolves to its namesake in that profile. An empty directory, a
distinct file or an unknown profile layout keeps the original search
path. A direct override of the unit's data directories or environment
directives also keeps the original policy after the two eavesdrop
replacements.

The broker launcher skips the trailing system share directory when the
policy already covers it, keeping all earlier entries in order. For
stock single-`fcitx5` broker systems, `fcitx5-dbus-service` links
`org.fcitx.Fcitx5.service` into `system.path` (`S=1`), Home Manager
omits `~/.local/share/dbus-1/services/org.fcitx.Fcitx5.service` (`H=0`),
and `home.extraProfileCommands` materializes any symlinked `share`,
`dbus-1`, or `services` parent directories before removing only the
matching `org.fcitx.Fcitx5.service` link from `home.path` (`P=0`).
Non-broker systems and unit-override fallbacks retain the Home Manager
`xdg.dataFile` link.

On 21 December, nine isolated `bwrap` `dbus-broker` 37 labs on the
ThinkPad verified fresh starts (`DD_START_DUPES 0 0 []`), forward
upgrades from the installed generation, and reverse rollbacks across
restricted `XDG_DATA_DIRS` (13 names, 13 -> 13), stock `XDG_DATA_DIRS`
(15 names including both archive names, 15 -> 15), and custom inherited
`XDG_DATA_HOME` differing from `~/.local/share` (15 -> 15 in both
directions on the same broker PID). Each lab answered four echo calls,
discovered and removed a temporary `$XDG_DATA_HOME/dbus-1/services`
unit via `ReloadConfig`, and logged zero deprecated or invalid policy
warnings. `system-artifact-size` measured stock `system-base` at
10,523 bytes (`dbus-broker/session.conf` 7,850 B, `dbus-broker/launch`
212 B, `overrides.conf` 1,219 B, `pam.d/swaylock` 1,242 B).
The installed broker still needs the [fresh login checks](#user-bus-policy).
Local evidence is in `du6/verify.sh` and `du6/verify.log` under
`daily-driver-state/validation/codex-resume-20261220/` in the Git common
directory.

### After switching to `f9dab7789`

On 21 December, `/run/current-system` reported `f9dab7789` and
`/run/booted-system` still reported `4662da5f3`. The running user broker
lacked the new config flag. Quickshell 0.3.2 still ran from the previous
store path, so the [allocator results](resources.md#thinkpad-allocator-comparison)
remain private session measurements. All three displays had the bar,
dashboard and wallpaper. Neither service manager reported a failed unit.

`nixos-rebuild list-generations --json` listed only the current generation.
The installed NixOS rebuild tool (27.05) accepted both
[rollback commands](../guides/maintenance-and-recovery.md#2-rollback--generation-management)
for `.#workstation` and `.#niri`. With no flake at `/etc/nixos`, the bare
commands requested a tool restart and a legacy version lookup. The
documented commands skipped both and selected the system profile with
the requested action. The test replaced process execution, profile changes
and activation with test doubles. A simulated pending launcher update
selected the saved boot profile with `boot --store-path`. Its marker
and three saved links survived. A physical recovery boot remains open.

The private records are `mon/after-shotlock.log`, `mon/rollback-routes.log`
and `recovery2/offline-profile.log` in the same validation directory.

## ThinkPad shortcuts and motion

On 21 December the ThinkPad ran the generated Home Manager files on a
private 2560 × 1440 Intel display. Niri 26.04 used the stock bindings
with Super as the nested modifier. The test started Quickshell 0.3.2
itself, omitted other startup commands and local display overrides,
and used a separate session bus, temporary home and null audio sink.
The owner switched systems during one run. The results below use
repeats that started and ended on the same system.

Holding Tab in the Command Menu caused two visibility binding loops in
two attempts. The strip had checked its own window's screen while opening.
It now checks the Command Menu's target screen. Both release and Esc
hid the strip without closing the menu or logging a binding loop.
Holding Super+Space or Super+F1 opened the requested menu. Tab visited
ten distinct Key Map headings and wrapped. Shift+Tab returned to the
last heading. After closing the menu, Foot received the typed line.
Holding Super+Q closed just one of two temporary terminals.

Both the media keys and Super+Alt shortcuts controlled mpv. Holding
Next advanced one track in a three-track playlist. With two players the
second title stayed visible through pause. Closing that player returned
the title and controls to the first. Mute toggled once on hold. The
volume keys took the test sink from 50% to 55% and back.

### Critical alerts and reduced motion

Enabling reduced motion during a critical alert left a thick red border.
In the same crop, 7,235 pixels stayed red after 2.25 seconds, compared
with 3,443 at rest. Qt also caught the crest partway through its entrance.
The change clears the pulse and [finishes the entrance](https://doc.qt.io/qt-6/qml-qtquick-animation.html#complete-method)
when the setting changes. All three states now show 3,443 red pixels.
The Qt test passed 20 consecutive runs with the alert still actionable.

In each mode, five timed notifications and one resident notification
listed the default action second. Super+R invoked only that action,
once per notification. After Super+Shift+R the message
remained in the inbox until Delete. Replacement, expiry, Do Not Disturb,
opening the menu and the private lock marker left no stale action.
An explicit command took priority. The lock check exercised the shell's
state file without locking the laptop or testing authentication.

| Time in milliseconds | Normal | Reduced motion |
| --- | ---: | ---: |
| Notification request to Situation Command layer, five trials | 42–53 | 42–53 |
| Command Menu close to layer removal, three trials | 186–204 | 34–54 |
| Pause close to layer removal, three trials | 273–283 | 180–196 |
| Situation Command dismissal to layer removal, three trials | 283–301 | 182–200 |

These ranges round outwards. Timing includes IPC and ends when Niri
reports the layer change. Physical display latency remains unmeasured.
The private evidence is in `daily-driver-state/validation/codex-resume-20261220/motion1`
under the Git common directory. See `key-first`, `media-keys-after`,
`pulse`, `alert-after` for border and exit timings, and `actions-fixed`
for the two notification runs starting in normal mode.

## ThinkPad resource measurements on December 20

### After reboot at `4662da5f3`

The owner restarted the ThinkPad and signed in. The active and booted
systems matched. Linux 6.18.66 reported 16,092,044 KiB of RAM. All
three displays ran at 1920 × 1080 and about 60 Hz with full dashboards.
The laptop used 125% scale and both external displays used 100%.

One idle run and one active run met the workload and lock checks
on this boot. Each settled for 60 seconds before a separate one-minute
CPU and network interval and five memory sweeps five seconds apart.
The idle desktop had no windows. The owner authorized two temporary
Foot windows for Yazi and Neovim in a separate tmux session. The
Command Menu search field held focus. The first active attempt stopped
when the desktop locked. The repeat started after unlock. Both attempts
closed the temporary windows and restored the original workspace and
dashboard settings.

| Browser closed | Median KiB | Range KiB | Peak above 512 MiB, KiB | CPU across eight logical CPUs | Swap KiB |
| --- | ---: | ---: | ---: | ---: | ---: |
| Idle | 1,148,080 | 1,146,936–1,184,712 | 660,424 | 0.119% | 0 |
| Active core | 1,257,056 | 1,256,188–1,264,384 | 740,096 | 0.498% | 0 |

Separate readings showed 180,113 KiB PSS for Quickshell and 75,324
for Niri at idle. During active use those readings were 200,001 and
81,503 KiB. Per-client i915 counters can include the same shared
buffers. Do not add them to the system total. Ethernet again recorded
44 receive drops in each minute. Wi-Fi counted two at idle and one
during active use.

Both workloads exceeded the memory ceiling. The [17 December run](resources.md#thinkpad-three-displays-17-december-2026)
used an earlier build at a different uptime. The difference between
these runs cannot establish the effect of any one change.
The local evidence is in `size1/fresh-boot.log`, `size1/active-boot.log`
(discarded) and `size1/core-rerun.log` under
`daily-driver-state/validation/codex-resume-20261220/` in the Git common
directory.

### Earlier observation with one terminal

With the installed flake at `b34a16e29`, the same three screens and
all dashboard sections were active. One terminal remained open.
The Quickshell process predated the update, so the observation cannot
measure the effect of the new startup settings. After a minute to settle,
CPU use over 60 seconds was 0.158% across eight logical CPUs
(0.083–0.250% individually). Five memory samples five seconds apart
ranged from 1,454,196 to 1,468,628 KiB. The median was **1,462,348 KiB**
with zero swap use. A separate reading put Quickshell at 208,246 KiB
PSS. Neither acceptance workload was running.

The [network interface counters](https://docs.kernel.org/networking/statistics.html)
included SSH. Over that minute Ethernet received 44,223 bytes and
sent 574. Wi-Fi received 33,637 and sent 1,378. In a separate minute
Ethernet received 137,096,326 bytes. Both intervals counted 44 receive
drops on Ethernet and two on Wi-Fi, with zero interface errors or
transmit drops. These observations do not identify the source of the
traffic or the drops. Keep driver counters separate. In the second
minute `ethtool -S` reported 46 Wi-Fi receive drops while the interface
reported two.

The private logs are `size1/measured-2.log` and `readiness/network.log`
under `daily-driver-state/validation/codex-resume-20261220/` in the Git
common directory.
