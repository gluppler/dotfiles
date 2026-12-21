# Progress

## Active work handoff

### ThinkPad checks still open on 21 December

- Tune the [three-display desktop](engineering/resources.md#fresh-boot-at-3b52d9d8d)
  toward 512 MiB with the browser closed. Compare AC and battery power
  on one revision with the same displays and workload.
- Resolve [duplicate user bus registrations](engineering/phase-11-session-validation.md#after-reboot-at-3b52d9d8d).
  Retest dconf, Japanese typing and the portal pickers on the installed desktop.
- Sign out with [Keep awake](engineering/acceptance.md#keep-awake) on.
  Sign back in and verify the five-minute idle lock returns.
- Verify recovery and repeat
  the [one-time USB boot](guides/installation-and-provisioning.md#boot-an-attached-live-usb-from-the-desktop)
  with the owner present. The [SEN4 error](engineering/t14-hardware-discovery.md#acpi-thermal-zone-error)
  persisted under Linux 6.18.66. The kernel disabled that thermal zone.
- Check [monitor audio](guides/installation-and-provisioning.md#check-displays-clamshell-mode-and-peripherals)
  and unplug one monitor while keeping the dock connected. Check app focus
  after dismissing the calendar on another screen and share each display.
  Verify Wi-Fi failover, a paired Bluetooth device and a Tailscale route.
  [Fingerprint and passkey checks](guides/installation-and-provisioning.md#fingerprint-unlock-and-passkeys)
  require the owner.

### Latest results

The [Update widget](guides/keyboard.md#packages) now asks for confirmation
in the Command Menu. On the ThinkPad, offscreen Qt tests covered keyboard
and pointer input at 100%, 125% and 150% scale. Review found that progress
expired and interrupted updates required a terminal. Progress now stays in
the notification inbox and **Restore** has a separate confirmation. Package
tests simulated authentication, test activation, switching and recovery.
A live privileged upgrade remains unverified.

The [owner reboot](engineering/phase-11-session-validation.md#after-reboot-at-3b52d9d8d)
loaded the new Quickshell binary and broker policy. The
[three-display check](engineering/resources.md#fresh-boot-at-3b52d9d8d)
measured 1,114,748 KiB idle and 1,190,088 KiB with the core apps open.
All ten readings exceeded 512 MiB. CPU averaged 0.094% and 0.505%
respectively, with no swap use.

The [media card](engineering/acceptance.md#song-titles-and-artists)
now fits Japanese and English track details while playing and paused.
The ThinkPad passed the layout checks at 1080p and 1440p. During playback
at 1440p, only the spectrum changed between each pair of captured frames.

The [dashboard](engineering/acceptance.md#interrupting-dashboard-motion)
now stops moving when reduced motion takes effect during a reading.
On the ThinkPad, the gauges held at 95% through the next frames, showed
25% immediately and animated again when motion returned. A separate
[redraw experiment](engineering/resources.md#wallpaper-redraws-during-dashboard-updates)
increased CPU use in every pair, so the stock animation stays in place.

The [Quickshell package](engineering/resources.md#quickshell-modules-for-niri)
dropped seven optional QML module descriptors for window managers the
desktop does not use. Its Nix closure shrank by 922,456 bytes. Both
standard capture paths remain enabled. This build check leaves live
screen sharing on each monitor open.

The [terminal](engineering/acceptance.md#japanese-forms-in-the-terminal)
now selects Japanese forms for kanji. Foot, tmux, Neovim and all seven
Yazi icon roles passed on the ThinkPad at 100%, 125% and 150% scale.
The [Re:Collection font trials](proposal/kingdom-hearts-visual-design.md#typography-stack)
still rely on fallback fonts for symbols.

All 13 [development shells](guides/development.md) passed the
[isolated checks](../dev/README.md#workstation-builds) on the x86-64 ThinkPad.
Rust now links a Cargo build script without the desktop `cc`. WebAssembly
returned `42` after removing x86 compiler flags from that shell. The two
shells together went from 4,292,802,736 to 4,254,083,112 NAR bytes, counting
shared store paths once. Both builds used `path:` flakes to hold Git
revision metadata constant. The stock NixOS system path stayed identical.
Board attachment, a kernel build and guest boot remain outside these checks.

The ThinkPad has one system generation. The [recovery guide](guides/maintenance-and-recovery.md#2-rollback--generation-management)
now separates console recovery from rollback. The installed rebuild
tool selected the expected profile and action in an isolated test.
The [VPN menu](guides/keyboard.md) defaults to Tailscale on demand.

[Shotlock](engineering/phase-15-keyboard-validation.md#shotlock-on-the-thinkpad)
now waits for Niri to report the window at its destination before
requesting another move. In a private ThinkPad session, two windows
moved and the third kept keyboard input. A separate request for a
nonexistent workspace returned `Handled` without moving anything.

The [Pause menu check](engineering/t14-hardware-discovery.md#dock-audio-and-network-links-on-21-december-2026)
found a disconnected HDMI output and two working interfaces marked
unmanaged. The revised menu showed three playback choices and
both connected links on the ThinkPad without changing the installed system.

The [Quickshell cache test](engineering/resources.md#quickshell-thread-caches-on-the-thinkpad)
compared the new build with the [two-arena build](engineering/resources.md#thinkpad-allocator-comparison)
on one private ThinkPad display. Quickshell used a median 1,987.5 KiB
less PSS at idle and 3,336 KiB less with the core apps open. The
earlier installed run below predates both changes. Do not subtract
these process differences from the system total.

The [installed desktop at `3d9ff8656`](engineering/resources.md#thinkpad-three-displays-21-december-2026)
used a median 1,435,260 KiB at idle and 1,496,492 KiB with the core
apps open. CPU use stayed below 1% in both one-minute averages and
swap use was zero. Ten separate [memory accounting checks](engineering/resources.md#how-linux-counted-available-memory)
matched Linux exactly. The [battery reading](engineering/resources.md#power-during-undocking-and-reconnection)
averaged 3.596 W with one display. Reconnecting AC and both external
displays changed the workload, so the readings cannot be paired.

The [ThinkPad lid test](engineering/t14-hardware-discovery.md#docked-lid-and-locked-resume-on-21-december-2026)
passed at `59c22d36d`. Both external displays stayed active with the lid
closed. Disconnecting the dock and both displays suspended the laptop.
The owner confirmed a locked resume. Reconnecting restored all three
displays at their original scales and positions. From HDMI, two presses
of `Super+Alt+Left` reached the laptop via DisplayPort.

The [Niri adapter](engineering/t14-hardware-discovery.md#hotplug-mixed-scale-last-output-and-clamshell-audit)
at `59c22d36d` drops queued workspace actions after an output disappears.
Quickshell now dismisses menus and cancels pending Situation Commands
when the last usable screen disappears.
The [private display test](engineering/acceptance.md#losing-the-last-display)
restored focus without reopening the launcher. That test covers loss
of every usable display while awake, a different case from suspend.

The [dashboard](engineering/resources.md#dashboard-reservation) now
reserves its own width. The ThinkPad's private display used one fewer
Quickshell render thread. All 30 comparisons matched the stock terminal
geometry and focus. The installed retest above includes this change.

The [network audit](engineering/resources.md#ethernet-and-wi-fi-receive-drop-audit)
at `884df279b` counted 44 wired and two wireless receive drops in a minute.
The cause remains unknown. The wired count rose by seven in both a quiet
and a busy ten-second interval.

The [ThinkPad shortcut replay](engineering/phase-11-session-validation.md#thinkpad-shortcuts-and-motion)
found a visibility loop when holding Tab and a frozen flash on a critical
alert. Both fixes passed on the private display. Keyboard controls also
followed the active mpv player across pause, resume and exit.

The owner confirmed the appearance of the [boot menu, stock opening and sign-in
screen](engineering/acceptance.md#limine-menu) at `4662da5f3`. The ThinkPad
booted the active system through Limine. All three screens came up.
The system and user managers reported zero failed units.

The [installer size check](engineering/sizecoding.md#workstation-installer)
used to return the same result for every program size. It now builds and
measures the executable. On the ThinkPad, adding blank lines to a temporary
copy produced programs of 65,535, 65,536 and 65,537 bytes. The first two
passed and the last failed. The unmodified path build measured 9,417 bytes.
None of these checks ran the installer.

The [installer](../README.md#install) used to treat closed input as
permission to test the desktop. It now asks before reusing a saved
configuration. Only a complete `y` or `yes` reply at the final prompt
can change the boot default. The [regression tests](../dev/tests/test_workstation_install.py)
use a temporary NixOS directory and record calls to stand-in commands.

The [wallpaper scaling check](engineering/resources.md#wallpaper-scaling)
on the ThinkPad caught repeated loading and fading of the same artwork.
The revised view kept the wallpaper visible through six scale changes
and updated both dimensions of a personal image together.
The median Quickshell CPU time for the sequence fell from 1,815 to
910 ms on one private output. First Command Menu focus took longer
in two small samples. A larger comparison that tracked visible frames
did not reproduce a consistent delay. The 95th percentile gap between
visible swaps during the reveal was 18 ms in both builds.

The package picker dropped blank lines in longer Nixpkgs descriptions.
The [ThinkPad check](engineering/acceptance.md#launcher-and-package-checks)
now covers paragraph breaks and keyboard scrolling in a narrow preview.

The [Quickshell buffer test](engineering/resources.md#quickshell-depth-and-stencil-buffers)
on one private ThinkPad output saved a median 32,276 KiB of resident
graphics memory at idle. The shell now sets both defaults at startup.
The installed system has since restarted. The three-display test
measured the whole system without isolating this change.

On 17 December the owner chose to keep Niri’s current scrolling behavior.
The two-column fitting experiment was withdrawn before integration.

The [opening](engineering/acceptance.md#plymouth-launch) played both
intro cards, credits, pencil passes and the layered title on the ThinkPad's
private display at 1920 × 1080, 2560 × 1440 and 3840 × 2160. The stock
theme omits the Start Up and Esc Logs strips. The README shows the
renderer’s original 4K title. The portraits fit inside the frame
without enlarging the smaller original. On 20 December one of four
4K first draws exceeded 33⅓ ms. All later draws through 12.4 seconds
stayed within budget. Password and question prompts restore the final
title on dismissal.

Use the live ThinkPad over SSH for the remaining tasks. Build without
activation, keep test windows and input on a private display, and leave
the running desktop and boot configuration untouched. The owner stopped
VM testing on 17 December. Finish the existing queue before further RAM
tuning. Record a separate follow-up if a finding falls outside the
requested scenario.

On 17 December the ThinkPad booted the PSP-style theme. Its opaque
crest cut into the rotating illustrations. On a private 1920 × 1080
Plymouth display the [transparent crest](engineering/acceptance.md#plymouth-launch)
left both worlds intact. This version remains available as the gallery.

The [ThinkPad portal replay](engineering/phase-11-session-validation.md#thinkpad-portal-replay-on-december-17)
at `9b088b762` passed selection, cancellation, upright changing browser
frames and stream cleanup twice per rendering path. The same backend
survived both shares in each session. A region matched Niri’s full
capture exactly. The outer display differed by at most one level per
color channel. A [fresh Intel run](engineering/phase-11-session-validation.md#thinkpad-portal-replay-on-december-20)
repeated both shares on one private output.

A [LibreWolf replay](engineering/acceptance.md#playlist-gloves) on the
ThinkPad reproduced the four-way cursor. The playlist fixture now shows
the open glove, the closed glove during a drag and the open glove
again after the drop. It runs offline without an account.

At `e1b206e6a`, hiding the dashboard left gaps of 279 and 52 pixels
beside the date at 1920 × 1080 and 125%. The [layout check](engineering/acceptance.md#dashboard-layout)
now compares both gaps. The clock uses the edges of World and the
status group on each output. Its popup follows the same center.

With only Media, Gauges or both selected, the dashboard used to anchor
those cards at the bottom. The [layout check](engineering/acceptance.md#dashboard-layout)
now checks the top slot, full order and spacing across 127 selections.
The separate bottom anchor also left a 49–50 pixel gap after Power
in the full view at 1440p. All six cards now share one column.
The reserved width stays fixed until the last card closes. A private
ThinkPad replay at 100%, 125% and 150% switched between square,
landscape and portrait covers. All three filled the same frame next
to the controls.

Media only displayed a local cover and 16 changing output bands in
[private ThinkPad replays](engineering/acceptance.md#media-only-playback).
At 150%, holding Pause past Qt’s long-press interval lost the release.
The shared pill control now accepts a held click once on release.
The player and its speaker monitor passed checks at all three scales.

The calendar, island controls and Keep awake fixes reached local main
at `ef13ab462`. In a private session on the ThinkPad, the clock used to
leave both the calendar and a workspace banner visible. After the fix,
Niri listed only the calendar during a workspace change and neither
layer after dismissal. Audio captures recorded distinct hover and
selection cues on World, workspace numbers, Pause controls, travel
cards and the map. Restarting the idle timer twice left Keep awake on.
The accelerated check recorded lock requests in place of locking the
owner’s session. The later lid test verified physical suspend. On 21 December,
the [Log Out check](engineering/acceptance.md#keep-awake) on a private
ThinkPad display confirmed cancellation, expiry and a single quit request.
The generated unit checks cover the session dependencies. A fresh login
still needs the owner.

The owner reported two blocks behind the dashboard after `dacccd755`.
At `2873b357b`, all five [gaps between cards](engineering/acceptance.md#check-the-dashboard-edges)
showed the wallpaper at three display scales on the ThinkPad. The
workspace pills, calendar, World menu and Foot also dropped the noise effect.

The calendar reached main at `391a46e7c`. The ThinkPad ran the candidate
Niri and Home Manager files on a private 2560 × 1440 output. A clock
click and `Super+Shift+C` opened the panel. After Escape or a click
outside it, Foot received the next typed line. The installed Niri also
passed with the new calendar at 125% and 150%. The owner then
connected DP-3 and HDMI-A-1. Niri reported all three outputs at 1920 × 1080,
with the laptop at 125% and both external displays at 100%. After the
system update, the calendar held keyboard focus on eDP-1 and the two
external backdrop layers took no keyboard input. The running compositor
still used the previous binary. On 21 December the owner dismissed the
calendar across displays. All three layers closed. Confirm the same
application window keeps focus after dismissal.

The ThinkPad reported one volume notch as both 120 angle units and
15 pixels. The old calculation raised 50% to 51%. The bar now uses the
angle when available and keeps fractional scrolling. Regression checks
also cover a sink disappearing during navigation and opening a second
settings page on a different output.

The [gallery](../README.md) shows sixteen 2560 × 1440 PNGs and a
3840 × 2160 Plymouth title from `3b52d9d8d`. The [capture notes](../dev/README.md#desktop-captures)
distinguish fourteen private Niri views on the ThinkPad, a lock-screen
capture, an SDDM preview and the Plymouth renderer frame. The
[installed lock test](engineering/phase-11-session-validation.md#direct-x86-64-lock-readiness)
at `a4dc5085a` remains earlier evidence for PAM and the marker.

The x86-64 workstation now groups each Home Manager program under [config](../config/). The public flake keeps the workstation aliases and machine template. The guest configurations have retired. Development checkouts can [link their own harness instructions](../dev/README.md#local-agent-instructions).

On 16 December, the launcher tests began driving the real Command Menu at three scales. Both lock rename failures now have recovery tests. The first Linux run caught a half-unit difference between text centers. The test now compares the clickable rows. The [launcher checks](engineering/acceptance.md#launcher-and-package-checks) cover app selection, pointer input, sound and system updates. The [ThinkPad inventory](engineering/t14-hardware-discovery.md#6-installed-workstation-on-16-december-2026) records the pre-launcher installation. No new desktop was activated on the laptop.

Local main received the launcher and package actions at `bfb43680d`. In the installed x86-64 guest, Foot opened by name and Escape returned focus to the original terminal. At `84a7f2f88`, typing `nix` on the first visible prompt opened Packages. Cancelling the search picker returned input to the original terminal. In a separate run, keys sent before the prompt appeared never reached Qt Quick. Keep both timings in the [release checks](engineering/acceptance.md#launcher-and-package-checks).

The first calendar candidate moved from December 2026 to January 2027 in the x86-64 guest and returned input to Foot on Escape. Review caught two gaps in that run. Confirming today froze the date after midnight, and the backdrop covered only one display. The [calendar checks](engineering/acceptance.md#clock-calendar) now cover both cases. Two offscreen regressions failed before the midnight fix and passed after it.

- At `a4dc5085a`, the Fastfetch emblem sat one pixel below the center of the nine text rows in Foot and attached tmux at 100% scale. Its center was 23.5 pixels above that midpoint at `5e8cacfbf`. [tmux 3.8](https://github.com/tmux/tmux/blob/3.8/screen-write.c#L2945-L2952) advances past the image. The launcher accounts for the extra row on a plain `fastfetch` invocation. Redirected output was free of terminal escapes.
- Historical VM evidence covers 30 browser-free memory samples over three VirGL boots. Stock medians come from 20 samples on two boots. Stock idle medians were 723,876 KiB at `7716bbccb` and 721,732 KiB at `b99aa012a` (lowest sample 721,520 KiB). Stock active-core medians were 791,612 KiB at `7716bbccb` (peak 791,688 KiB) and 776,616 KiB at `b99aa012a` (lowest sample 775,988 KiB), with zero swap. The `MALLOC_CONF=dirty_decay_ms:0` trial on `7716bbccb` was rejected due to a 12 KiB `MemTotal` mismatch and negligible memory shift. In the separate idle-CPU windows, usage was at or below 1% on one boot per revision. It measured `0.804%` over 60.39 s at `7716bbccb` (collector-flagged) and `0.986%` over 60.34 s at `b99aa012a` (one 15 s sub-window at `1.030%`). A clean repeat is still owed. For reload behavior, `post-7716bbccb9aa-replay-140956/watcher-live-candidate.json` passed all 14 nested Niri cases in the installed guest. That includes `same-mtime atomic main replacement` (155.7 ms), contrasting with `no-event` on baseline `8ad06a11b`. It recorded 0 switches in a separate 15.013 s quiet window. Post-workload watcher windows recorded 0 switches over 61.1 s (`7716bbccb`) and 60.98 s (`b99aa012a`). Physical ThinkPad T14 Gen 2 measurements remain separate.
- Local main passed all eight checks after `56d3397ce` and `7a7938563`. All 1,477 stock system paths, NAR hashes, sizes and references at `56d3397ce` matched `1fadaaba3`. The serial guest needed a guest-only Plymouth option to show four 2560 × 1440 splash frames. SDDM restored focus and accepted the fixture login.
- At `b99aa012a`, [the split File Roller derivation](../pkgs/file-roller.nix) omitted `nautilus-51.1` and 21 exclusive dependencies. That saved 21 paths and 73,698,624 NAR bytes on stock (73,698,816 NAR bytes on guest). It retained `libnautilus-extension-51.1`, `.desktop`, `ArchiveManager1` activation, all 106 locale catalogs, and installed ZIP and TAR Unicode round-trips. The repeated browser-free run showed no measurable memory difference (one boot per side) and 0 watcher switches.
- [Commands on two displays](engineering/phase-11-session-validation.md#commands-on-two-displays) passed at `1fadaaba3`. One action switched only the 125% secondary. After unplugging it at 150%, the keyboard switched the remaining primary. The [physical lid test](engineering/t14-hardware-discovery.md#docked-lid-and-locked-resume-on-21-december-2026) passed on 21 December.
- Python 3.15 decoded a nested inbox that 3.13 rejected. A send could then replace the entire inbox. Sends and acknowledgements now preserve extra fields and unrecognized rows. They leave the file untouched if a nonempty inbox has no readable messages, nesting exceeds 64 containers or the encoded file would exceed 4 MiB.
- The inbox reserves room for delivery status before prompting a peer. The CLI reports the reason for queueing. New entries on disk keep only `queued` or `delivered`, so a long diagnostic cannot leave a notified message queued for a second wake.
- The electronics builder rounds the standing-wave coordinates explicitly to preserve the checked-in page across Python 3.13–3.15. No generated page changed.
- Local main passed all eight checks after integrating `1fadaaba3`. The installed x86-64 guest exposed 107 shortcut rows across ten topics. Reopening the guide restored focus to the first topic. The 18 placement checks covered Pause, full-width windows, pairs, scrolling in both directions and thirds at 100%, 125% and 150%.
- In a nested x86-64 software session at the same revision, Screenshot returned the expected red pixel. Cancelling source selection left no video node. LibreWolf received changing, upright 2560 × 1440 frames. Closing the stream ended the track and removed its node. The same portal process remained active. Capture directly from the physical monitors remains untested.
- The [retired C shell and greeter](../dev/experiments/kh-native-shell/) moved out of the stock package directory. All nine files are unchanged. The policy check now catches references to the retired shell in package definitions and checks the installation template and development shells for superseded compositors.
- [Quickshell](../config/quickshell/default.nix) lists each of its ten QML sources once. The module saves 341 source bytes. Nix 2.34.9 evaluated the old and new trees as `path:` flakes to hold revision metadata constant. Both x86-64 aliases retained the Home Manager and system derivations from `1fadaaba3`. Clean Git builds embed [their own revision](../flake.nix) and can differ. All 15 shell entries matched, including Niri's adapter, the status files and the palette. Removing Shotlock failed the [deployment check](../dev/nixos-checks.nix).
- Home Manager uses the [patched Nixpkgs package](proposal/architecture-proposal.md#3-release-and-inputs) for Quickshell. Removing the unused standalone input kept the Nixpkgs and Home Manager locks unchanged. The offline lock refresh left the file byte-identical. Both [closures](engineering/resources.md#installed-package-closure) contain the same Quickshell build.
- Pause could confirm a replacement audio device by name at `c7d4fc1ac` and implicitly pick the first available device at `6b2750892`. At `1fadaaba3`, two synthetic microphones called `Replay Mic` appeared as `[60]` and `[62]`. After disconnecting the highlighted input, its replacement reused the name and ID. Pressing Enter kept `[62]` active and left the reselection prompt visible. The separate Qt 6.11 tests covered both directions and three scales.
- Local main at `8ad06a11b` passed all eight checks after integration. The [browser-free x86-64 run](engineering/resources.md#browser-free-x86-64-measurement) exceeds both the memory and idle CPU limits.
- On that build the installed x86-64 session passed the solo, split, scrolling and thirds checks at 100%, 125% and 150%. Holding the close shortcut left the second terminal open. The installed USB reader accepted an x86-64 marker and rejected a missing path and an AArch64 marker on a private FAT image.
- On 14 December the owner booted a Kali USB stick with `kh-boot-usb --reboot` on the ThinkPad installed at `a2de76636`. The journal records the request at 17:18:24 UTC and NixOS starting again at 17:21:19. Afterwards `BootNext` was unset, `BootCurrent` was Limine's `0000`, and `BootOrder` was unchanged.
- Two reviewers found that Quickshell 0.3.2 treated `Audio/Source/Virtual` as untracked. A compiled check of the [upstream classifier](https://github.com/quickshell-mirror/quickshell/blob/v0.3.2/src/services/pipewire/node.cpp#L125-L141) reproduced the failure and passed all seven cases with the patch. The installed shell found one of the two sources at `8ad06a11b` and both at `1fadaaba3`.
- At `1fadaaba3` the installed Pause → Audio controls switched inputs, raised and lowered gain, and toggled mute without changing playback. `Super+Alt+M` muted and unmuted the current microphone. The guest did not exercise the hardware microphone key or a physical headset.
- Microphone gain and mute still changed a duplex node after switching the default speaker. The regression test reproduced both writes. Pause now blocks both, even on a nondefault output. Both Niri mute keys use the same one-shot WirePlumber action. Simulated PipeWire nodes covered delayed readiness. The offscreen menu passed keyboard checks at 100%, 125% and 150%.
- Two reviewers reproduced input gain and mute changing an aliased playback sink at `5df49e30e`. Pause now checks audio roles and leaves shared controls untouched. Simulated tests cover a configured playback monitor and a duplex node with independent and shared defaults. Check the standalone microphone keys against these cases too.
- The shortcut guide kept the second topic after reopening inside Pause at `c30ce25c9`. At `8ad06a11b`, the installed replay checked all 107 shortcut rows across ten topics, reopened at the first topic and restored focus. It also verified media and notification actions. BlueZ and the VPN were inactive.
- Wi-Fi now reports connection success even if the next list request times out or returns invalid data. It clears the stale rows. Simulated replies and `r` restored the same rows and pixels at all three scales. The first message used a glyph missing from the installed subset. The replacement passed the [font check](../dev/tests/test_recollection_stock_typography.py).
- On x86-64, `c9ff3fa4c` checked the actual Limine and USB launchers from `c30ce25c9` and reproduced the 34,510-byte system total. Qt 6.12 passed the four countdown cases. The two new assertions caught shortened durations separately on Qt 6.11.
- The [production closure](engineering/resources.md#installed-package-closure) at `c30ce25c9` included 1,475 paths. Investigate File Roller's Nautilus dependency before changing archive integration. Keep both FFmpeg variants until every consumer has a tested replacement.
- The [browser-free RAM check](engineering/resources.md#whole-system-acceptance) now rejects missing process names and overlapping memory sweeps. Seven regression cases failed against the old checker. All 23 focused tests passed after the fix. Three x86-64 replays still exceeded the ceiling.
- The Linux Qt 6.12 check caught a clipped Ryzen 7 PRO 7840U label at `26e3aa13a`. All three scales reproduced it. Removing the [line cap](https://doc.qt.io/qt-6/qml-qtquick-text.html#maximumLineCount-prop) lets Qt fit the text to the card height. All 21 Linux cases then passed with KHData. The 21 macOS comparison images stayed identical. The check now gives Fontconfig a writable cache inside its build directory.
- Local main at `b684907f8` passed all eight checks before and after the browser-free RAM limit landed. The desktop still exceeds the limit.
- Pause now queries [iwd's network state](https://kernel.googlesource.com/pub/scm/network/wireless/iwd/+/master/doc/network-api.txt) once after a successful connection. The previous menu could leave the old network marked as connected. VPN 状態 identifies the service state. Simulated replies and the Japanese text passed three Qt 6.11 offscreen scales. Installed-session and physical radio tests are pending.
- The [deployment checks](engineering/sizecoding.md) reject ambiguous Limine settings and incomplete Journal and font counts. Eight regression cases failed against the earlier recipes. All 19 focused tests and the `c30ce25c9` x86-64 builds passed. Ten additional launcher mutations exposed the quoting and command checks fixed at `c9ff3fa4c`.
- The [direct x86-64 region test](engineering/phase-11-session-validation.md#direct-x86-64-region-capture-on-december-12) at `eb18b2e61` confirmed all 2,011,295 pixels and the protocol used by grim 1.5.0.
- The notification and situation countdowns now handle their own expiry. Pause shares label styles and constructs the 107 shortcut entries when the key map opens. The three QML files shrank by 1,512 bytes at `bdc7fec86`. The Qt 6.11 fixtures counted two fewer timers and all 60 frame comparisons matched.
- [Six x86-64 boots with two matching displays](engineering/resources.md#two-matching-displays) showed Quickshell PSS falling by 15,100–18,132 KiB with wallpaper sharing and 14,519–16,584 KiB after reconnect. Whole-system changes varied. The earlier Qt 6.11 comparison matched all 54 frames across mixed resolutions, personal overrides and fallback after a decode error.
- The greeter shares a label layout across its username, password and session rows. The two text fields share their styling. The boot module shrank from 24,439 to 23,157 source bytes. All 30 before-and-after Qt 6.11 captures matched across six viewports. All 48 keyboard cases passed, including field names, password masking, session choice and failed-login focus. This offscreen fixture uses a fake login service. Repeat on packaged SDDM.
- The direct x86-64 guest at `eb18b2e61` kept one Niri process through ten display states. With the 1440p output at 100%, the second 1080p output reported 1536 × 864 at 125% and 1280 × 720 at 150%. Keyboard focus moved to the second screen, Pause followed unplug to the first, and the wallpaper returned after off/on. The virtual connectors cannot establish physical lid, hub or panel behavior.
- The two text-only network rows no longer create hidden bars. The offscreen Qt 6.11 fixture counted 12 fewer objects per dashboard. All 40 settled-frame comparisons matched at 100% and 125%. The six workspace chrome sources total 37,018 bytes. System RAM needs a separate measurement.
- The GPU bar now clears as soon as its frequency reading disappears. Qt 6.11 reproduced 12–13 frame swaps on that transition and one with the fix at 100% and 125%. The visible animation still ran and the settled frames matched. The installed x86 guest exposes VirtIO. An i915 power measurement remains open.
- Yazi now requests bold directory names. Its [pinned dark rules](https://github.com/sxyazi/yazi/blob/v26.9.1/yazi-config/preset/theme-dark.toml#L240-L260) keep the same order and colors. Fastfetch uses the lighter information blue for its title. The macOS terminal tests retained the selected row styles, Re:Collection glyphs and 6,180-byte emblem. The installed x86-64 release at `a4dc5085a` uses a 6,331-byte emblem. The current [Yazi](images/yazi-x86.png) and [Fastfetch](images/fastfetch-x86.png) captures show the later ThinkPad build.
- The MP gauge now responds when free memory crosses 15% even if its rounded length stays the same. At three display scales the Qt 6.11 replay changed from 27 paints to zero for the empty CPU arc. The text still updated. The active 68% CPU frame matched the earlier image pixel for pixel. Whole-system savings remain unmeasured.
- The first dashboard wrap fix addressed 12 clipped cases on Qt 6.11 for macOS. Check the clock, Japanese lettering and terminal edges at native size before accepting a change to projection.
- The installed `eb18b2e61` guest drove a 2560 × 1440 output directly with Niri on VirGL. All ten browser-free observations exceeded 524,288 KiB. Peak use reached 725,596 KiB idle and 789,064 KiB with core tools. The separate LibreWolf run peaked at 1,251,812 KiB. Swap stayed unused. The [physical three-display run](engineering/resources.md#thinkpad-three-displays-17-december-2026) used a later installation.
- The [RAM check](engineering/resources.md#whole-system-acceptance) rejected a copied idle trace, reversed workloads, a short sampling interval and a change in total RAM. All four previously passed.
- The x86 guest built the patched Niri 26.04. The packaged editor at `8edfc9436` loaded the palette and parsers, received the Go diagnostic and cleared it after saving. The isolated mpv test played, paused and changed tracks in both directions. The [ThinkPad replay](engineering/phase-11-session-validation.md#thinkpad-shortcuts-and-motion) later exercised both sets of desktop media keys.
- The generated boot module at `9c78e6188` measured 21,829 bytes including the Limine installer and configuration. The VPN switch measured 3,353 bytes and the USB wrapper and Python program together measured 10,476. The x86 network listener executable was 14,432 bytes.
- The x86 guest at `eb18b2e61` passed strict flake evaluation and all 12 deployment size groups. The largest was Quickshell at 63,702 bytes. The screen-sharing prompt passed Fuzzel validation with UTF-8 enabled for the check.
- Each of the 107 Key Map rows now stores a shortcut and an action separately. The old parser split a test key containing two spaces. Qt 6.11 offscreen checks matched all 87 frames and layouts across seven viewports. The held Tab strip and the ten topics still need the installed Wayland focus check.
- Keep [memory tuning](engineering/resources.md#whole-system-acceptance) open until all five idle and all five active core measurements stay within 524,288 KiB with the browser closed. Report LibreWolf separately. The checker rejects a 524,289 KiB peak in either required workload even with a passing median.
- Local main at `4227a5156` passed the eight checks before and after integration. Local and remote main matched when checked on December 12. The earlier [application layout](../config/) at `aba55be01` retained the system derivations for both the ThinkPad and the alternate-user profile. Keep disposable x86-64 runs separate from the public flake.
- The `home-quickshell` source shrank from 64,994 to 64,270 bytes before the held shortcut strip brought it to 65,255 at `6df0920bf`. Nine offscreen Qt 6.11 frames matched at 80%, 100% and 125%. With three windows and no lock, ID reads fell from three to zero. Changing the selected target three times caused zero new gauge repaints instead of three. Repeat on the installed desktop before attributing any system memory or power change.
- Local notification tests cover replacement, expiry, lock, Do Not Disturb and explicit command priority. Verify a real default action from the visible notification with the installed shell.
- The UTF-8 picker check and [installed x86-64 portal replay](engineering/phase-11-session-validation.md#installed-x86-64-portal-replay-on-december-12) passed at `eb18b2e61`. Escape produced no stream. A new selection delivered changing upright frames and left the same backend active after Stop. Check the portal backend protocol, nested shell warnings and shutdown timeout on the final package.
- Command and Pause expose the selected row to accessibility clients. Verify both selections and restored focus in the running shell.
- Main includes the [workstation template](guides/installation-and-provisioning.md#adopt-the-desktop-on-minimal-nixos) at `558293f0c`. All eight checks passed before and after integration. It evaluated with an alternate login, ext4 root and a separate EFI partition. Both missing-input checks fired. Re-evaluating offline preserved the lock and system derivation. Interactive login on that profile remains untested.
- Main includes the [ThinkPad power policy](engineering/resources.md#thinkpad-power-policy) at `3b5dd2fad`. Both x86-64 aliases evaluated to the same system derivation. Eight checks passed before and after integration. Physical power and latency measurements remain pending.
- The USB picker carries the firmware entry number and contents across confirmation. The Qt fixture retained focus and accepted Enter to retry a failed scan at seven viewport sizes. The [ThinkPad checks](engineering/acceptance.md#one-time-usb-boot-checks) used the packaged `lsblk` with a synthetic USB.
- The corrected `DISK-SEQ` field distinguishes reattachments at the same path. Simulated device replacement, firmware entry changes and competing selections stopped before a conflicting one-time write.
- Qt 6.11 now computes rates without `trimStart`. The ThinkPad panel showed 25 KiB/s for the test interface. With simulated services, Pause and Play kept the second player, and disk usage refreshed while active. A two-output fixture kept Next World on the menu’s display. Verify those operations on the installed multi-display session.
- The Qt fixture at `c6170f392` confirmed a single recovery after a network listener failure and no restart during lock. Check the Intel counter when the display card is second. On a secondary display, Commands must open on the bar that was pressed and use its scale.
- The Key Map now covers ten topics. In Qt, Ctrl+Right had changed volume and Alt+Esc had dismissed Pause. The corrected handlers passed the fixture along with inbox Ctrl+Delete. Verify keyboard focus and playback against the active MPRIS player in the installed session.
- On the installed x86-64 guest at `eb18b2e61`, Niri centered the second tile while the first was still shrinking. Half of Yazi stayed offscreen even though both columns reported the correct width. A temporary [edge alignment](https://niri-wm.github.io/niri/Configuration%3A-Layout.html#center-focused-column) change at 2560 × 1440 put both 1033-pixel columns in view. The measured gap beside the dashboard fell from 528.5 to 7.5 pixels. Fastfetch and LibreWolf each filled 2075 pixels when alone. Repeat the capture on the rebuilt configuration, including fractional scaling, a third column and fullscreen.
- The dashboard now keeps its right gutter and rounded corners clear. The old full-height window painted the margin navy. A second opaque plate surrounded smaller selections. The [ThinkPad checks](engineering/acceptance.md#dashboard-and-multi-display-checks) compare against the panel-hidden desktop and cover all seven individual sections. The older [workspace capture](images/workspace-x86.png) predates the transparency fix. Verify each reading with the corresponding service.
- Qt previously warned that the dashboard’s custom `palette` overrode an inherited property. `WorkspaceStatus` switched to `theme` at `8ad06a11b`. The [menu and dashboard checks](engineering/acceptance.md#dashboard-and-multi-display-checks) on the ThinkPad found no palette override warning at 100%, 125% or 150%.
- In the [private ThinkPad session](engineering/acceptance.md#network-route-changes), the dashboard cleared a lost route and discarded the previous interface’s rates. The top bar followed the speaker, volume and mute with Pause closed. It kept working with the dashboard hidden. The lock marker stopped the route listener in a separate test runtime directory. Confirm actual device changes and the full lock cycle in the installed session.
- [Greeter keyboard checks](engineering/acceptance.md#greeter-focus-and-first-browser-launch) at 1080p and 1440p showed the highlight on User with no saved account and Password for a returning account. The owner confirmed the [startup artwork](engineering/acceptance.md#limine-menu). Verify focus and keyboard login at the installed greeter.
- [Three connected outputs](engineering/t14-hardware-discovery.md#8-three-displays-and-peripherals-on-17-december-2026) reported their scales on the ThinkPad. Long mode lists passed the Pause regression. The [Intel video check](engineering/t14-hardware-discovery.md#intel-graphics-and-shared-defaults) found and removed a duplicate driver request. Switching audio to an external display still needs a listening test.

- Main includes the supported Limine installer at `5c1c433a4`. The installed x86-64 VM booted the normal graphical system, the recovery entry with only the multi-user target, then the original graphical generation. The flake rejected a forced legacy installer. [Release checks](engineering/acceptance.md#workstation-release-compatibility)
- At `55a24e1999`, GTK 4 still reported event sounds enabled and the `freedesktop` theme. At `1fadaaba3`, the [installed application checks](engineering/phase-11-session-validation.md#installed-application-appearance) confirmed dark settings and disabled event sounds in both GTK versions, a visual-only Foot bell and the stock wallpaper on first use. [GTK settings](https://docs.gtk.org/gtk4/property.Settings.gtk-application-prefer-dark-theme.html) · [GTK CSS](https://docs.gtk.org/gtk4/css-properties.html) · [Sound requirements](proposal/kingdom-hearts-visual-design.md) · [Foot settings](https://codeberg.org/dnkl/foot/src/tag/1.28.0/doc/foot.ini.5.scd#L538-L572)
- The SDDM 0.21.0 [Qt session selector](engineering/acceptance.md#desktop-interface-checks) changed sessions with Down in test mode. Check the session that actually starts and navigation past unavailable power actions during the installed login test.
- The VPN switch and Pause Menu use the compatibility spelling for [systemctl list output](https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#--legend=BOOL). Verify both queries with systemd 262.2.
- The [desktop interface checks](engineering/acceptance.md#desktop-interface-checks) verified the LibreWolf toolbar and selected tab colors in both tab positions. Track BlueZ lookup and portal registration diagnostics separately from the first-launch cache message.
- Holding the close or toggle shortcut can repeat a single action. Check held keys as well as taps, and match the README to Pause Menu and Journal navigation.
- The pinned Niri 26.04 capture path uses [deprecated wlr screencopy](https://gitlab.freedesktop.org/wlroots/wlr-protocols/-/blob/master/unstable/wlr-screencopy-unstable-v1.xml). Verify its replacement with the ordinary picker, correctly oriented changing frames, stream removal and a surviving backend.

- Follow the owner-approved [1440p layout and scaling requirement](proposal/kingdom-hearts-visual-design.md#1440p-layout-and-scaling) in every harness. Finish the workstation configuration and comparable resource validation before unrelated queue work. Use the [three base design references](proposal/kingdom-hearts-visual-design.md#desktop-look-and-feel-references) and keep Quickshell in the working desktop during resource optimization.

- Codex owns `stock-native-curvature-release`. Independent reviewers approved the exact source at `55a2d17544e4fe35f17b3a68eeff1afd30396494`. The pinned compositor built on the shared x86-64 guest and passed 193 tests. The exact candidate booted in that guest and displayed the stock 1440p greeter.
- The first projection comparison used winit's `Flipped180` output and exercised the flat path in both runs. A follow-up nested x86-64 software build used the `Normal` output transform with the production projection code. At 2560 × 1440, 9,507 pixel samples had a mean error of 0.085 against the expected projection of the flat capture and 0.903 against the unchanged flat capture, on a 0–255 channel scale. All 308 sampled bezel pixels matched. The projected Yazi capture showed curved window edges and the Re:Collection file icons. Stock KMS output, the corrected stock replay, projected portal checks, live README captures, and matched resource measurements remain open.
- The installed x86-64 replay opened the Command Menu with and without a target, opened the Pause Menu, and restored window focus on dismissal. Quickshell logged visibility binding loops. An isolated comparison in the same guest opened and closed both menus through Quickshell IPC. Both versions opened the Pause layer after the Save Point call. The baseline logged the loops. The corrected QML from `97c0d0a97` ran without those warnings. The original keyboard replay stopped after the Save Point keypress. The corrected stock keyboard and capture checks remain open.
- Task ownership applies to the claimed files and acceptance criteria. Peers can continue independent work under their own claims. Run `python3 -B tools/coord.py status` for the current owner and durable checkpoint of each active task.
- Cross-worktree checkpoint discovery integrated at `c267dd8809ea4d3742dfb5990598389cc70cbadd` after independent review and integration checks.
- VM capture passed the AArch64 Screenshot and ScreenCast checks. The patched x86-64 LibreWolf replay delivered changing frames and removed each stream node across two sessions. The later ThinkPad replay used private displays.
- The installed stock x86-64 replay at `8058513f5` locked and unlocked through the managed swaylock unit. The default dorsal pointer was visible in the nested Niri session. The lock marker test passed on x86 at `89c5aa8fa`.
- In the same software-rendered stock candidate, LibreWolf and an independent PipeWire receiver displayed changing 2560 × 1440 frames. Each stream node disappeared when its session closed. Both runs kept the backend process active. The native receiver confirmed the inverted frame pixels and their matching `Flipped180` metadata. The later Intel run used a nested output. Direct capture on a physical monitor remains open. [Portal evidence](engineering/phase-11-session-validation.md#stock-x86-64-frame-orientation)
- In the stock x86-64 app replay, Yazi, Neovim, and tmux appeared at 1440p. The first Shotlock pass missed the selection keys. Waiting for the Wayland keyboard focus event let the next replay gather Yazi and Neovim into the Engineering workspace and restore editor focus. The 1440p capture still needs a visual check that waits for the panel to render. LibreWolf's Journal home page did not reach the expected window title before the replay timed out. The next run records browser startup and continues with notifications and fractional scaling if the Journal check fails.
- The original keyboard report covered launch shortcuts and selected application defaults. The expanded config adds editor, pane, and file-manager tab bindings, Journal search focus, direct Pause tabs, and movement between workspaces and monitors. Local tests exercise Neovim and tmux directly and check the Journal and Pause key handlers. Replay the new bindings from the installed x86-64 session before declaring keyboard coverage complete. Check audio routing, Wi-Fi, Bluetooth, and Tailscale with their actual devices and services.
- The installed x86-64 Niri candidate `1a3c3d85f` placed three windows in adjacent columns and reserved 469 of 2560 pixels for the dashboard. The `21afb8ef3` replay verified keyboard column controls and captured an opaque dashboard while a red test window extended behind it. Modified wheel delivery remains unverified.
- The installed x86-64 replay at `21afb8ef3` confirmed that Foot received the configured Fastfetch SIXEL byte-for-byte and that redirected output contained no terminal control sequences. The Yazi capture showed both tabs after `Ctrl+t`, with the file-manager window retained after `Ctrl+w`. The replay also captured the direct Pause Audio, Network and Bluetooth tabs. Controls backed by physical devices remain to be checked.
- Main includes the four Yazi tab bindings and their README entry at `497447913`. The terminal change is on main at `15e3f9b99`. The installed `d00922edb` x86-64 guest rendered the Fastfetch emblem in Foot and in an attached tmux 3.8 session. Redirected output remained text-only. An earlier immediate tmux launch missed the emblem before the client was ready. [tmux 3.8 terminal features](https://raw.githubusercontent.com/tmux/tmux/3.8/tmux.1)
- Main includes fifteen additional Neovim actions at `d02f1937e`. They passed keyboard dispatch with the installed profile and pinned Neovim 0.12.6 in the x86-64 guest. The same bindings also passed in Neovim 0.12.7 on macOS. [Pinned Neovim search defaults](https://raw.githubusercontent.com/neovim/neovim/v0.12.6/src/nvim/options.lua)
- The `894dfe4c0d03` x86-64 guest verified the volume-up and mute shortcuts against an emulated audio sink. [Audio replay](engineering/phase-11-session-validation.md#volume-and-mute-on-an-emulated-x86-64-output)
- Main records the [ThinkPad ACPI finding](engineering/t14-hardware-discovery.md#acpi-thermal-zone-error). The owner verified [Kali USB boot and return](engineering/t14-hardware-discovery.md#5-read-only-live-usb-verification) on 14 December. Later USB tests used simulated firmware.

- The consumer repository layout is on main at `7837b7da5`. The README uses design previews for the curved workspace and the Yazi close-up. Replace those previews with the installed x86-64 captures after visual inspection. Stock Yazi and Foot include the Re:Collection icons, transparency, and grain from `45af212a3`.
- The dorsal pointer roles are on main at `7d793637d`, and the shared 32-logical-pixel default is on main at `7baa85e4d`. The x86 Nix build verified both Xcursor files at four sizes. The Pause and Command menus retain the sideways Re:Collection selection glove. [Pointer specification](proposal/kingdom-hearts-visual-design.md#2-exact-typography--televo-recollection-asset-map)
- The memory audit fix at `2d52934e4` reports cache, buffers, and the process sample count separately from system usage. The kernel and process counters remain separate when comparing current resource use. [Resource measurements](engineering/resources.md)

- Main contains the reviewed Claude restack at `965cd5376` and the Codex wake and passive quota fixes at `8db09901d`. All seven restack tasks have exact integration records. The current interactive Codex thread's one-shot launchd job is registered for its next reported quota reset. Automatic activation still depends on the matching quota checkpoint and the loaded goal state.
- Main extends the owner's temporary allowance to all eligible model routes at `d7139a9c7`. All eight exact-candidate checks passed with Python and Node deprecations treated as errors. The owner waived independent review for this week. The usual thresholds return at 23:18:55 MYT on 2026-12-13. [Quota policy](engineering/model-routing.md#shared-availability)
- Main enforces fatal Python and Node deprecations during candidate validation at `06b514628`. The disposable x86-64 guest passed `NIX_ABORT_ON_WARN=1 nix flake check --all-systems --no-build --no-write-lock-file` on `72c0e3621` using Nix 2.35.6. The check evaluated each declared profile. Main removed LibreWolf's old shutdown preference at `092956001` and retains the current cookies-and-storage setting. The Journal opened from its configured home page and from `Super+J` in the guest. Filtering `display` selected the display entry and Enter opened the reference document. The URL clipboard check timed out. [Contributor checks](../dev/README.md) · [Mozilla shutdown sanitizer](https://searchfox.org/firefox-main/source/browser/modules/Sanitizer.sys.mjs)
- The settled 1440p x86-64 nested guest used a median 933,900 KiB of system RAM and zero swap. Quickshell's median PSS was 338,421 KiB. The guest's process and system CPU counters did not reconcile. [x86-64 memory sample](engineering/phase-11-session-validation.md#x86-64-software-rendered-idle-at-1440p)
- The scaled Japanese greeter reached main at `4d2f6963a`. The disposable x86-64 system authenticated through PAM. Power-control actions and multiple-session selection still need installed checks. [Current English sign-in preview](images/sign-in-x86.png)
- At `2fa4c4a5c`, the pinned guest Nix evaluated nine x86-64 development shells. The [latest results](#latest-results) cover all 13 on the ThinkPad.
- Main creates the per-output workspace bar and dashboard after loading the palette at `a9878cf51`. The installed 1440p x86-64 replay reported no undefined-palette warnings in those surfaces. The workspace tabs, sampled dashboard background, and sampled wallpaper matched the earlier settled capture pixel-for-pixel.
- The stock x86-64 candidate `26b9308f6` installed on Btrfs, booted through Limine, applied Home Manager and authenticated at the 2560 × 1440 SDDM greeter. Niri created its Wayland and IPC sockets on the authenticated seat. The VM's software EGL device cannot produce stock KMS scanout. Validation on the physical ThinkPad remains open.
- Niri is the sole active compositor. Quickshell remains part of the stock desktop. [Decision 0018](decisions.md#0018--compositor-selection-d18--niri-non-negotiable-4-pillar-acceptance-gate-and-design-before-build-gate-approval-accepted-by-owner-2026-12-04)
- The [release compatibility gate](engineering/acceptance.md#workstation-release-compatibility) requires an upstream documentation check for each configured component and treats deprecations as release failures. The 2026-12-09 audit found that the pinned system's wlr capture backend differs from the GNOME backend recommended by Niri and the pinned NixOS Niri module. Keep the backend comparison open until the normal-transform replay covers the picker, changing frames, and teardown. [Niri ScreenCast guide](https://github.com/niri-wm/niri/blob/main/docs/wiki/Screencasting.md), [pinned NixOS Niri module](https://github.com/NixOS/nixpkgs/blob/c555305170f8bdcc9d420912c04cdf3d6d61d08c/nixos/modules/programs/wayland/niri.nix)
- The current upstream guides confirm the Yazi tab actions and Fastfetch's raw SIXEL format with explicit logo dimensions. Niri documents automatic internal-panel switching when the lid moves, and systemd documents when `HandleLidSwitchDocked` applies. The ThinkPad restored its mixed-scale layout after both lid reopening and dock reconnection. [Yazi keymap](https://yazi-rs.github.io/docs/configuration/keymap/#tab_create), [Fastfetch logo options](https://github.com/fastfetch-cli/fastfetch/wiki/Logo-options#raw), [Niri switch events](https://niri-wm.github.io/niri/Configuration:-Switch-Events.html), [systemd logind](https://www.freedesktop.org/software/systemd/man/latest/logind.conf.html)

The [editor check](../dev/tests/editor.lua) also covers defects seen during
debugger validation. Accepting the arguments prompt now preserves each
configured argument, including empty strings. Overriding arguments keeps
project inputs, and pressing the shortcut while stopped keeps the program
paused. GDB reads an absolute
program's symbols before the first breakpoint so the console does not
report a missing source file for a valid launch.

### Workstation delivery order

1. Finish the ordinary stock user paths for boot and recovery, PAM and locking, session and power, accessibility, both input methods, displays, audio and video, Wi-Fi, Ethernet, Bluetooth, VPNs, and the approved desktop and applications. Use private sessions on the Intel ThinkPad for keyboard and pointer testing. Leave activation, reboot, enrollment and the active desktop to the owner.
2. Optimize on matched x86-64 workloads and quality profiles. Measure CPU, memory, storage and I/O, GPU and media, wakeups, latency and power. Preserve responsive input, dynamic shell behavior, motion and fidelity as resource costs fall. [Resource measurements](engineering/resources.md)
3. Continue the library after the desktop functionality and optimization gates. Preserve existing library work and any independent reviewed deliveries.

### Review queue audit on 21 December

At `f9dab7789`, 41 old Codex review requests referred to 36 commits.
Codex withdrew 30 superseded requests and recorded a reason for each.
All 41 tasks kept their original candidate and checkpointed status.
Eleven needed fresh candidates on current main.

Two of those requests, `defed8bf3` and `8b97db983`, concerned claims
and integration. The [coordinator](../tools/coord.py) now checks the
claimed revision against main and reads the constitution from that
commit. It checks the history of each candidate against other tasks
before and after validation. [Git tests](../dev/tests/test_review_gate.py)
cover a late checkpoint, blocked reviews with and without reports,
a changed approval report and tasks that share a commit. A block
without a report keeps the candidate in the review queue. Carrying
approval to a byte-identical rebase preserves each task's review
requirement on the original commit. A new approval on the rebased
commit also preserves the group when its checkpoint names the original.
During a merge, Git hooks can read the atomic snapshot with
`coord.py status`. A hook that inherits the coordinator's
`GIT_REFLOG_ACTION` fails immediately if it requests a lock held
by the merge.

The [Claude status line](engineering/telemetry.md#claude-status-line)
now preserves the original expiry and local charges on a redraw.
This recovers the fixes from `c4e71988c` and `9d400b8e9` for the
current coordinator. The mock replay sent no work requests.

**P0 peer wake.** The [sender](engineering/telemetry.md#peer-wake-submission)
used to rely on quota checked before pane discovery. A simulated late
block still produced one prompt. Rechecking under the registry lock
reduced that count to zero. Twelve races with eight senders produced
one prompt each and preserved all 96 inbox messages. Review found a
second gap during the final quota calculation. The sender now checks
the deadline after that calculation. A new shared reading cannot
extend a recipient's recovery proof. A 121-second pause during a
simulated write used to consume the entire cooldown. The sender now
records the end of the attempt, including timeouts. The
[archived Antigravity checks](engineering/telemetry.md#antigravity-wake-coverage)
from `0dc49135f` still leave production wake coverage unverified.

**P0 Codex telemetry.** The [local reader](engineering/telemetry.md#codex-rollout-reads)
used to decode entire session histories. It now examines at most
2 MiB plus one byte per file and rejects unrelated event types and
quota buckets. In eight paired Mac trials, median peak RSS fell
from 104,176 to 26,560 KiB. Tests cover directory replacement, missing
primary windows, simultaneous readings with conflicting resets and
incomplete reads that hide shutdown conditions. Across 432 partial scans, all 2,592 attempts to
dispatch stopped before the mock transport. A separate two-session test still
accepted an unrelated thread's 80% reading over the project's 4%.
Route binding remains open.

**P0 registry preservation.** The [coordinator](../tools/coord.py) now
rejects `init --force`. At `9d2c8ca57` that option erased a test task,
reservation, checkpoint index, used permission and quota block.
Ordinary setup also replaced a link to a missing registry. Setup now
creates the registry only when the directory entry is absent.
[Regression tests](../dev/tests/test_coord_quota.py) cover both failures.
In a separate replay, 48 concurrent setup attempts preserved every byte
with and without an integration owner.

The [A13 review](egm/a13-review-20261221/consolidated_review_report.md)
also records the remaining transport, quota and generated-output gaps.
The original design needs revision before owner approval.

Reviewers can check the [live queue](engineering/autonomous-loop.md#loop-execution-cycle)
with `python3 -B tools/coord.py review-queue --owner <reviewing-peer>`.
Use your own peer name and look for rows owned by Codex. The command
omits your own candidates. Codex can check its tasks with
`python3 -B tools/coord.py status`. The revisions below identify local
work to recover.

| Area | Work to recover |
| --- | --- |
| Integration | Verify Pstack execution for the candidate (`e43fc36b5`). |
| Quota | Bind Codex usage to its session (`e388e456e`). |
| Library after desktop validation | Update the Niri notes (`9baad020a`) and Home Manager guide (`1b2cdd555`) for the current flake. Rework figures in chapters 03 and 06 (`f45980d1e`), 08 (`3257a9df4`) and 25 (`2ceb12371`) against the design checks and content floor. |

## Active ledger (2026-12-04)

| Task | Work owner | State | Next executable action |
| --- | --- | --- | --- |
| Phase 1: Canonical constitution, drift cleanup & deterministic enforcement (`tools/check_size.py`, `tools/check_policy.py`, `tools/coord.py`, `tests/`) | Gemini (Antigravity CLI) | **Integrated into `main` at `e84ac8fc5192b0200b49f504e97b7c21ffc1c3d8`** after fresh-context Goldfish sign-off (`7219c0a5`). Cross-provider review pending Claude/Codex reactivation. | Cross-provider audit when Claude/Codex reactivate. |
| Phase 2: Kingdom Hearts interaction architecture, MangoWM vs Niri comparative spec, recurring-failure record, and offline library guides (`wayland-desktop`, `systemd-network`) | Gemini (Antigravity CLI) | **Integrated into `main` at `851e0233433fe8f46e48e87686e9a305d520e523`** after fresh-context Goldfish sign-off (`1948e55c`). | Cross-provider audit when Claude/Codex reactivate. |
| Phase 3: Technical guides (`docs/guides/*`), comparative agent evaluation (`docs/engineering/agent-evaluation.md`), offline hardware/security notes, and Phase 2 NITs | Gemini (Antigravity CLI) | **Integrated into `main` at `ca1daf6eafe7eb4bc6e618890b71226136c5107e`** after fresh-context Goldfish sign-off (`84264d6b`). | Cross-provider audit when Claude/Codex reactivate. |
| Phase 3b: Codex `16:53` quota latch, QEMU NixOS evaluation route documentation, and Phase 3 doc NITs | Gemini (Antigravity CLI) | **Integrated into `main` at `cdf3732f5be4244e6ddc2ef6e82c23c8a5695b6d`** after fresh-context Goldfish sign-off (`6b3555c5`). | Cross-provider audit when Claude/Codex reactivate. |
| Phase 4: Enforcement regression fixes (5 deterministic gate & coordination fixes) | Codex (reviewed & integrated by Gemini) | **Integrated into `main` at `f6fbd2055595abda4e23de99777e803b7979d983`**. | Cross-provider audit when Claude reactivates. |
| Phase 5 (M0/M2/M3): Nix flake, QEMU VM host (`nixos` default), Kingdom Hearts theme palette, multi-VPN alternatives (`modules/system/vpn.nix` / `vpn-switch`), shared Quickshell UI, and equivalent Niri/MangoWM prototypes | Gemini (Antigravity CLI) | **Integrated into `main` at `a57f02e9bbdce5ef3819fac728245d4787b7e9a0`** after Goldfish sign-off (`85f7a74d`). | Cross-provider audit when Claude/Codex reactivate. |
| Phase 6: Sub-GiB MiB-scale idle RAM decision (`0015`) & full `library/` restructuring into top-level `library/<topic>-reference/` directories (removing `library/reference/`) | Gemini (Antigravity CLI) | **Integrated into `main` at `5a9acdc2d05cc8fd5ff4dd6cb07d250dc4e59508`** after Goldfish sign-off (`7ef2155a`). | Cross-provider audit when Claude/Codex reactivate. |
| Phase 7: MiB-scale memory tuning (`modules/system/memory.nix`), ThinkPad T14 Gen 2 profile (`hosts/t14/default.nix`), multi-arch flake outputs, and QEMU evaluation harness (`tools/qemu_eval.py`) | Gemini (Antigravity CLI) | **Integrated into `main` at `b298d1d75cac9e50a946f447590f5bf2ab0ae40b`** after Goldfish sign-off (`2630513e`). | Cross-provider audit when Claude/Codex reactivate. |
| Codex compositor IPC correctness (`codex-compositor-ipc-phase7`): U64 ID preservation, MangoWM `all-monitors` & locked config keys, Node.js QML adapter tests | Codex | **Integrated into `main` at `f450f953ca1970a1752cfd927a9b432fe3f89d68`** after Gemini cross-provider verification (44/44 tests, size & policy gates `ok=True`). | Merged into `agy`. |
| Phase 8a: Locked `flake.lock` + `pkgs.niri` fix (from `a6b8a733`), multi-arch `checks`, and Codex `21:53 +08:00` reset latch | Gemini (Antigravity CLI) | **Integrated into `main` at `a3a11e11feed2a47eeec3f4013c09e1fe86bd708`** after Goldfish sign-off (`8ba27373`). | Cross-provider audit when Claude/Codex reactivate. |
| Phase 8b/8c: Live HVF QEMU NixOS flake evaluation (`docs/engineering/qemu-eval-report.md`), HM warning fixes (`modules/home/shell.nix`), and doc polish | Gemini (Antigravity CLI) | **Integrated into `main` at `6e8c6cdf781c38dd715ab24cb4e3aee276197f68`** after Goldfish sign-off (`f13a68d5`). | Cross-provider audit when Claude/Codex reactivate. |
| Phase 9: Single-VM policy & enforcement (`D0016`, `tools/qemu_eval.py`), MiB idle/active RAM & Exact KH Visual Fidelity + OpenMono Nerd Font/Symbols (`D0017`), revised `architecture-proposal.md` (`B1`–`B7`, `M1`–`M24`), and `kingdom-hearts-visual-design.md` | Gemini (Antigravity CLI) | **Integrated into `main` at `1975fb84352d69fae614cfac84e4a5c527633c43`** after Goldfish sign-off (`7810fdf8`). | Cross-provider audit when Claude/Codex reactivate. |
| Phase 9b: Compositor decision (`D18 = Niri`), Non-Negotiable 4-Pillar Gate, & Design-Before-Build Gate sign-off (`Decision 0018`) | Gemini (Antigravity CLI) | **Integrated into `main` at `4bd169f80be3a32dbcc1ac7cbbc0830a72cd5849`** after Goldfish sign-off (`bb2af515`). | Cross-provider audit when Claude/Codex reactivate. |
| Codex Phase 10 cross-provider integration: single-VM lock integrity (`acfaeb4b`), memory acceptance (`ade3bbdb`), Phase 10 preflight (`43136cb9`), Pstack telemetry (`ae32a449`), T14 discovery (`a3ff7b1c`), and `coord.py` audit repairs (`d2d50ea4`) | Codex (reviewed & integrated by Gemini) | **Integrated into `main` at `a6301fcec5bbf60a34805b09fea478b36914c9e1`** (`57/57` tests, size & policy gates `ok=True`). | Merged into `agy`. |
| Phase 10a: Dual Light/Dark KH `palette.nix`, OpenMono Nerd Font/Symbols + `nerd-fonts.symbols-only`, Niri tear-free config, authentic KH Quickshell `CommandMenu`/`HudGauges`/`PauseMenu`, `B2`/`B4`/`M3`/`M4` hardening, Codex `2026-12-05 02:55` reset latch, and live HVF NixOS evaluation | Gemini (Antigravity CLI) | **Integrated into `main` at `2c8fad706b6981eb74f4e6cd733efbd4f7cf7130`** after fresh-context Goldfish sign-off (`73d5f562`). | Phase 10b live `vm-niri` benchmark complete. |
| Phase 10b: Disk-backed HVF QEMU boot of `vm-niri`, locked `niri validate`, live Niri + Quickshell 4-pillar acceptance (idle `360.75 MiB`, active `375.01 MiB`, `compositor` PSS `67.90 MiB`, `quickshell` PSS `76.03 MiB`, idle CPU `0.12%`), and `qemu-benchmark-report.md` | Gemini (Antigravity CLI) | **Integrated into `main` at `19fcc83baee828f2b6be6ab41b209e8d4470b08b`** after fresh-context Goldfish sign-off (`fb293e50`). | Phase 10c README/T14 doc refresh. |
| Phase 10c: Root `README.md` status refresh & T14 onboarding update for already-installed NixOS minimal | Gemini (Antigravity CLI) | **Integrated into `main` at `6231238c4f38f8634cda7f1f88bf47fe654e2dbe`** after fresh-context Goldfish sign-off (`020126bc`). | Phase 10d T14 discovery record. |
| Phase 10d: Record 2026-12-05 ThinkPad T14 read-only discovery (`Linux 7.3.6`, `16,092,328 kB` RAM, unencrypted `1.8T` Btrfs `root` with LUKS not activated, `16.9G` `swap`, `1G` FAT32 `/boot` with FreeBSD present, `s2idle [deep]`) | Gemini (Antigravity CLI) | **Integrated into `main` at `3a71748be52ff14f3e1f5cb75728a376e95a5282`** after fresh-context Goldfish sign-off (`35fc4f12`). | Phase 10e full T14 hardware inventory. |
| Phase 10e: Record full redacted ThinkPad T14 Gen 2 inventory (`systemd-boot 260.5`, `stateVersion 26.05`, Btrfs `/`+`home`+`nix`, `sdhci_pci`, Tiger Lake `i915`/`iwlwifi`/`e1000e`/`sof-audio-pci-intel-tgl`, stale FreeBSD NVRAM entry only) | Gemini (Antigravity CLI) | **Integrated into `main` at `df457d6e01b7424de7c2fb7e54267e5fc04a0f5f`** after fresh-context Goldfish sign-off (`145f149e`). | Phase 10f `hosts/nixos/default.nix` reconciliation. |
| Phase 10f: Reconcile `hosts/nixos/default.nix` & Niri-only flake targets (`niri`/`nixos`/`vm-niri`/`vm-niri-x86_64`; retired MangoWM; unencrypted Btrfs `/`+`home`+`nix`, `16.9G` `swap`, Limine, `linuxPackages_latest`, `sdhci_pci`, `26.05`, LUKS2 deferred), live QEMU eval, & stale FreeBSD `Boot0000` NVRAM removal recorded | Gemini (Antigravity CLI) | **Integrated into `main` at `e7462360ad44d13fb61c9a1ad6234e1634326f85`** after fresh-context Goldfish sign-off (`30955ffd`). | Phase 14 electronics quizzes & exams. |
| Phase 14 (`P4`): Wire `library/electronics-src/runtime.js` & `expr.py` into `page.py`/`contents.py`, author 13 chapter `Practice & Timed Exam` suites (`quizzes.py`), rebuild `library/electronics/`, and verify `runtime.js` parity | Gemini (Antigravity CLI) | **Integrated into `main` at `d2d6953ce19c6f97b83b31487c8993cfcf991d5c`** after fresh-context Goldfish sign-off (`b955a2ab`). | Complete. |
| Phase 11 (`P1`): Niri desktop session essentials (PipeWire/WirePlumber/`module.x11.bell = false`/rtkit, UPower/brightnessctl, swaylock/swayidle/polkit-gnome, wl-clipboard/grim/slurp, on-demand xwayland-satellite, Quickshell Notifications + wallpaper) | Codex (reviewed & integrated by Gemini) | **Integrated into `main` at `db13bda96304e3916ee5f33b863f7a85bc4fb017`**; idle RAM tuned in Phase 11b/12/13. | Complete (`<= 384 MiB` verified in Phase 11b). |
| Phase 11b/12/13 (`P1`–`P3`): Idle RAM tuning (`340.97 MiB` idle, `0.025%` CPU), KH boot/login/assets/theming (`kh-boot.nix`, `kh-assets.nix`, `kh-theme.nix`), daily shell/editor/apps, and event-driven `UPower`/`Pipewire` `HudGauges.qml` | Gemini (Antigravity CLI) | **Integrated into `main` at `abd0352c294b411f125fcdbd0ee20430d19e452c`** after fresh-context Goldfish sign-off (`e215e81a`). | Complete (`340.97 MiB` idle, `0.025%` CPU). |
| Phase 15: Kingdom Hearts HUD mechanics (`SituationCommand.qml` `Δ` strip, `SoundCue.qml` + DND toggle, Drive Forms in `HudGauges.qml`, `Key Map` in `PauseMenu.qml`) & Goldfish doc/nit sweep (`README.md`, SDDM `onEnterPressed`, `openMonoDir`) | Gemini (Antigravity CLI) | **Integrated into `main` at `f35a9ac39f8d4666657e4f55cd6521e2f7a06148`** after fresh-context Goldfish sign-off (`11d708bc`). | Complete. |
| Phase 16: Offline library expansion (Ch. 21–23: Smith chart, RF/SI/EM, Verilog/FPGAs/Logisim; Ch. 14–23 quizzes/exams; Rust/Go/Verilog practice sets; `library/README.md` & `INVENTORY.md` refresh) | Gemini (Antigravity CLI) | **Integrated into `main` at `4a53207c1e5ca6effc0bb49b13c9b22882231ec3`** after fresh-context Goldfish sign-off (`1744e5ff`). | Complete. |
| Phase 17: Cross-provider integration of Codex commits (`12a90b015` recovery gate, `07dedfdf6` telemetry/plugin audit, `7008d9b97` Niri active-spec reconciliation), `AGENTS.md`/`availability.json` plugin sync, & Gemini route reactivation | Codex + Gemini (reviewed & integrated by Gemini) | **Integrated into `main` at `b4ad8815b12dc18618a7d5ee11db536d4424fe04`** after Goldfish sign-off (`76c64a63`). | Complete. |
| Phase 17b: Cross-provider integration of remaining Codex commits (`2bafac3b2` ETH reading pins, `1777bae59` Steer RF/Smith pins, `b0f46342b` one-shot Codex quota wake) | Codex + Gemini (reviewed & integrated by Gemini) | **Integrated into `main` at `f85ffd316df2e7d8741e6fb453156b6a9bf7d787`** after Goldfish audit (`e2688489`). | Complete. |
| Phase 17c: Remaining offline library gap closure (5 new `<topic>-reference/` guides -> 84 notes pages, 22/22 electronics quizzes / 52 unique IDs, deepened Smith/RF/EM/FPGA labs, `INVENTORY.md`/`README.md`/tests), Decision `0019` RAM-floor rejection, & queuing Phases 18–20 | Gemini (Antigravity CLI) | **Integrated into `main` at `e02b2366aa0c4b7fb68ccda91b35b210bb27aa2e`** after Goldfish sign-off (`d96935b7`). | Complete. |
| Phase 17d: Non-negotiable autonomous policy (`Decision 0020`), Codex Phase 15 keyboard validation report (`2ad8ae003`), and defect queueing (`phase-20b`, `phase-21`) | Codex + Gemini (reviewed & integrated by Gemini) | **Integrated into `main` at `44c655260323a70e20955a2380772ffc0fcd3237`** after Goldfish audit (`2e8dcf76`). | Complete. |
| Phase 20a (`P0`): Ultra-low-RAM foundation (`tools/mem_kib_audit.py`, `modules/system/ultra-low-ram.nix`, Niri `hotkey-overlay` startup fix, tests) | Gemini (Antigravity CLI) | **Integrated into `main` at `e9d44f592ae6490fbd487f315fab593db42afa50`** after Goldfish audit (`e7ade02b`). | Complete (`phase-20b` queued). |
| Phase 19 (`P1`): Expanded offline robotics chapters (`24-robotics-dynamics-control`, `25-mobile-robotics-slam-planning`, `26-robotics-actuation-realtime`) with SVGs, equations, worked examples, quizzes, and XML tests | Gemini (Antigravity CLI) | **Integrated into `main` at `28fa23d6730d8240d8fccfafd988f15ae8f0ea19`** after Goldfish audit (`335800ff`). | Complete. |
| Phase 18 (`P2`): Offline, asset-free Kingdom Hearts NixOS + Niri mockups (`tools/build_kh_mockups.py` -> `docs/mockups/`) driven from `palette.nix` | Gemini (Antigravity CLI) | **Integrated into `main` at `610d2eedf74035e17bdd7003d9c934d45c43e5a3`** after Goldfish audit (`a4809e24`). | Complete. |
| Phase 21 (`P1b`): Sculpted curved KH `HudGauges.qml` arcs + Drive Form medallion and observable Drive Forms workspace/DND workflow in `shell.qml` | Gemini (Antigravity CLI) | **Integrated into `main` at `785859f5d79fc33116ca634862253835bc39f01b`** after Goldfish audit (`d8d702d7`). | Complete. |
| Phase 22: 24/7 continuous self-improving multi-agent autonomous loop (`Decision 0021`, `docs/engineering/autonomous-loop.md`, `AGENTS`/`GEMINI`/`CLAUDE` sync, worktree sync & daemon wake) | Gemini (Antigravity CLI) | **Integrated into `main` at `7d1aa8d2368c2f8a8caaeba77c4e0752a0bd303c`** after Goldfish audit (`9fa003cb`). | Complete (`schedule` 24/7 daemon armed). |
| Phase 23: Authentic Kingdom Hearts visual overhaul (`impeccable` + `design-taste-frontend`, white Disney pointing glove cursor across System A/B SVGs & Quickshell QML, continuous KH2 curved emerald HP ring+tail / nested cobalt MP bar / curved Drive arc / brushed-silver Drive Form medallion, `rsvg-convert` PNG visual verification) | Gemini (Antigravity CLI) | **Integrated into `main` at `b458275443a0073d8a1b4735ee2bbade343a1cc0`** after Goldfish audit (`fc626bf7`). | Complete. |
| Phase 24: Owner design directive (Decision `0022`), design quality gate (`tools/check_design.py`), Claude quota telemetry from the status line (`tools/claude_statusline.py`), Pstack and EGM re-registration for Claude Code, and Codex's Hyper Aero and ProjectNier reference record (`26ef9a93e`, cross-provider reviewed by Claude) | Claude Code | Telemetry integrated at `35b7db6f4`. Design gate, redesigned mockups, Quickshell motion and peer telemetry refresher approved by Goldfish round 6 at `c9676e2df`, merged with Antigravity's Phase 24 in this merge. | Integrate, then the open `phase-24` rows. |
| Phase 24: Universal Design & Library Quality Control Gate (`Decision 0022`, `design-quality-checklist.md` wired across all peers & 24/7 loop, real git-ignored Re:Collection wallpapers + switcher + CSS motion in mockups, animated `draw.py` diagrams & Charter A12 `in3d_advanced.py` across Ch. `21`–`26`, visibility-gated Quickshell motion & emerald `Δ` ribbon, `tests/test_design_quality_checklist.py`) | Gemini (Antigravity CLI) | **Integrated into `main` at `ee9767037b1348899d9e01acaf5f16bf7aa46dff`** after Goldfish audit (`5b9f9ddc`). | Complete (`Decision 0022` enforced across all peers). |
| Phase 24 (`phase-24d-library-notes-motion`): Purposeful navigation & reading-feedback CSS motion + `prefers-reduced-motion` across `library/reference_layout.py`, `library/index.html`, 17 note shelves, Secret Knowledge, rebuilt `library/arm-reference/` (4,285 pages), C/C++/Go/Rust stylesheets, 10 animated note SVG figures (`library/notes-src/figures.py`), recursive Arm/C/C++/Go sub-shelf coverage & linked-CSS support in `tools/check_design.py`, and closure of all 198 `phase-24d` entries | Gemini (Antigravity CLI) | Candidate in `agy` over `e0bb544b9`. | Goldfish audit & integrate into `main`. |
| Phase 24 (`phase-24c-library-chapter-motion`): Purposeful `draw.py` SVG/CSS animations (`flow`, `sweep`, `keyframes`, `phases`) across Ch. `13`–`20` (`>= 25%` non-3D top-level figures animated), `rsvg-convert` PNG visual inspection, regression test in `tests/test_design_quality_checklist.py`, & `design-quality.json` `phase-24c` closure | Gemini (Antigravity CLI) | **Integrated into `main` at `e0bb544b923cd426fa0a1dadb56c6865b10a7cf1`** after Goldfish audit (`4958c81a`). | Complete. |
| Phase 20b native C11 shell and greeter experiment | Gemini (Antigravity CLI) | Prototype package and tests retained for comparison. | Profile Quickshell and QML under Phase 20c. |
| Compositor selection (D18) & parity prototypes | Gemini (Antigravity CLI) | **Approved (`D18 = Niri`, Decision `0018`);** MangoWM retired per owner (2026-12-05); Hyprland permanently excluded. | Phase 10b `vm-niri` QEMU acceptance complete; physical atomic DRM/KMS scanout verification pending on T14 hardware. |
| NixOS & Home Manager implementation (Milestones 9–15) | Open (M0/D1–D18 + Decisions `0013`–`0018` confirmed 2026-12-04) | Phases 5–10e integrated (`df457d6e`); `hosts/nixos/default.nix` (`niri` / `nixos`) reconciled with live T14 hardware & filesystem layout. | Owner-authorized deployment (`nixos-rebuild switch --flake .#niri`) and bare-metal 4-pillar verification. |
| Pstack, EGM, and Herdr | All three peers | Plugins enabled and Herdr integrations current. Codex Pstack hook trust verified. Live review dispatch still depends on quota. | Use the [tooling evidence](engineering/telemetry.md#egm-pstack-and-herdr-installation-audit-2026-12-06) and the shared registry. |
| Peer availability | All three peers | Both `codex:current-codex-session` (`2026-12-06`) and `gemini:antigravity-cli` (`2026-12-07`, `97.49%` weekly / `89.95%` 5h) are **available** in `tools/coord.py`. The separate Herdr Codex route, Claude Code, and `gemini:antigravity-3p-pool` remain latched in the local registry. | Check the local registry before dispatch. Recovery follows [the reactivation policy](engineering/model-routing.md#trip-and-reactivation). |
| Codex automatic goal continuation | Codex | App Server 0.174.0 can start a turn after goal activation. The model request hook cannot veto network dispatch. | Scheduled activation stays disabled pending a [verified pre-request quota gate](engineering/telemetry.md#codex-automatic-goal-continuation). |

### Verified Validation Summary (2026-12-07)

- **On `agy` (Phase 20b candidate over `ee976703`):** `unittest` (`112/112` passed, exit 0), `tools/check_size.py --mode working` (`ok=True`, `526,805 B` across 32 modules, exit 0), `tools/check_policy.py` (`ok=True`, exit 0), native C11 `-std=c11 -O2 -Wall -Wextra -Werror` test suite (`kh_native_core_and_render_tests: PASS`), software ARGB32 PNG visual inspection of `native_hud.png`/`native_cmd.png`/`native_pause.png`/`native_greeter.png`, and superseded interim UEFI `vm-niri` benchmark (`340.97 MiB` idle, `355.68 MiB` active, `0.025%` idle CPU in [phase-11-session-validation.md](engineering/phase-11-session-validation.md); superseded as an acceptable floor by Decision `0019`).
- **Offline library checks:** `library/notes-src/build.py --check` (exit 0; 84 pages across 17 `<topic>-reference/` directories + `secret-knowledge/`) and `library/electronics-src/build.py --check` (exit 0; 27 pages, 25 chapter quiz/exam suites, 58 unique quiz IDs, + `00-contents.html` progress tracker).
- **Gemini quota (`agy usage --json` at `2026-12-06T16:02:30Z`):** `gemini-5h` `89.95%` remaining, `gemini-weekly` `97.49%` remaining.

### Queued Work (Highest -> Lowest Priority; Unclaimed — Any Eligible Peer via `tools/coord.py`)

All queued phases must enforce the `65,536 B` functional-module cap (`tools/check_size.py`), zero comments (`tools/check_policy.py`), and the Decision `0018`/`0019`/`0020` Non-Negotiable 4-Pillar Gate (driving RAM down to KiB/ultra-low-MiB range, `<= 1%` idle CPU, zero idle polling).

| Priority | Task ID | Scope & Acceptance Criteria | State |
| :--- | :--- | :--- | :--- |
| `P1` | `t14-stock-package-gallery` | Show the current desktop, Nixpkgs, lock wallpaper picker and media player in the README. | The [capture record](images/captures.json) identifies each PNG by source and SHA-256. The 17 images total 19,057,841 bytes. On 21 December, the ThinkPad captured 16 views from `3b52d9d8d`, including bilingual media metadata. The 4K Plymouth title still matched the renderer output byte for byte. |
| `P1` | `t14-mpv-embedded-cover` | Show the local art embedded in tracks played by stock mpv. | The [ThinkPad replay](engineering/acceptance.md#media-only-playback) now shows the embedded PNG beside 16 changing bands. Both PNG and JPEG passed the three-scale Qt check. Remote art stays blocked. |
| `P1` | `nixos-installer-fixture-paths` | Run the installer and generation tests on NixOS. | The tests restricted tool lookup to `/usr/bin` and `/bin`, hiding Bash and `basename` on the ThinkPad. They now use the test runner’s search path. The installer stubs take precedence and generation pruning still calls a fake `nix-env`. |
| `P1` | `launcher-nix-package-details` | Inspect Nixpkgs results before installing. | [Search and Install](guides/keyboard.md#packages) share an on-demand preview and use the same catalog through confirmation. The ThinkPad showed the compound license for `ripgrep` and the Japanese labels for `hello`. Search and a declined install left the temporary profile unchanged. |
| `P1` | `stock-app-input-and-dev-tools` | Check startup, project tools and input across applications. | [ThinkPad application checks](engineering/acceptance.md#shell-editor-and-japanese-input) found one completion initialization and one project clangd. The editor check now rejects loose-file servers. The Pause Menu test lost `grep` on NixOS, so its radio stub now precedes the host search path. |
| `P1` | `stock-librewolf-toolbar-compatibility` | Check the active tab, Journal, playlist gloves and first launch. | [LibreWolf 161.0-1](engineering/acceptance.md#librewolf-toolbar-and-input) restored the toolbar exactly. All 48 offline cursor checks matched. Two first-launch cache diagnostics recurred with and without the profile overrides. |
| `P1` | `stock-gtk-theme-compatibility` | Keep Japanese labels, spacing and input consistent in GTK 3 and 4. | [Both GTK versions and the settings portal](engineering/acceptance.md#japanese-typography-in-gtk) agreed on the stock theme. The extended Datascape JP font covers the typing sample and Wi-Fi label at all three scales. |
| `P1` | `stock-terminal-visual-bell` | Verify Foot’s generated configuration and visual-only bell. | [Focused and background terminals](engineering/acceptance.md#visual-terminal-bell) flashed and recovered with silence on a verified private monitor. The flake checks the file with Foot itself. |
| `P1` | `lock-wallpaper-toggle` | Choose any stock image for the lock screen independently of Desktop. | [The picker](engineering/acceptance.md#lock-wallpaper) passed keyboard and pointer tests at three scales. The private ThinkPad display showed Box Art on lock while Desktop kept Title. No credentials were entered. |
| `P1` | `wallpaper-live-discovery` | Stage a missing personal wallpaper after the shell starts. Offer it in the picker and reapply it without restarting or signing in again. Preserve the unreadable-file recovery path. | [Same-session tests](engineering/acceptance.md#desktop-wallpapers) on the ThinkPad found the new image at position 19. Cancel kept the desktop crop identical. At 125% a corrupt image disabled Apply, and repairing the file at the same path worked. Qt ran the discovery, removal and persistence cases at 100%, 125% and 150%. |
| `P2` | `librewolf-first-profile-cache` | Compare the HTTP cache diagnostic on first and second launch. | [Both profiles](engineering/acceptance.md#greeter-focus-and-first-browser-launch) logged the message only on first launch. Both reused one script across two pages on each run. No settings change. |
| `P1` | `world-first-arrival` | Show a silent arrival banner on the first keyboard switch. Keep startup, reconnect and calendar navigation quiet. | Integrated at `52be44d52`. The shell now remembers the first focused workspace before Niri marks its snapshot ready. The regression test covers initial focus and reconnect. In a private ThinkPad session, the first 1 → 2 switch displayed a banner without taking focus. The [calendar](engineering/acceptance.md#clock-calendar) hid it through another switch. Both the next keyboard switch and a World menu selection showed their own banners. |
| `P1` | `calendar-world-popup` | Show the calendar alone after changing workspace or opening a window. Dismissing it must not reveal an older arrival banner. | Integrated at `ef13ab462`. The [calendar sequence](engineering/acceptance.md#clock-calendar) passed on the ThinkPad. Qt tests reproduced and fixed both interrupted fades. |
| `P1` | `keep-awake-reload` | Preserve Stay Awake across a restart of the idle timer. Keep the manual lock and lock before sleep. Restore the five-minute timeout when switched off or logged out. | Integrated at `ef13ab462`. The [session setting](engineering/acceptance.md#keep-awake) survived both timer restarts in the isolated check. Lock requests for sleep and manual locking stayed independent. |
| `P1` | `fastfetch-tmux-emblem-parity` | Match the emblem in Foot and tmux on open, fullscreen, restore and reattach. Keep redirected output plain. | Integrated on local main at `83822b753`. On the ThinkPad, direct Foot and attached tmux matched in all eight comparisons at 100% (2560 × 1440) and 125% (1920 × 1080). The center stayed within 0.5 pixels of the text midpoint. These were private displays on the running machine. No generation was activated. [Replay procedure](../dev/README.md) |
| `P2` | `fastfetch-mixed-cell-sizes` | Keep the title aligned when two simultaneous clients on the same session use different fonts. | The 7 × 18 text client used to displace the title in Foot at 11 × 24 by five columns. tmux now preserves the [graphics client’s pixel dimensions](../dev/README.md#desktop-captures) while the latest terminal sets the grid. The x86-64 test covers both size orders. At 125% the ThinkPad’s Foot emblem matched direct output pixel for pixel with the text client attached. |
| `P1` | `launcher-first-input` | Type `nix` on the first visible prompt. Enter must open Packages. Check the previous window after cancellation. | A cold x86-64 trace at `bfb43680d` placed all three letters before Qt focus. The prompt now waits for [search focus](engineering/acceptance.md#launcher-and-package-checks). Pre-focus input remains outside QML. |
| `P2` | `launcher-midfade-motion` | Enabling reduced motion during a fade must finish it immediately. Verify the closing signal fires once. | Offscreen Qt tests at 100%, 125% and 150% check the 220 ms opening and 140 ms closing curves, cancellation before focus, a smooth reversal with focus and a hidden prompt while focus returns. |
| `P1` (Owner directive 2026-12-16) | `command-menu-app-launcher` | Turn the Command Menu into a type-to-search app launcher, so the owner can type an app's name and launch it instead of using the terminal. List every installed application from its desktop entry (Quickshell `DesktopEntries`), filter as the owner types by name, generic name and keywords, launch the selection with `Enter`, and close with `Esc`. Keep the existing commands reachable in the same list, keep the KH styling, and work from the keyboard alone. Check new strings with `test_recollection_stock_typography`, and screenshot the menu in a nested niri session before review. | Qt input tests pass at 100%, 125% and 150%. [Niri validation](engineering/acceptance.md#launcher-and-package-checks) covers Escape and focus restoration. |
| `P1` (Owner directive 2026-12-16) | `launcher-nix-packages` | Enlarge the lower-left Command Menu. Search and confirm personal package installs and removals. Require explicit confirmation and authentication for a workstation update. Test cancellation and build failure. | The package tests cover failed switches, retained recovery roots and retry without backup loss. Search is read-only and every install uses the catalog shown at confirmation. [Interrupted update recovery](guides/maintenance-and-recovery.md#interrupted-launcher-update) keeps both input snapshots. |
| `P1` (Owner directive 2026-12-16) | `workspace-calendar` | Open a calendar from the clock island by keyboard or pointer. Test adjacent months, leap years, today, dismissal and the active display. | The [clock calendar](engineering/acceptance.md#clock-calendar) shares the bar’s minute clock. Review found that wheel batching changed the selected day and Overview could leave the calendar holding focus. Regression tests cover both cases. |
| `P1` | `calendar-backdrop-focus` | Preserve the original terminal when a click on another display dismisses the calendar. A keyboard monitor switch must still focus the requested display. | In the x86-64 guest at `3a45224f4`, `Super+Alt+Left` moved focus as intended. Clicking the primary backdrop with the calendar on the 125% display sent the next line of text to the primary terminal. The Niri patch now exempts the dismissal backdrop from focus changes on pointer, touch and tablet presses. The owner switched focus across all three displays. The calendar opened on the laptop and on HDMI. DisplayPort hosted a dismissal backdrop. Confirm input returns to the original window. |
| `P1` | `t14-physical-dock-cycle` | Check mixed scaling, external input and locked resume. | The [two lid cycles](engineering/t14-hardware-discovery.md#docked-lid-and-locked-resume-on-21-december-2026) passed on the installed system. |
| `P1` (Owner directive 2026-12-16) | `workspace-live-pills` | Give every island a useful action and live feedback. Replace status abbreviations with Re:Collection icons, preserve live readings and provide accessible names. Play the same movement cue on pointer entry and keyboard navigation and the same selection cue on click or confirm. Test mute, duplicate sound suppression, device loss, high-resolution scrolling, volume and focus restoration. | Integrated at `ef13ab462`. The ThinkPad [island tests](engineering/acceptance.md#top-bar-controls) recorded pointer and keyboard cues, a 50% to 55% wheel step, mute, replacement output, Do Not Disturb and restored terminal focus. |
| `P1` (Owner directive 2026-12-16) | `workspace-dashboard-visibility` | Persist dashboard visibility and individual sections. Test media alone, no sections, full hide, restore, display changes and reclaimed window space. | Integrated in `dcfa8abd3`. The [dashboard controls](engineering/acceptance.md#dashboard-layout) share one layout across outputs. The Qt fixture checks 127 visible combinations at three scales. |
| `P1` | `keyboard-english-japanese` | Switch between English typing and Japanese composition with one shortcut. Show the input mode without changing the interface language. Type ひらがな and カタカナ, select 漢字 from a candidate list, commit or cancel, then return to English. | [Alt+Shift+Space](guides/keyboard.md#english-and-japanese-typing) requests Fcitx 5 and Mozc on demand. The [generated profile](engineering/resources.md#english-and-japanese-input) passed private x86-64 checks in Foot, tmux, Neovim, LibreWolf and the launcher. The input shortcut stayed inactive while locked. |
| `P1` | `pause-menu-live-reload` | Restore Pause and the top bar when updating a running shell. Bring status icons closer to their labels. | Integrated in `dcfa8abd3`. [Upgrade checks](engineering/acceptance.md#dashboard-layout) cover explicit QML imports, saved visibility, icon spacing, the player label and CPU dial during transitions. |
| `P1` | `home-manager-quickshell-refresh` | Refresh the stock Quickshell session after a Home Manager upgrade without restarting the desktop. | Integrated in `2cba560cd`. Four private [upgrade checks](engineering/acceptance.md#updating-a-running-shell) exercised link changes, notification ownership, retained actions and saved preferences. The systemd transport was simulated. The owner login still needs a real activation. |
| `P1` | `window-focus-gold-outline` | Match the World pill outline on all four edges of focused terminals and applications at 100% and 125%. Preserve true fullscreen. | Integrated in `e178d437f`. Niri uses the same solid `accentMutedGold` as the World pill. The projected 1440p replay checks Foot and GTK, focus switching, tiling, maximizing, fullscreen and restoration. |
| `P1` | `limine-uhd-menu` | Give Limine the same 4K artwork target as Plymouth without changing boot choices. | The [menu check](engineering/acceptance.md#limine-menu) built both captions on the ThinkPad. The host renderer displayed the countdown and recovery selection at four resolutions. Check the firmware framebuffer mode, alternate entry selection and recovery on the laptop. |
| `P1` | `kh-psp-startup` | Use the PSP Birth by Sleep title and save menus to guide Limine and the UMD launch presentation to guide Plymouth. Preserve selectable boot and recovery entries. | Integrated in `01141961d`. The menu and launch share the Re:Collection heart and crown. The [native renderer check](engineering/acceptance.md#plymouth-launch) covers five states at 1440p. Owner boot testing of this revision is pending. |
| `P1` | `t14-resource-cpu-network` | Measure and reduce memory, per-core CPU work and network traffic with the full interactive shell. | The [three-display retest](engineering/resources.md#thinkpad-three-displays-21-december-2026) met the idle CPU target. Whole-system memory still exceeds 512 MiB. The [receive counters](engineering/resources.md#ethernet-and-wi-fi-receive-drop-audit) alone do not justify changing the network configuration. |
| `P0` | `t14-edge-surface-cost` | Reserve the top edge with the visible bar and preserve dashboard placement. | The [private ThinkPad comparison](engineering/resources.md#top-bar-reservation) saved a median 2,880 KiB of idle Quickshell PSS and one render thread on one output. All 25 layout comparisons matched. |
| `P0` | `t14-quickshell-right-surface` | Remove the dashboard's extra window. | [Twelve pairs](engineering/resources.md#dashboard-reservation) saved a median 3,930 KiB of Quickshell PSS at idle and 3,753.5 KiB with the core apps and launcher open. |
| `P1` | `t14-quickshell-arenas` | Reduce memory retained by Quickshell without changing other applications. | [Twelve pairs](engineering/resources.md#thinkpad-allocator-comparison) saved a median 10,823.5 KiB of Quickshell PSS about 14 seconds after closing the core apps. The installed three-display check remains open. |
| `P1` | `t14-shell-no-outputs` | Dismiss stale overlays and keep window sizes valid on last-output removal. | The [screen tests](engineering/acceptance.md#losing-the-last-display) cover empty and zero-size outputs, reconnection, reload and an available second screen. |
| `P1` | `t14-unlocked-memory-audit` | Reject locked and unverifiable runs before accepting a browser-free RAM result. | Integrated in `f3fff99ea`. The [collector](engineering/resources.md#whole-system-acceptance) checks session state, lock service, lock marker and process inventory. The installed desktop passed the evidence checks in all ten sweeps. |
| `P1` | `t14-unlocked-idle-core` | Repeat the whole-system budget check with three physical displays, no browser and no lock screen. | At [`3b52d9d8d`](engineering/resources.md#fresh-boot-at-3b52d9d8d), all ten readings exceeded 524,288 KiB without swap. Wakeup and physical frame timing evidence remains open. |
| `P1` | `user-bus-duplicate-names` | Keep exactly one registration per bus service without losing activation paths or changing permissions. | Integrated at `7615047f4` (`du6/verify.log`: 13 ThinkPad `x86_64-linux` checks, `system-base` 10,523 B, 121 Linux tests, 9 `bwrap` labs with 0 fresh duplicates and 13->13 / 15->15 in both directions). Installed activation and fresh login remain open for the owner. |
| `P1` | `launcher-nixpkgs-moved-refresh` | Exclude moved/removed Nixpkgs aliases from `kh-packages`, keep live search usable with verified replacements only, and add on-demand `Ctrl+R` refresh with offline fallback and visible revision. | `pkgs/kh-packages/packages.sh` filters aliases with `allowAliases = false`, verifies replacement attrs before offering them, and adds `Ctrl+R` refresh fetching `github:NixOS/nixpkgs/nixos-unstable` even when `nixpkgs` is pinned (`pkg1/verify.log`: 39 unit tests + real Nixpkgs preview/refresh/offline/JA checks on ThinkPad). |
| `P1` | `t14-dashboard-idle-cpu` | Keep the live three-display dashboard at or below 1% aggregate CPU at idle. Preserve motion, image quality and current readings. | [Shorter gauge animations](engineering/resources.md#dashboard-animation-cost) landed at `cb64bc551`. [Two unlocked three-display runs](engineering/resources.md#three-display-cpu-retest) measured 0.100% and 0.106% aggregate CPU. Both exceeded the memory ceiling. |
| `P1` | `wallpaper-uhd-stock` | Remove the 2560-wide packaging limit on the 16 patterned Re:Collection wallpapers. | [Desktop checks](engineering/acceptance.md#desktop-wallpapers) verify the source size and preview of all 18 entries in Qt. The [gallery budget](engineering/sizecoding.md#wallpaper-budget) remains 22 MiB. |
| `P1` | `kingdom-hearts-wallpaper-selection` | Select a desktop background in Pause → Display and expand the launch gallery. | [Desktop checks](engineering/acceptance.md#desktop-wallpapers) cover 18 pinned images, preview, cancellation, saving and personal-file recovery. The ThinkPad rendered all 18 in a private session. The [optional gallery](engineering/acceptance.md#optional-gallery) rendered four colour plates privately. Check its revised crest and playback during a real boot, and verify wallpaper changes across the three installed displays. |
| `P1` (Owner directive 2026-12-16) | `nvim-embedded-debugger` | Add a debugger to the Neovim workflow, installed by Nix: `nvim-dap` with a UI, GDB's DAP mode for C, C++ and Rust, Delve for Go, and a board path through `probe-rs` or OpenOCD with the Arm GDB for embedded and Zephyr targets. Use LazyVim's `Space d` debug keys and move line diagnostics to `Space c d`, which already exists. Prove a breakpoint stops in a local program inside the `editor-workflows` check. | [Editor workflow](guides/development.md#debug-a-local-program) passed x86-64 Nix checks on the T14. GDB stopped C, C++ and Rust on the requested lines. Delve stopped Go. All resumed, exited and closed their panels. GDB accepted Arm. The OpenOCD request was checked locally without a board. Physical attachment remains untested. |
| `P1` (Owner directive 2026-12-16) | `limine-kh-menu-theme` | Use the approved title composition, KH typography and live selection in Limine. Keep a working recovery entry. | The owner booted `27dc518ef`. The [menu check](engineering/acceptance.md#limine-menu) verifies the generated files. Limine centers the rows and reverses selection. Its native rows measure 16 pixels at 1080p and 32 at 1440p. |
| `P1` (Owner directive 2026-12-16) | `fingerprint-passkey` | The ThinkPad fingerprint reader does not work for passkeys, although KeePassXC is set up. First find out what can work. Check that the reader is detected and supported by `fprintd`, whether `services.fprintd` is enabled, and whether any KeePassXC passkey or unlock path on Linux can use a fingerprint at all (check the KeePassXC documentation, do not assume). Then wire what works, for example `fprintd` through PAM for `sudo`, the lock screen and polkit, and tell the owner plainly what cannot work and why. Never enroll fingers or type the owner's password. The owner does that. | [Goodix and KeePassXC evidence](engineering/t14-hardware-discovery.md#7-fingerprint-reader-and-keepassxc-on-17-december-2026). The x86-64 build includes the reader service, password-first Swaylock and the missing Quick Unlock policy. D8 keeps Polkit password-based and `sudo` fingerprint use opt-in. Browser passkeys require a paired extension. [Enrollment, unlock and browser tests](guides/installation-and-provisioning.md#fingerprint-unlock-and-passkeys) remain with the owner. |
| `P0` (Owner directive 2026-12-07, non-negotiable) | `integration-runs-library-floor` | [AGENTS.md](../dev/agents/AGENTS.md) requires `python3 -B tools/check_library.py` before every review and integration ([Decision 0024](decisions.md#0024--library-content-is-never-shortened-and-every-non-electronics-shelf-matches-jons-arm-reference-owner-directive-non-negotiable-2026-12-07)). The coordinator checks the candidate's content floor against the locked `main` revision. | Integrated at `965cd5376`. Reviewed candidate `eca280d26`. |
| `P2` (Reviewability defect 2026-12-08) | `library-import-missing-archive` | The NixOS and system-design importers read a mirror archive that Git ignores, so their `--check` crashed with a traceback in any clean clone. Name the missing path, the `sources.lock` record and its download URL instead. The C importer (`library/c-src/build.py`) has the same gap but no registered module or test yet. | Integrated at `965cd5376`. Reviewed candidate `4432b84d3`. |
| `P1` (Coordination defect 2026-12-08) | `review-gate-squash-integrated` | Stop the Decision 0026 review gate from listing candidates that are already on `main` through a squashed integration commit. Count a candidate as integrated when merging it into `main` changes nothing; keep conflicting and partly applied candidates owed. Add a regression test and record the root cause (recurring failure 14). | Integrated at `965cd5376`. Reviewed candidate `104b81f0f`. |
| `P1` (Coordination defect 2026-12-08) | `scratch-clone-local-main` | Give every `tools/scratch.py` clone a local `main` equal to the canonical `main`, so reviewers' gates that compare against `main` do not fail falsely when the caller's worktree is on another branch. Add a regression test and record the root cause (recurring failure 15). | Integrated at `965cd5376`. Reviewed candidate `5b5945942`. |
| `P0` (Owner directive 2026-12-07) | `phase-24a-desktop-mockup-redesign` | Rebuild `tools/build_kh_mockups.py` and `docs/mockups/` to [Decision 0022](decisions.md#0022--universal-design--library-quality-control-gate-across-all-peers-owner-directive-2026-12-07): Hyper Aero edge composition with an open center, ProjectNier tab, action, description and work-area hierarchy for the Pause Menu, Kingdom Hearts identity, purposeful motion on every state change with a reduced-motion path, no 3D. Remove the three `phase-24a` entries from `docs/engineering/design-quality.json`, pass `tools/check_design.py`, and review rendered frames and a motion sequence. | **Integrated into `main` at `353f10e80`** (Claude Code, Goldfish rounds 1 to 7) |
| `P0` (Owner directive 2026-12-07) | `phase-24b-quickshell-motion` | Add a shared `reducedMotion` setting and purposeful QML motion to `CommandMenu`, `HudGauges`, `Notifications`, `PauseMenu`, `SituationCommand` and `shell.qml`. Slide the command cursor, trail HP loss with a damage segment, bring panels in from their own edge and bind every infinite loop to `running: visible`. Keep `dev/tests/test_home_quickshell.py`, size and policy gates green, and remove the six `phase-24b` entries. | Claude integrated `353f10e80`. At `52be44d52` Qt exercised both launcher fades. The owner moved runtime checks to the ThinkPad. [The 21 December replay](engineering/phase-11-session-validation.md#thinkpad-shortcuts-and-motion) covered focus, notification actions, interrupted motion and three overlay exits. Physical frame timing and dashboard animations across the docked screens remain open. |
| `P0` (Owner directive 2026-12-07) | `phase-24c-library-chapter-motion` | Electronics chapters 13 to 20: animate at least 25% of top-level figures (and at least one) where motion explains the content, such as a Smith chart impedance sweep, a plane wave, the Jacobian manipulability ellipse, a particle filter, Clarke and Park vectors and a timing diagram. A turnable 3D figure does not count as motion. Antigravity animated chapters 21 to 26 in `ee9767037`. Pass `library/electronics-src/build.py --check` and remove the 8 `phase-24c` entries. | **Integrated into `main` at `e0bb544b9`** (Gemini) |
| `P0` (Owner directive 2026-12-07) | `phase-24d-library-notes-motion` | Library portal (`library/index.html`), 17 note shelves and The Book of Secret Knowledge (from `library/notes-src/build.py`), and the Arm, C, C++, Go and Rust reference shelves (`library/reference_layout.py` and their builders), 198 tracked pages: add navigation and reading feedback motion with a reduced-motion path, and add explanatory figures to note pages that teach a mechanism. Pass `library/notes-src/build.py --check` and remove the `phase-24d` entries. Then extend `design-quality.json` coverage below each shelf's top level. | **Integrated into `main` at `0e4525634`** (Gemini) |
| `P2` (Defect queued 2026-12-07) | `phase-24i-rustdoc-external-embeds` | Strip or rewrite the 37 external `src="https://..."` / embed links in upstream `library/rust-reference/{clippy,edition-guide}/` via `library/rust-src/build.py` so `rust-reference` subtrees can join `html_surfaces` in `docs/engineering/design-quality.json`. | Unclaimed |
| `P0` (Owner directive 2026-12-07) | `phase-24e-justified-3d-figures` | Electronics 3D figures: give every listed figure a static drawing (`model(..., static=True)` in `library/electronics-src/page.py`), and replace the figures whose 3D reason is false with 2D figures: 03 impedance (reactance against log f), 06 two's complement (2D wheel), 08 rotation matrix and chained transforms (planar scenes), and 13 line cross-sections, edge, lattice and standing wave (the existing 2D tabs). Pass `library/electronics-src/build.py --check` and remove the 29 `phase-24e` entries, which hold 40 violations. Odometry joined after review because its path never jumps in heading. The six 3D figures Antigravity added to chapters 21 to 26 (Smith reflection coefficient, Poynting vector, 3-input LUT, Jacobian duality, kinematic bicycle, Park transform) need a static drawing and a reason checked against the gate; the bicycle model is a planar SE(2) path and the Smith chart is a 2D plane, so judge both strictly. | Unclaimed |
| `P1` (Goldfish finding 2026-12-07) | `phase-24f-integration-runs-gates` | Run tests, policy, size, generator, design and library checks on the exact candidate before advancing main. | The [coordinator](../tools/coord.py) runs the checks from `3efbdea12` with leased scratch cleanup from `331638251` and the library floor from `eca280d26`. |
| `P1` (Coordination defect 2026-12-07) | `cross-peer-integration-owner` | Let an eligible peer integrate an approved candidate without transferring the task. | Implemented in `3efbdea12`. The [coordinator](../tools/coord.py) checks the integrating peer's eligibility before validation and again before advancing main. [Regression tests](../dev/tests/test_coord_quota.py) |
| `P0` (Owner directive 2026-12-07) | `phase-24g-quickshell-mockup-parity` | Make the live shell match the approved mockup and [interaction architecture](proposal/kingdom-hearts-interaction-architecture.md). The Command Menu needs Launch, Windows, Workspaces and System submenus. Pause needs Status, Audio, Network, Bluetooth, Display, Save Point and Power tabs, each with actions, a description and a work area. Put HP, MP and Focus at bottom right with MP for available RAM and Focus for CPU load. Reconcile two-second `/proc` sampling with the HUD timer prohibition in `dev/tests/test_home_quickshell.py`. | The [running shell](../README.md) at `52be44d52` has app, window, world, settings and Nix actions, eight Pause tabs and bottom-right gauges. HP reads battery, MP uses available memory and Focus uses CPU load. [WorkspaceMetrics](../config/quickshell/WorkspaceMetrics.qml) owns the shared two-second sampler. [HudGauges](../config/quickshell/HudGauges.qml) has no sampling timer. Check each tab’s actions and work area on the installed system and compare all physical displays. |
| `P1` (Coordination defect 2026-12-08) | `decision-0029-patch-identical-rebase` | Let `integrate-candidate` carry an exact approval to a byte-identical rebase directly on `main` (Decision 0029, proposed at the owner's request), so approved candidates are not stranded by byte-identical rebases. Recurring failure 16. | Integrated at `965cd5376`. Reviewed candidate `965cd5376`. |
| `P0` (Owner directive 2026-12-07) | `phase-24h-peer-ping` | Real-time peer pings ([Decision 0023](decisions.md#0023--real-time-peer-pings-between-claude-codex-and-antigravity-owner-directive-2026-12-07)): `tools/peer_ping.py` inbox in the shared registry, identity-bound and quota-gated Herdr wake of idle peers with no peer text in the prompt, and the inbox step in the shared loop. Codex binds after its next new session reports a Herdr session ID. The owner approved and Claude installed the `deliver` LaunchAgent (`dev.dotfiles.peer-ping`, every 60 s) from the main worktree on 2026-12-07. | Claude Code. Integrated at `854f5946f` after Goldfish rounds 1 to 7. |
| `P0` (Owner directive 2026-12-07, non-negotiable) | `phase-25a-library-content-floor` | [Decision 0024](decisions.md#0024--library-content-is-never-shortened-and-every-non-electronics-shelf-matches-jons-arm-reference-owner-directive-non-negotiable-2026-12-07): Preserve all content. The checker compares per-page measurements where available, file and byte totals for whole imports, and group totals for declared moves. Reviewers must still check individual changes. | The floor dates to `ac086b3a8`. Reviewers run `tools/check_library.py` and `integrate-candidate` runs it automatically since `eca280d26`. |
| `P0` (Owner directive 2026-12-07, non-negotiable) | `phase-25c-scratch-cleanup` | [Decision 0025](decisions.md#0025--scratch-clones-are-leased-and-cleaned-up-automatically-and-leftovers-block-claims-and-integration-owner-directive-non-negotiable-2026-12-07): `tools/scratch.py` creates leased shared-object scratch clones and removes leftovers. `coord.py claim-task` and `integrate-candidate` refuse while leftover clones exist, and Claude Code hooks clean up when sessions and subagents stop. | **Integrated into `main` at `cdade54b8`** (Claude Code), after Goldfish rounds 14 to 17. `tools/scratch.py check` reports leftovers, and `claim-task` and `integrate-candidate` refuse while any remain. |
| `P0` (Owner directive 2026-12-07, non-negotiable) | `phase-25-library-arm-parity` | [Decision 0024](decisions.md#0024--library-content-is-never-shortened-and-every-non-electronics-shelf-matches-jons-arm-reference-owner-directive-non-negotiable-2026-12-07): bring each of the 17 note shelves to Jon's Arm Reference layout (`library/reference_layout.py`) and depth by importing the complete licensed documentation of its subject, pinned in `library/books.lock`, never a summary. Claim one shelf at a time as `phase-25-<shelf>`: assembly, boards-and-cyberdecks, computer-architecture, embedded, hardware-hacking, hardware-optimization, kicad, neovim, nixos, ports-cables-wireless, python, security-hardening, shell, system-design, systemd-network, wayland-desktop, zephyr. Each must pass `check_library.py`, keep every existing note, and raise the floor. Today they hold 355 to 2,034 words each, against 361,641 in `c-reference`. | `system-design` imports The System Design Primer (34,037 words, 107 files) through `library/system-design-src/build.py`, integrated into `main` at `87610fe58` as `phase-25-system-design`. The other 16 shelves are unclaimed. |
| `P0` (Completed/Foundation) | `phase-20-ultra-low-ram-overhaul` | Keep the integrated KiB audit and low-memory foundation. Measure Niri and Quickshell with the workstation features enabled. | Foundation integrated at `e9d44f592`. |
| `P0b` (Retired) | `phase-20b-native-kh-wayland-shell-and-ssh-fix` | Preserve the native shell experiment and its evidence. | Workstation activation retired under Decision 0019. Remove any saved `system.ultraLowRam.disableResidentQtShell` setting. |
| `P2` (Defect) | `native-pause-keymap-safety` | The experimental native Pause key map forwards directional and confirmation keys to its hidden controls. Make the map read-only and test confirmation with a fresh key press before using the native shell. | Open. The stock desktop uses Quickshell. |
| `P0c` (Workstation validation) | `phase-20c-live-kib-vm-verification` | Measure idle and active resource use with the same Quickshell screens, functionality and quality settings. Use the shared VM for preliminary checks and the ThinkPad for final measurements. | Pending workstation function and visual validation. |
| `P1` (Completed) | `phase-19-robotics-chapters-expansion` | Expand `library/electronics-src/` beyond `08-robotics` with dedicated new offline robotics chapters (`24`–`26`: dynamics/control, mobile SLAM/planning, BLDC FOC/real-time systems), inline SVGs, `eq()`, worked examples, interactive quizzes, XML well-formedness, and `build.py --check`. | Integrated (`28fa23d67`) |
| `P1b` (Completed) | `phase-21-kh-hud-redesign-and-drive-forms-behavior` | Address [phase-15-keyboard-validation.md](engineering/phase-15-keyboard-validation.md): `HudGauges.qml` sculpted curved arcs/medallion & observable Drive Forms workspace/DND switching integrated (`785859f5`); `programs.ssh.matchBlocks` HM deprecation warning & live virtual-keyboard VM check tracked in `phase-20b`. | Integrated (`785859f5`) |
| `P2` (Completed) | `phase-18-dotfiles-environment-mockups` | Interactive, offline, asset-free HTML/SVG visual mockups (`tools/build_kh_mockups.py` -> `docs/mockups/`) driven from `theme/kingdom-hearts/palette.nix`. | Integrated (`610d2eedf`) |
| `P1` (Completed) | `phase-11-desktop-session-essentials` | PipeWire + WirePlumber + `rtkit` + `wpctl`/`XF86Audio*` Niri binds; `brightnessctl` + `XF86MonBrightness*` + `services.upower`; `swaylock`, `swayidle`, graphical polkit agent (wired to `PauseMenu.qml` Lock); `wl-clipboard`, `grim` + `slurp` screenshot binds; event-driven Quickshell notifications + wallpaper layer; `xwayland-satellite`; live single-VM QEMU re-check confirming idle RAM `<= 384 MiB` and idle CPU `<= 1%` (zero idle polling). | Integrated (`db13bda9`, tuned `abd0352c`: `340.97 MiB` idle, `0.025%` CPU) |
| `P1` (In progress) | `niri-session-portals-runtime` | Verify portal startup, D-Bus ownership and routing. Confirm known screenshot pixels and changing frames in a consented PipeWire stream on physical displays. | The [earlier VM checks](engineering/phase-11-session-validation.md#desktop-capture-portals-on-the-nested-vm) covered both interfaces on AArch64 and two x86-64 streams with node removal and a surviving backend. The [private ThinkPad replays](engineering/phase-11-session-validation.md#thinkpad-portal-replay-on-december-17) passed on both renderers. [Installed processes](engineering/phase-11-session-validation.md#installed-portal-services-on-december-20) matched the user manager environment, bus owners and routes. Verify fresh activation and physical monitor selection. |
| `P2` (Completed) | `phase-12-kh-boot-login-and-assets` | Wayland SDDM Light KH Title-Screen greeter + Plymouth KH boot splash (disabled in `specialisation.recovery`) + Limine KH theme; local `<primary_worktree>/kingdom-hearts/` staging derivation (never committed to Git) for `OpenMono Nerd Font`, glove cursor, wallpapers, icon mappings, and `libcanberra` event sounds; declarative GTK/Qt KH CSS theming and LibreWolf `userChrome.css`. | Integrated (`abd0352c`) |
| `P3` (Completed) | `phase-13-shell-editor-and-daily-apps` | Zsh (`fzf`, `zoxide`, 10k shared/deduped history, XDG paths, KH prompt); `tmux` (`|`/`-` cwd splits, `hjkl` panes, `wl-copy` vi copy-mode); `neovim` KH colorscheme & core config; `git`, `lazygit`, `fastfetch`, hardened `programs.ssh` (`IdentitiesOnly yes`, no agent/X11 forwarding); daily apps (`zathura`, `mpv`, `imv`, `btop`, `keepassxc` as sole Secret Service provider, `restic`, `file-roller`, `pciutils`, `usbutils`, `efibootmgr`); event-driven UPower/PipeWire telemetry in `HudGauges.qml`. | Integrated (`abd0352c`) |
| `P4` (Completed) | `phase-14-electronics-quizzes-and-exams` | Wire `library/electronics-src/runtime.js` and `expr.py` into `page.py`/`build.py`, author chapter quizzes/worked answers/hints/timed exams while preserving graceful no-JS readability, and pass `library/electronics-src/build.py --check`. | Integrated (`d2d6953c`) |

---

## Prior ledger (2026-12-03)

| Task | Work owner | State | Next executable action |
| --- | --- | --- | --- |
| A13 constitution, size policy, resource policy, quota and handoff rules | Codex for this worktree | Documentation, manifest and cached registry recorded | Independent exact-candidate documentation review |
| A13 deterministic enforcement design | Unclaimed review | Awaiting eligible fresh Goldfish and owner design approval | Execute [review work order](egm/pending/a13-enforcement-review.md) on `ae284d2a8d6783f4115e0a5aa6a304bea141e52c` using a verified eligible route |
| Size and quota guard implementation | Unclaimed | Design gate pending | Implement and mock-test the approved plan |
| Compositor selection (D18) | Unclaimed peer verdicts | Open between Niri and MangoWC. The owner ruled out Hyprland on resource use and growth. | Eligible peers record independent positions in response to the [debate list](proposal/compositor-prototype.md#open-compositor-decision). |
| MangoWC and Niri parity prototypes | Unclaimed | Design gate pending | Review [pinned IPC evidence and the common trial](proposal/compositor-prototype.md), then build equivalent prototypes after approval |
| T14 measurements and asset budget | Unclaimed | Awaiting prototypes and authorized hardware access | Record initial comparable T14 measurements |
| Offline reference shelf and technical notes | Unclaimed integration | NixOS note and robotics refresh committed. The Rust importer is tracked and its rebuilt shelf passed the static link audit and offline browser checks. C, C++ and Go candidates passed reproduction and static link checks. | Continue the existing library queue and use the [local reference verification](../library/INVENTORY.md#local-language-reference-candidates-2026-12-03) for the shelf integration review |
| Earlier independent design tasks 1 and 2 | Unclaimed | Awaiting eligible reviewer, original order retained | Recover exact candidate and follow the queued work orders |

Integration ownership is unclaimed for this amendment. Baseline is
`ace6b7e890817f2d3120fea1a023821ea5aac1bd`. The
[baseline report](engineering/baseline.md) records committed bytes.
[Telemetry](engineering/telemetry.md) and [cached availability](engineering/availability.json)
record evidence without dispatch. The owner reported less than 5% remaining for the current Codex route.
Codex is paused and requires reactivation. See the
[quota shutdown handoff](engineering/codex-quota-handoff.md).
The owner reported on 2026-12-03 that Claude and Gemini are out of usage
and have not renewed. Their configured routes and native delegation are
blocked. The prior Herdr Codex quota block also remains in force.
Independent review and runtime enforcement are pending.

Validation for this amendment used `git diff --check`,
`python3 -B library/notes-src/build.py --check`,
`python3 -B library/electronics-src/build.py --check`, and
`python3 -B library/arm-src/build.py --check`. All exited 0. The electronics
check initially found stale robotics HTML at the baseline. Refreshing it from
the existing source restored the check. Manifest schema, registry seed and
new document links passed local validation. The library checks establish
reproducible HTML. They do not rerun the worked program suite. No Nix build,
quota fixture, live provider integration or T14 hardware test was run.

Follow-up validation ran the electronics guide's `--check-code` against
`8ea52ce`, with the existing hash-locked Alpine inputs mirrored in a
temporary directory for the assembly guests. Result was 811 passed, zero
failed and zero skipped. This verifies the examples, including the assembly
in QEMU. The [offline reference checks](../library/INVENTORY.md#local-language-reference-candidates-2026-12-03)
record the Rust importer repair, passed static link audit and offline browser checks. The Rust importer candidate is `ef1cf18cce60bd80c6969a2a813e5ffb328be3b1`.

The owner supplied Kingdom Hearts menu screenshots and the Re:Collection
pack under `kingdom-hearts/` in the primary worktree. The
[reference inventory](proposal/compositor-prototype.md#owner-provided-design-references)
records the shared lookup and observed design cues.

A15 applies the local Jon’s Arm Reference layout to other offline
references. Guides have canonical topic directories under `library/reference/`
and keep their original flat HTML paths for existing links. The C, C++, Go
and Rust importers share the Arm layout and retain distinct output roots.
The electronics guide is outside A15. Reproduction checks passed for all
reference builders. Offline Chromium matched the Arm layout metrics at 390
and 1,280 pixels and exercised Rust navigation and search. A static scan
found no unresolved local paths or active external links in the generated
non-Arm reference pages.

A clean extraction of `0a9566f` reproduced all four full reference shelves
byte for byte. The [enforcement evidence](engineering/telemetry.md) records
why Herdr 0.9.5 automated prompt transport remains ineligible. No agents
were contacted during verification.

## Prior design checkpoint (2026-12-02)

Stopped at the **EGM design checkpoint**. Nothing has been implemented. No Nix
code exists yet.

| Step | State | Evidence |
| --- | --- | --- |
| Read-only discovery of repo, older projects, Herdr, EGM, tools | Done | This file, [audit](audit/historical-audit.md) |
| Charter persisted with owner amendments A1 to A12 | Done | [CHARTER.md](CHARTER.md) |
| Offline library imported | Done | [library/](../library/README.md); `python3 -B build.py --check` exit 0 at `library/electronics-src`; tampered copy exit 1 |
| Historical audit | Done, first pass | [audit/historical-audit.md](audit/historical-audit.md) |
| Architecture proposal and OS comparison | Draft | [proposal/architecture-proposal.md](proposal/architecture-proposal.md) |
| Codex independent analysis | **Blocked: Codex usage limit** | Codex pane reported "You've hit your usage limit ... try again at Dec 4th, 2026 3:47 AM". Task saved in [egm/pending/](egm/pending/) |
| EGM brainstorm Goldfish review | Done, iteration 1: 7 of 7 lenses completed (8 Blockers, 72 Majors, 41 Nits raw; 7, 24, 16 after merging) | [egm/concepts_brief.md](egm/concepts_brief.md); raw reports in [egm/brainstorm-2026-12-01/](egm/brainstorm-2026-12-01/). Owner asked "run the goldfish review" on 2026-12-01 |
| Proposal revised for Goldfish findings | Not started | Waits for the owner's answer on how to address the brief |
| Offline library requirements recovered from the owner's November requests | Done | [library/REQUIREMENTS.md](../library/REQUIREMENTS.md); replaces the guesswork in [proposal/library-coverage.md](proposal/library-coverage.md) |
| Offline library sources pinned and mirrored locally | Done: 269 records, all matching the local mirror; five ETH readings need a browser download | [library/INVENTORY.md](../library/INVENTORY.md); files in the ignored `library/mirror/` |
| Offline library design | Draft for the owner; nine decisions L1 to L9 | [proposal/library-design.md](proposal/library-design.md) |
| Offline library content (quizzes, multi-language code, RF and high-speed chapters, hardware topics, component chapters) | In progress by owner request. Done: chapter 13, transmission lines (35 keyed equations, field-solved line cross-sections, 8 programs in C, Rust, Go, Python and Verilog); turnable 3D figures (charter A12): 19 equation views in AC, digital, robotics, resistors, capacitors and inductors, 4 models in chapter 13; worked programs in C, Rust, Go, Python and Verilog for the keyed equations of every chapter that has them: 143 sets, 715 programs, each set printing identical output in all five languages, with clocked Verilog hardware and testbenches where a circuit fits (gates, adders, counters, PWM, filters, quadrature decoder, stepper sequencer, debouncer, UART, SPI, open-drain I2C, WS2812 transmitter, key-matrix scanner, touch timer, EEPROM header check, digital potentiometer, capacitor code decoder, buck converter PWM counter and current accumulator, half-bridge dead-time generator, triac phase-control firing counter, odd-ratio clock divider with 50 % duty, FPGA 4-input lookup table, DRAM address mapper, SEC-DED Hamming encoder and decoder, RTC trim divider, relay pull-in and PWM-hold driver, seven-segment decoder and digit scanner). Owner request of 2026-12-01: chapters on parts and their variants (resistors, capacitors, magnetics, discretes, ICs and SoCs, memory including DRAM, other parts) and no "read more" pointers. Done: the pointers are gone and citations sit in one closing Sources table (`books.py`); chapter 14, resistors (16 keyed equations, 10 figures, 9 program sets); chapter 15, capacitors (17 keyed equations, 9 figures, 9 program sets, one 3D view of the anti-resonance); chapter 16, inductors, ferrites and transformers (13 keyed equations, 12 figures, 7 program sets, one 3D view of a ferrite bead's impedance); chapter 17, diodes, transistors and power switches (20 keyed equations, 14 figures, 10 program sets, no 3D view because none of its equations is a line, curve or angle better turned than drawn); chapter 18, integrated circuits, microcontrollers and SoCs (18 keyed equations, 14 figures, 10 program sets, no 3D view, for the same reason); chapter 19, memory: SRAM, DRAM, flash and the rest (19 keyed equations, 16 figures, 10 program sets, no 3D view, for the same reason); chapter 20, other parts: crystals, protection, switches, relays, connectors, displays, antennas and batteries (28 keyed equations, 19 figures, 11 program sets, no 3D view, for the same reason). With chapter 20 the parts chapters the owner asked for are complete | `python3 -B build.py --check` exit 0 and `python3 -B build.py --check-code` exit 0 (715 passed, 0 failed, 0 skipped) at `library/electronics-src`, at the chapter 20 commit; headless Chromium on chapters 0, 12, 19 and 20: no script errors or policy violations, the 3D view on chapter 16 turns on drag; chapter 13 page byte-identical after the `books.py` refactor |
| Arm reference pages (charter A10) | Done: 4,285 pages, no links off the machine | `python3 -I build.py --check` exit 0 at `library/arm-src` on 2026-12-01; all pages parse as XML, 65,925 links resolve |
| Owner's commercial textbooks | Resolved (charter A11): chapters are rewritten from them in our own words, complete on substance, cited by chapter, section and page; the books stay out of the repository | Owner's messages of 2026-12-01 |
| Owner decisions D1 to D17 | Open | Proposal section 14 |

## Reference library handoff (2026-12-02)

The [reference shelf](../library/reference/index.html) now has eleven guides
for the NixOS workflow, including Neovim, Zephyr and KiCad. Gemini supplied
the shelf copy in `3a07ab9`. Codex supplied the guides in `d021363` and
addressed the [independent comprehension review](egm/reference-review.md).
The two queued architecture reviews remain open in their original order.

## Environment facts recorded at the design checkpoint

* Development host: MacBook M2, macOS 27.0.1, 16 GB. QEMU present. **Nix not installed** (decision D5).
* Herdr 0.9.5, running inside Herdr. Claude: workspace `wB`. Codex: agent `dotfiles-codex`, pane `wD:p1`, worktree `/Users/gluppler/.herdr/worktrees/dotfiles/codex` on branch `codex`.
* EGM: installed for Codex only (`egm@egm`, revision `4693375`, files at `~/.codex/.tmp/marketplaces/egm`). Not installed as a Claude Code plugin, so Claude's Goldfish reviewers run as general-purpose subagents told to read the persona file. A marker probe on 2026-12-01 showed these subagents receive no conversation, no `CLAUDE.md` and no memory. They do receive the git status snapshot (branch and commit titles) and the commit-attribution reminder.
* Branch `design/initial-architecture`. Nothing pushed.

## Recover pending reviews after authorized reactivation

Read the shared local registry and follow [model routing](engineering/model-routing.md).
The historical reset timestamp does not authorize a check or dispatch. An
eligible peer may claim the queued reviews when the fresh-context and
independence requirements are met. Use the exact review candidate in a clean
isolated worktree. Start with [task 1](egm/pending/codex-task-1.md) while the
reviewer is blind to the proposal, then [task 2](egm/pending/codex-task-2.md).
Record reports, unresolved findings and decisions in this ledger and
[decisions.md](decisions.md).

### Prior next step (2026-12-02)

The offline library is the main priority (charter A9). The chapters on
parts asked for on 2026-12-01 are done: 14, resistors; 15, capacitors; 16,
inductors, ferrites and transformers; 17, diodes, transistors and power
switches; 18, integrated circuits, microcontrollers and SoCs; 19, memory; and
20, other parts (crystals, protection, switches, relays, connectors, displays,
antennas and batteries). Each has figures, keyed equations, programs in five
languages and a closing Sources table. The Smith chart, RF, electromagnetism and FPGA chapters remain open. Both `library/reference/` and `library/secret-knowledge/` already
have generated guide pages. The owner still answers decisions L1 to L9 in
[proposal/library-design.md](proposal/library-design.md); pages can now carry
a script pinned by hash (charter A12), which a quiz script could use too. After that, revise the architecture proposal for the Goldfish brief
(owner decisions are listed at its end), and route the revised candidate to an eligible independent reviewer.
