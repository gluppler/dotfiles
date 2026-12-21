# Desktop resource budgets

The owner set a **512 MiB whole-system ceiling with the browser closed**
on 2026-12-12. It covers both idle and active desktop use.
Continue reducing usage below that ceiling while retaining
Quickshell, full image quality, input responsiveness and every required
desktop feature. The [65,536-byte module limit](sizecoding.md) still applies
independently to source, generated files and release executables.

## Whole-system acceptance

Capture idle and then active core during one boot of the
installed x86-64 revision. Keep the same display, renderer and services.
Let each workload settle for 60 seconds.
Collect CPU and wakeups separately from memory. Sample memory five times
per workload, five seconds apart, keeping the applications open.

| Capture | Workload | Ceiling |
| --- | --- | --- |
| `idle-memory.json` | Signed-in desktop with the dashboard and no foreground applications. | 512 MiB |
| `active-core-memory.json` | Yazi, Neovim in tmux, and the Command Menu, with the browser closed. | 512 MiB |
| `browser-memory.json` | Open LibreWolf on the stock Journal after the core run. | Optional measurement |

Run the collector as the signed-in desktop user from a separate SSH
session. Keep the desktop unlocked. Start with an empty desktop and wait
60 seconds. The capture files include process names. Keep them private.

```sh
capture_directory=$(mktemp -d)
python3 -B tools/mem_kib_audit.py --capture-memory > "$capture_directory/idle-memory.json"
```

Open Yazi, Neovim in tmux, and the Command Menu. After 60 seconds run
the remaining commands in the same SSH session.

```sh
python3 -B tools/mem_kib_audit.py --capture-memory > "$capture_directory/active-core-memory.json"
python3 -B tools/mem_kib_audit.py --memory-ceiling "$capture_directory"
```

Each capture contains `mode` set to `memory` and a `samples` array. Record
the start of each sweep in `mono_start_ns` and its duration in `sweep_ns`.
Both are positive integers in nanoseconds on the same monotonic clock.
The next sweep can start once the previous one ends. Keep starts at least
five seconds apart within a workload. For idle and active core, include
a nonempty `tasks` array with the Linux `comm` name of each observed process.

For every required sweep, the collector records `session_lock.before`
and `session_lock.after`. Both checks must find an active
`graphical-session.target`, a loaded and inactive `swaylock.service`, and
no `workstation-screen-locked` entry in the desktop user's `/run/user/UID`.
The `mono_ns` timestamps must bracket the sweep and increase strictly
across both workloads. Take a fresh reading before active core.
A check five seconds or more from its boundary is stale. Time the
first check from the start of the service query and the second through
the end of the query so any delay counts.
An unknown check or a swaylock task invalidates the sample. These
observations cover the sweep boundaries and the process inventory.
Keep the session unlocked throughout the run.

Record the raw `MemTotal`, `MemAvailable`, `SwapTotal` and `SwapFree` counters from
[`/proc/meminfo`](https://docs.kernel.org/filesystems/proc.html) in
`system_kib`. The check recomputes `MemTotal − MemAvailable`. Each of the ten
required observations must be at most **524,288 KiB**. Missing or malformed
required captures, short sample intervals, overlapping or reversed windows
and changes in `MemTotal` fail the check. The checker also rejects known
LibreWolf, Firefox, Chrome and Chromium process names in either workload.
Close all browsers and repeat the run.
Never subtract a browser process estimate from the system total.
Older captures without lock observations still report memory and swap
statistics. They fail the current acceptance check. Keep boot and
application evidence alongside each run. A process name alone cannot
establish which windows or workloads were active.

If present, the browser capture has its own `valid` flag and errors.
Its `ceiling_kib` and `passed` fields are `null`. Browser usage and
browser capture errors do not affect the desktop verdict or exit code.
Report median and maximum usage for each workload, including swap.
Inspect the workload, swap activity, CPU, wakeups and frame times before
accepting a change. Keep process PSS and graphics allocations separate
from the system estimate to avoid counting shared pages twice.

Run final resource tuning on the [x86-64 ThinkPad T14 Gen 2](t14-hardware-discovery.md)
with 16 GB of RAM and Intel Iris Xe graphics (`i915`). Use the running
kernel's `MemTotal` for each measurement. Keep VM functional results
separate from physical performance measurements.

## Fresh boot at `3b52d9d8d`

**All ten readings exceeded 512 MiB.** The owner
[rebooted the ThinkPad](phase-11-session-validation.md#after-reboot-at-3b52d9d8d)
on 21 December. Linux 6.18.66 reported 16,092,060 KiB of RAM. All three
displays ran at 1920 × 1080 and about 60 Hz. The laptop used 125% scale
and both external displays used 100%. Each had the full dashboard.

The first idle attempt stopped before sampling because a terminal was
open. The owner closed it. The repeat had no windows. For active use,
one Foot window ran Yazi and another ran Neovim in tmux. The Command
Menu held search focus. Each workload settled for a minute before a
minute of CPU and network measurements and five memory samples at least
five seconds apart. Both capture checks passed with the browser closed
and the desktop unlocked. The test closed both windows, removed its
temporary files and verified workspace focus and dashboard preferences.

| Workload | Median KiB | Range KiB | Peak above 512 MiB, KiB | CPU across eight logical CPUs | Swap KiB |
| --- | ---: | ---: | ---: | ---: | ---: |
| Idle | 1,114,748 | 1,110,424–1,123,304 | 599,016 | 0.094% | 0 |
| Active core | 1,190,088 | 1,189,608–1,191,084 | 666,796 | 0.505% | 0 |

Compared with the [previous fresh boot](phase-11-session-validation.md#after-reboot-at-4662da5f3),
the medians were 33,332 KiB lower at idle and 66,968 KiB lower during
active use. Several changes landed between boots. These runs cannot
isolate the effect of any one change.

| Process | Idle PSS, KiB | Active PSS, KiB | Idle private, KiB | Active private, KiB |
| --- | ---: | ---: | ---: | ---: |
| Quickshell | 152,661 | 162,191 | 121,732 | 131,888 |
| Niri | 76,611 | 82,068 | 53,628 | 53,364 |

These separate readings count private clean and dirty pages together.
The Intel driver reported shared buffers for both clients. Adding GPU
residency to process memory or system usage would count shared pages twice.

Individual CPU use ranged from 0.050% to 0.167% at idle and from 0.417%
to 0.617% during active use. The network counters include SSH traffic.
In each minute Ethernet recorded 44 receive drops and Wi-Fi recorded two.
Neither interface reported errors or transmit drops. The
[cause of the receive drops](#ethernet-and-wi-fi-receive-drop-audit) remains open.

| Interface | Idle bytes in / out | Active bytes in / out |
| --- | ---: | ---: |
| Ethernet | 7,976 / 1,022 | 15,294 / 1,088 |
| Wi-Fi | 2,070 / 0 | 9,588 / 0 |

The private records are `hr/idle-empty.log`, `hr/active.log` and
`hr/results.log` under `daily-driver-state/validation/codex-resume-20261220/`
in the Git common directory.

## ThinkPad, three displays, 21 December 2026

**All ten readings exceeded 512 MiB.** Linux 6.18.66 reported
16,092,044 KiB of RAM. The owner switched the running system to
`3d9ff8656` after the [dock test](t14-hardware-discovery.md#docked-lid-and-locked-resume-on-21-december-2026).
Three full dashboards ran at 1920 × 1080 and about 60 Hz. The laptop
used 125% scale and both external displays used 100%.

The desktop had no windows at idle. For active use, one Foot window
ran Yazi and another ran Neovim in tmux. Command Menu search had focus.
Both workloads ran with the browser closed. Each settled for 60 seconds
before a separate minute of CPU and network measurements, followed by
five memory readings five seconds apart. The screen locked during
the first active attempt. The figures below use the unlocked repeat.

| Workload | Median KiB | Range KiB | Peak above 512 MiB, KiB | CPU across eight logical CPUs | Swap KiB |
| --- | ---: | ---: | ---: | ---: | ---: |
| Idle | 1,435,260 | 1,431,336–1,438,120 | 913,832 | 0.177% | 0 |
| Active core | 1,496,492 | 1,493,604–1,505,388 | 981,100 | 0.534% | 0 |

Individual CPU use ranged from 0.100% to 0.283% at idle and from
0.367% to 0.634% during active use. Each minute included SSH and
recorded 44 Ethernet and two Wi-Fi receive drops. Neither interface
reported errors or transmit drops.

| Interface | Idle bytes in / out | Active bytes in / out |
| --- | ---: | ---: |
| Ethernet | 18,644 / 4,424 | 52,628 / 1,436 |
| Wi-Fi | 12,459 / 530 | 46,294 / 0 |

Separate samples put Quickshell at 193,922 KiB PSS idle and
199,123 KiB active. Niri used 77,394 and 83,164 KiB PSS respectively.
The cleanup script left one Yazi window open. We verified that the test
owned it and closed it. A second check found the original workspace,
zero windows, three dashboards and unchanged preferences.

### What changed since login

Idle median usage rose by 287,180 KiB since the
[fresh boot at `4662da5f3`](phase-11-session-validation.md#after-reboot-at-4662da5f3).
The later run followed builds, a suspend, display changes and a system
switch. The comparison cannot isolate the effect of the dashboard change.

| Counter from a separate idle reading | Fresh boot, KiB | Later, KiB |
| --- | ---: | ---: |
| Unreclaimable slab (`SUnreclaim`) | 106,324 | 224,080 |
| Shared memory (`Shmem`) | 296,872 | 352,392 |
| Anonymous pages (`AnonPages`) | 247,012 | 284,836 |
| Reclaimable kernel memory (`KReclaimable`) | 30,828 | 582,056 |

The largest increase shown is reclaimable. Linux already credits part
of it to available memory. These readings cannot attribute the increase
in unreclaimable slab to a specific cache. Keep the process and graphics
measurements separate from the system totals.

### How Linux counted available memory

Two earlier sets of five readings on this ThinkPad reproduced
[`si_mem_available()`](https://github.com/gregkh/linux/blob/v6.18.66/mm/show_mem.c#L30-L68)
exactly. These were accounting checks outside the idle and active runs.
The zone data stayed the same across each reading. The page size was
4 KiB and the watermark boost was zero.

For each zone, add the high watermark to the largest protection value
from that zone's index onward. Cap the sum at its managed page count.
The [reserve calculation](https://github.com/gregkh/linux/blob/v6.18.66/mm/page_alloc.c#L6024-L6053)
gave 3,840 pages for DMA, 16,940 for DMA32 and 21,908 for Normal.
Movable and Device contributed no reserve. The total was 170,752 KiB.
The [low watermarks](https://github.com/gregkh/linux/blob/v6.18.66/mm/vmstat.c#L1688-L1702)
totalled 84,600 KiB, including 32 pages from Movable.

Work in whole pages. Start with free pages minus the reserve. Add
active and inactive file pages as one pool, then add
[`KReclaimable`](https://github.com/gregkh/linux/blob/v6.18.66/fs/proc/meminfo.c#L99-L102)
once. For each pool deduct the smaller of half the pool rounded down
and the total low watermark. Clamp the result at zero.

Both pool deductions reached 84,600 KiB in each of the ten checks.
The first reading in KiB was
`6,848,032 + 7,461,568 + 557,064 − 170,752 − 84,600 − 84,600 = 14,526,712`.
The 339,952 KiB deduction is part of the estimate. It varies with
the counters and cannot count as savings. The fresh boot above
had only 30,828 KiB of reclaimable kernel memory.

### Power during undocking and reconnection

Both runs used the [portable configuration](t14-hardware-discovery.md#9-installed-portable-configuration-on-20-december-2026).
UPower was active. TLP and thermald were absent. All eight logical
CPUs reported `intel_pstate`, `powersave` and `balance_performance`
on both power sources.

At `59c22d36d` on battery, the laptop used only the internal display.
Its backlight read 3,103 of 19,393. The
[battery energy counter](https://docs.kernel.org/6.18/power/power_supply_class.html)
fell from 43,150,000 to 43,090,000 µWh in 60.065 seconds, an estimated
**3.596 W** over that interval. On AC at `3d9ff8656` all three
displays were active. The battery reported `Not charging` during
60.059 seconds. Wall power remains unknown. Neither interval had
readable Intel package energy counters as an ordinary user.

The [power tool](../../tools/power_evidence.py) accepted each recording
separately. Its comparison rejected the display mismatch and withheld
the package difference. Repeat both intervals on one system revision
with the same displays, brightness and workload. Measure AC input
separately at the wall.

The private evidence is under the Git common directory in
`daily-driver-state/validation/codex-resume-20261220/`. See
`live-3d9/` for the two workloads and cleanup, `size1/` for the fresh
boot and `zone1/` for both calculations. Match the system switch in
`zone1/power/switch.log` to the display snapshots in
`dock-live/{undocked,reconnected,stock-layout}.log`. The power recordings
are in `dock-live/{battery-single,ac-reconnected}.log` and the replay
is in `agy-power3/`.

## Quickshell allocation arenas

The [stock build](../../pkgs/quickshell-build.patch) sets the default
maximum for jemalloc's [automatic arenas](https://jemalloc.net/jemalloc.3.html#opt.narenas)
to two in the Quickshell executable. The ThinkPad's previous limit was
32. Fewer arenas can reduce fragmentation at the cost of more contention
between threads. Quickshell also limits the largest allocation that
jemalloc can [cache per thread](https://jemalloc.net/jemalloc.3.html#opt.tcache_max)
to 2 KiB. Each thread can cache multiple objects. The
[configuration order](https://jemalloc.net/jemalloc.3.html#tuning)
lets users override either setting through `MALLOC_CONF`. The patch sets
no environment variable for other programs.

After switching generations, sign out and back in to start the new
executable. A [configuration refresh](../../config/quickshell/refresh.sh)
alone leaves the old process running.

The [flake check](../../dev/nixos-checks.nix) reads the packaged
executable's allocator statistics with the defaults and with overrides
of seven arenas and 8 KiB. It also round-trips typed lists, Japanese text and
a nested JSON object. The build uses Qt's
[sequence](https://doc.qt.io/qt-6/qmetasequence.html) and
[association](https://doc.qt.io/qt-6/qmetaassociation.html) iterables
and [CMake's current directory command](https://cmake.org/cmake/help/latest/command/make_directory.html).
The T14 build cleared six Qt and 19 CMake deprecation warnings. Upstream
compiler warnings remain, including strict aliasing and missing returns.
The stripped x86-64 executable grew from 10,526,896 to 10,527,352 bytes.
The closure grew by the same 456 bytes to 1,099,239,328 bytes with
unchanged external references.

### ThinkPad allocator comparison

On 21 December 2026 the ThinkPad ran a private 2560 × 1440 Niri 26.04
display on Weston GL with Intel Iris Xe graphics. It ran Linux 6.18.66
on AC with the balanced profile. The installed desktop stayed open.
Both runs used the Home Manager files from `3d9ff8656` and Quickshell
0.3.2. Only the Quickshell package changed.

Two batches warmed up each binary, then ran six pairs of fresh shell
processes apiece. The first binary alternated within each batch and
the second batch reversed the order. Idle and active readings use the
median of three samples about 0.75 seconds apart. Active means Yazi,
Neovim in tmux and the launcher with search ready. Each trial then
opened Pause, closed the apps and sampled the shell again.

| Quickshell PSS, KiB | Previous median | Patched median | Median paired change | Range of paired changes |
| --- | ---: | ---: | ---: | ---: |
| Idle | 106,510 | 104,102 | −1,881.5 | −4,104 to −381 |
| Active | 117,592.5 | 114,504.5 | −3,290 | −4,033 to −713 |
| Pause | 125,395 | 123,953.5 | −1,368 | −4,092 to +201 |
| 1.55 seconds after closing | 118,653 | 121,041 | +1,683 | −3,817 to +6,957 |
| 5.55 seconds after closing | 118,686 | 113,636 | −5,044 | −10,455 to +1,828 |
| 13.55 seconds after closing | 117,429.5 | 106,639 | −10,823.5 | −12,828 to −4,386 |

Each change compares two trials in the same pair. Anonymous PSS fell
in all 12 pairs at idle, under load and at the last reading. At idle
the median saving was 4,370 KiB. File-backed PSS rose by a median
2,433.5 KiB. The previous build could share pages with the installed
shell. A separate six-pair pilot used one executable and changed only
the arena limit at startup. Its median PSS savings were 3,854 KiB idle,
5,373 KiB active and 13,516.5 KiB at the last reading.

Over about 22 seconds per trial, Quickshell took a median 1,808.5 fewer
minor faults. Its paired CPU difference was zero at the median and ranged
from −80 to +50 ms at 100 ticks per second. The Intel resident allocation
varied in both directions. Neither Niri nor Quickshell used swap. These component
measurements leave the [installed memory target](#thinkpad-three-displays-21-december-2026)
open.

For timing, 12 more pairs logged the same QML events on both builds.
Timing starts in the menu toggle handler. The gaps cover swaps
in the first 300 ms. Values show the previous executable followed by the
patched one. These logs cannot measure physical input or scanout.

| Menu | Median time to first swap, ms | Median gap, ms | 95th percentile gap, ms |
| --- | ---: | ---: | ---: |
| Command, first open | 27 → 28 | 17 → 17 | 35 → 34 |
| Command, reopen | 41.5 → 41 | 17 → 17 | 27 → 28 |
| Pause, first open | 46 → 45 | 17 → 17 | 31 → 31 |
| Pause, reopen | 45 → 44 | 17 → 17 | 26 → 29 |

All 24 comparisons matched Foot geometry and focus. They covered
dashboard toggling with `Super+I`, calendar dismissal and shell restart
at 2560 × 1440 with 100%, 125% and 150% scaling and at 1920 × 1080 with
125% scaling. An initial run timed out on the previous build because
the private compositor and shell looked in different configuration
directories. The repeat shared the same Quickshell files. The 1080p
run also loaded the generated Foot configuration.

At 150% the capture tool returned 2560 × 1439 for both builds.
The 100% desktop, launcher, Pause, calendar and restored window
captures differed by at most one RGB level below the bar in the left
80% of the image. The clock and live counters varied. Private records
are in `allocator/`, `arenas1/`, `arena-view2/` and `arena-hd/`
under the same evidence directory as the three-display test.

### Quickshell thread caches on the ThinkPad

On 21 December the ThinkPad compared five size limits and a shorter
[dirty page decay time](https://jemalloc.net/jemalloc.3.html#opt.dirty_decay_ms).
All 54 trials used the same two-arena executable. Each group of six
rounds tried the stock defaults and two alternatives in all six orders.
At one second instead of ten, decay raised active PSS in every round
and added a median 1,640 minor faults. Keep the ten-second default.

Limiting the cached allocation size to 256, 512, 1,024, 2,048 or 4,096
bytes reduced idle and active PSS in all six rounds per limit.
The 1 KiB limit saved the most with both apps open. In a separate
12-round comparison of 1, 2 and 32 KiB, the 2 KiB setting used less
memory than 32 KiB after repeated menu openings in ten rounds. The
1 KiB setting did so in eight. Paired median CPU changes were −5 ms
at 2 KiB and +20 ms at 1 KiB. We chose 2 KiB for the packaged test.

The packaged comparison used two sets of six pairs with opposite
starting orders. Each set warmed both builds once. The ThinkPad ran
Niri 26.04 on one private 2560 × 1440 Intel display at 60 Hz under
Weston GL, on AC with balanced power. Both Quickshell 0.3.2 builds
used the same Home Manager files and no `MALLOC_CONF` override.
The [arena comparison](#thinkpad-allocator-comparison) describes
the workload. Values are Quickshell PSS in KiB. Changes use differences
within each pair. Negative values mean the new build used less.

| State | 32 KiB median | 2 KiB median | Paired median | Paired range | Pairs lower |
| --- | ---: | ---: | ---: | ---: | ---: |
| Idle | 103,905.5 | 101,880 | −1,987.5 | −4,581 to −341 | 12/12 |
| Core apps and launcher | 114,423.5 | 111,151 | −3,336 | −5,350 to +151 | 11/12 |
| Pause | 124,827 | 120,003 | −4,523.5 | −6,396 to +6,036 | 10/12 |
| 1.55 seconds after closing | 120,093.5 | 115,695.5 | −3,404 | −11,074 to +5,563 | 8/12 |
| 5.55 seconds after closing | 114,877 | 114,075.5 | −3,646 | −9,128 to +7,263 | 7/12 |
| 13.55 seconds after closing | 106,065.5 | 103,834.5 | −1,985 | −7,366 to +5,561 | 9/12 |

Across each roughly 22-second measurement, Quickshell CPU time changed
by a paired median of −10 ms (−60 to +80 ms). Quickshell's Intel render
time changed by +2.5 ms (−24.7 to +14.9 ms). Quickshell had no major
page faults in those intervals. Neither Niri nor Quickshell used swap.
Executable and closure sizes matched the earlier two-arena build.
Both builds emitted the same 214 compiler warnings by category and
no deprecation warnings.

Twelve additional pairs measured Qt frame swaps in the first 300 ms
after each menu toggle. The median gap was 17 ms in every group.
The table gives the 32 KiB result followed by the 2 KiB result.
These timings exclude physical input and display scanout.

| Menu | Median time to first swap, ms | 95th percentile gap, ms |
| --- | ---: | ---: |
| Command, first open | 28 → 28.5 | 34 → 34 |
| Command, reopen | 42 → 42.5 | 28 → 28 |
| Pause, first open | 45 → 46 | 30 → 31 |
| Pause, reopen | 44.5 → 45 | 29 → 23 |

Foot geometry and focus matched in all 24 comparisons across the
four resolution and scale combinations in the arena test. The 150%
captures again measured 2560 × 1439. In seven pairs of saved images
at 1440p (100%) and 1080p (125%), the left 80% below the bar differed
by at most one RGB level. Larger differences appeared in the bar and
dashboard, where the clock and counters change.

The private `dt/` and `dt-*/` records under
`daily-driver-state/validation/codex-resume-20261220/` contain the
scripts, results and image hashes. The [three-display target](#thinkpad-three-displays-21-december-2026)
still needs a whole-system measurement after sign-in.

## Quickshell modules for Niri

The [host overlay](../../hosts/nixos/default.nix) disables the optional
Hyprland and i3/Sway modules in Quickshell 0.3.2. The stock desktop
uses [Niri IPC](../../config/niri/Adapter.qml). Personal QML that
imports either removed module needs a different Quickshell build.
Sign out and back in after switching generations to start the new binary.

Quickshell's [build options](https://github.com/quickshell-mirror/quickshell/blob/v0.3.2/CMakeLists.txt#L58-L73)
control [toplevel export](https://github.com/quickshell-mirror/quickshell/blob/v0.3.2/src/wayland/screencopy/CMakeLists.txt#L19-L29)
separately from the Hyprland module. The [flake check](../../dev/nixos-checks.nix)
reads the packaged executable's feature list and checks
[ten settings](../../dev/tests/quickshell-features.txt), including both
standard capture paths, layer shell and session locking.

On 21 December the ThinkPad built both packages from the same locked
inputs. Only the two module families and the separate export path
changed among 33 reported options. The seven removed QML module
descriptors all belonged to those families. External store references
matched. The executable sizes below exclude the launcher wrapper.
Package and closure sizes are serialized Nix archive bytes.

| Size in bytes | At `e34e72cf4` | Niri build | Reduction |
| --- | ---: | ---: | ---: |
| Quickshell executable | 10,527,352 | 9,645,920 | 881,432 |
| Quickshell package | 10,922,656 | 10,000,200 | 922,456 |
| Package with dependencies | 1,099,239,328 | 1,098,316,872 | 922,456 |

Both builds passed 19 Qt test runs. Compiler warnings fell from 214
to 132, including 80 fewer strict-aliasing warnings. Neither build
reported a deprecation warning.

**The package is smaller. The RAM result is inconclusive.** Twelve
pairs repeated the [thread cache workload](#quickshell-thread-caches-on-the-thinkpad)
with the 2 KiB limit on both builds. The second set of six reversed
the order. The table reports Quickshell PSS in KiB. Each change is the
new build minus the old one within the same pair.

| State | Paired median | Paired range | Pairs lower |
| --- | ---: | ---: | ---: |
| Idle | +214 | −2,534 to +1,799 | 5/12 |
| Core apps and launcher | −500 | −2,383 to +1,602 | 8/12 |
| Pause | −644.5 | −2,532 to +1,940 | 8/12 |
| 13.55 seconds after closing | −411 | −7,581 to +6,854 | 9/12 |

Over roughly 22 seconds per run, Quickshell's median paired change
was −10 ms of CPU time (−50 to +50 ms) and +0.9 ms of Intel render
time (−22.8 to +10.1 ms). Neither Quickshell nor Niri swapped.
The IPC check for launcher search readiness took 65.7–112.8 ms
before and 66.4–81.3 ms after. Its paired median changed by +0.1 ms.

Two sets of 12 more pairs measured Qt frame swaps for 300 ms after
each menu toggle. The second set reversed the starting order. On
Command Menu reopen, the 95th percentile gap rose from 25 to 30 ms
in the first set. Both builds measured 28 ms in the second. The
table pools both sets, with the earlier build first. All eight
groups had a median gap of 17 ms. These timings exclude input
hardware and display scanout.

| Menu | Median time to first swap, ms | 95th percentile gap, ms |
| --- | ---: | ---: |
| Command, first open | 27 → 27 | 35 → 35 |
| Command, reopen | 41 → 41 | 28 → 28 |
| Pause, first open | 48.5 → 46 | 29 → 31 |
| Pause, reopen | 45 → 45 | 30 → 30 |

Foot geometry and focus matched in 24 comparisons at 1440p (100%,
125%, 150%) and 1080p (125%). At 150% both captures measured
2560 × 1439. In seven image pairs at 1440p (100%) and 1080p (125%),
the left 80% below the bar differed by at most one RGB level.
The bar and dashboard include changing readings.

The private `qc/` and `qc-*/` records under
`daily-driver-state/validation/codex-resume-20261220/` contain the
build reports, replay scripts, measurements and image hashes.

## ThinkPad, three displays, 20 December 2026

One terminal was open, with no browser. This workload falls outside
both acceptance cases. The first observation stopped when the installed
system changed. On the next run, system `fl5klpwx` matched the package
helper and the shell, gauges, status and cover art files at `6270c4bf5`.
All three 1920 × 1080 displays were on, each with a dashboard. The two
external panels used 100% scale and the laptop used 125%.

After a minute to settle, CPU use over the next minute was 0.381%
across eight logical CPUs (0.300–0.550% individually). Five subsequent
memory samples ranged from 1,442,076 to 1,447,584 KiB, with a median
of **1,445,124 KiB** and zero swap use. Quickshell accounted for
209,782 KiB PSS in a separate reading. The whole system still exceeded
512 MiB before the [buffer comparison](#quickshell-depth-and-stencil-buffers).

The minute included SSH. Ethernet received 52,201 bytes and sent 2,258.
Wi-Fi received 37,539 and sent 62. Ethernet counted 44 receive drops,
the same count as on 17 December. Wi-Fi counted none. Neither interface
reported errors or transmit drops. These counters cannot identify the
cause. The private script and results are in
`daily-driver-state/validation/codex-resume-20261220/gal1/observed-updated.*`
under the Git common directory.

After the owner rebooted to `4662da5f3`, median RAM use was 1,148,080 KiB
at idle and 1,257,056 KiB with the core applications open. Both exceeded
the ceiling. See the [installed results and workload checks](phase-11-session-validation.md#after-reboot-at-4662da5f3).

### Ethernet and Wi-Fi receive drop audit

A read-only 60.005-second counter audit on Linux 6.18.66 (`ThinkPad T14 Gen 2i`,
system generation `54581fbf3` unchanged before and after, `NetworkManager` and
`systemd-resolved` active, zero packet capture) inspected the interface,
softnet, and protocol counters using
`python3 -B tools/rx_drop_audit.py --capture --seconds 60 --json`, tracking
hardware error counters and `rx_dropped` independently per
[Linux 6.18 networking statistics](https://docs.kernel.org/networking/statistics.html):

- **Link / carrier loss (0):** `carrier` remained `1`, `operstate` remained
  `up`, and `carrier_changes` stayed unchanged on both `enp0s31f6` and
  `wlp0s20f3`, with no `e1000e` errors or link flaps in the kernel journal.
- **Driver / NIC hardware errors (0):** all `/sys/class/net/<iface>/statistics/*`
  error counters (`rx_missed_errors`, `rx_fifo_errors`, `rx_over_errors`,
  `rx_crc_errors`, `rx_frame_errors`, `rx_length_errors`, and `rx_errors`)
  had zero deltas (`ethtool` is absent on the target profile, so sysfs
  statistics cover the hardware/driver counters).
- **Host-wide softnet / NAPI backlog (0):** `/proc/net/softnet_stat` recorded
  `7,086` processed packets, `0` dropped, and `0` `time_squeeze`.
- **Host-wide L3/L4 protocol and reverse-path filter drops (0):** `/proc/net/snmp`,
  `/proc/net/snmp6`, and `/proc/net/netstat` recorded zero deltas across
  `InUnknownProtos`, `InNoRoutes`, `InDiscards`, `InAddrErrors`, `InHdrErrors`,
  `IPReversePathFilter`, `Ip6InNoRoutes`, `Ip6InDiscards`, and `TCPRcvQDrop`
  (`rp_filter=2` on both interfaces).
- **Per-interface `rx_dropped` (`netdev_rx_dropped_only`):** `enp0s31f6`
  counted `44` receive drops across `21,792` RX packets (`31,426,772` bytes),
  and `wlp0s20f3` counted `2` across `33` RX packets (`3,975` bytes). Six
  10-second sub-intervals recorded a steady wired baseline of `7` drops per
  10 seconds (`7, 9, 7, 7, 7, 7`), including an idle 10-second window with `7`
  RX packets, `7` drops, `0` multicast, `0` IPv4 receives, and `0` IPv6
  receives, and a loaded 10-second window with `21,695` Ethernet RX packets
  that still recorded `7` drops; the single `+2` Ethernet bump in the second
  10-second interval coincided with the `2` Wi-Fi drops.

`/proc/net/ptype` listed only `0800` (IPv4), `0806` (ARP), `86dd` (IPv6), and
`888e` (`af_packet`), which does not identify the dropped frames. Unregistered
L2 EtherTypes or other pre-IP `netdev` RX discards remain a hypothesis
consistent with the counters; identifying exact frame types requires packet
inspection (out of scope for this read-only audit). No host or driver
configuration change is warranted from these counters. The raw private capture
is stored in `daily-driver-state/validation/t14-rx-drop-audit/` under the Git
common directory.

## ThinkPad, three displays, 17 December 2026

The installed three-display desktop exceeded both the **512 MiB** memory
ceiling and the **1%** idle CPU target. The check used Linux 6.18.66,
NixOS build `rkj47y12pya0ysaqarnzd7z6frsbhx3z` (`c555305`), and
the collector at `f3fff99ea`. Two external panels ran at 100% and the
internal panel at 125%, all at 1920 × 1080 and about 60 Hz. Stay Awake
was on. The initial one-minute load average was 0.01 on eight logical CPUs.

The owner authorized temporary test windows. A terminal appeared during
the first idle wait, so that attempt stopped before sampling. The rerun
started with zero windows. The script checked the all-sections setting
(`sections=127`) and observed one dashboard rail per display.
For active core, one Foot window ran Yazi and the other ran Neovim in a
separate tmux session. The launcher’s search field held focus. The tests
used temporary files and isolated cache, state and data directories. Each
phase settled for 60 seconds before a one-minute CPU and network interval,
then five memory sweeps at least five seconds apart. Both phases passed
the workload and lock checks. No browser or swap use appeared.

| Workload | Median KiB | Range KiB | Peak over ceiling, KiB | Aggregate CPU | Context switches |
| --- | ---: | ---: | ---: | ---: | ---: |
| Idle | 1,309,816 | 1,304,780–1,315,692 | 791,404 | 1.840% | 197,893 |
| Active core | 1,375,556 | 1,367,424–1,380,524 | 856,236 | 1.790% | 208,403 |

| Logical CPU | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Idle, % | 1.871 | 1.838 | 2.088 | 1.938 | 1.989 | 1.488 | 1.837 | 1.654 |
| Active core, % | 1.638 | 1.789 | 1.904 | 1.654 | 2.523 | 1.619 | 1.536 | 1.637 |

Quickshell and Niri accumulated 538 and 229 CPU ticks during idle
at 100 ticks per second per logical CPU.
A separate unlocked interval with the dashboard hidden used 0.048%
aggregate CPU, with 4,097 context switches and a median 1,147,756 KiB
in the subsequent five sweeps. Those observations were minutes apart
at different uptimes. Repeat in alternating order before attributing
the difference to a section or effect. Context switches cannot identify
wakeups. A follow-up check found AC power, the balanced profile,
Niri 26.04 and disabled scheduler statistics. The test user could
not read kernel wakeup sources. This run did not trace frame
presentation, GPU utilization or physical input latency.

Both one-minute network intervals included SSH. Ethernet received
6,892 bytes idle and 6,976 active, and sent 574 and 1,280 respectively.
Wi-Fi received 1,494 and 1,124 bytes and sent 424 and 0. Each interval
recorded 44 receive drops on Ethernet and two on Wi-Fi. Both interfaces
reported zero errors and zero transmit drops. The counters do not
identify the cause of the drops.

| System counter, median KiB | Idle | Active core |
| --- | ---: | ---: |
| Total | 16,092,060 | 16,092,060 |
| Available | 14,782,244 | 14,716,504 |
| Cached | 1,724,192 | 1,827,072 |
| Shared memory | 367,396 | 399,180 |
| Reclaimable slab | 134,056 | 135,004 |
| Unreclaimable slab | 118,972 | 119,740 |
| Page tables | 8,460 | 9,736 |
| Kernel stacks | 6,404 | 7,048 |

The process and graphics readings below are snapshots taken after each
series of sweeps. Shared i915 pages overlap other counters. Keep these
figures separate from the whole-system estimate.

| Process | Workload | PSS, KiB | Private, KiB | i915 resident, KiB | Of which shared, KiB |
| --- | --- | ---: | ---: | ---: | ---: |
| Quickshell | Idle | 198,649 | 168,280 | 262,296 | 81,280 |
| Quickshell | Active core | 207,352 | 177,608 | 270,224 | 80,256 |
| Niri | Idle | 77,248 | 54,332 | 172,120 | 130,448 |
| Niri | Active core | 82,578 | 53,896 | 179,952 | 129,424 |

The successful rerun closed all test windows, restored the hidden dashboard and
original workspace focus, and verified the active system was unchanged.
The local evidence directory under the shared Git directory is
`daily-driver-state/validation/stock-x86-native-release/codex-20261216/`.
In `thinkpad-live/`, see `three-full-b.log` for the two workloads,
`three-idle-rkj47-a.log` for the hidden dashboard and `three-full-a.log`
for the interrupted attempt. Each log has a matching `.sh` file.
`three-full-b-host.log` records the follow-up system check.

### Dashboard animation cost

A small change in a reading used to animate the MP and Focus gauges for
420 ms and the card bars for 180 ms. The bars and gauges now use Qt's
[SmoothedAnimation](https://doc.qt.io/qt-6/qml-qtquick-smoothedanimation.html)
to finish small moves sooner. The old durations cap larger moves. The
two-second sampling interval and the HP trail stay the same. Reduced
motion updates the readings immediately.

On 17 December the ThinkPad ran six pairs of 12-second trials in a
private Niri session with one 2560 × 1440 output at 125%. The full
dashboard stayed visible. The order alternated between old first and
new first. Both versions used the same test input in place of live
sampling. After one warm-up reading, CPU followed 3, 2, 1, 2, 4, 1%
and the memory ratio followed 89, 89, 88.5, 89, 89, 88.5%.

| Median per run | Old | New |
| --- | ---: | ---: |
| Quickshell CPU ticks | 59.5 | 11 |
| Niri CPU ticks | 25 | 6 |
| Quickshell i915 render time, ms | 73.1 | 23.3 |
| Niri i915 render time, ms | 708.9 | 142.5 |

CPU ticks sum user and system time in each process. Render time counts
each i915 client ID once per process. Quickshell used 45 to 49 fewer
ticks in every pair. Its ending PSS ranged from 4,012 KiB lower to
3,314 KiB higher. There was no consistent memory saving.

In the first pair of settled captures, 254 of 3,686,400 pixels differed
by at most one level per RGB channel. The captures check the final
picture only. The QML test checks that the small move starts from
the previous value, then settles before the large move. See
`thinkpad-live/idle-control-v1/` in the local evidence directory
above for the replay, log and both captures.

### Wallpaper redraws during dashboard updates

Starting a gauge animation caused an extra swap on both the wallpaper
and the bar. Qt 6.12.0's [threaded render loop](https://github.com/qt/qtdeclarative/blob/v6.12.0/src/quick/scenegraph/qsgthreadedrenderloop.cpp#L992-L999)
requests updates for all its windows when animation starts.
The ThinkPad's Wayland trace showed two or three live wallpaper
buffers at 2560 × 1440. A [buffer release](https://wayland.freedesktop.org/docs/html/apa.html#protocol-spec-wl_buffer-event-release)
allows reuse. Counting those objects cannot establish a RAM saving.

On 21 December, six pairs compared the stock animation with a private
[Canvas callback](https://doc.qt.io/qt-6/qml-qtquick-canvas.html#requestAnimationFrame-method)
on one 2560 × 1440 Niri output at 100%. The order alternated. Both
used the Quickshell build from `cd7479713` on Intel graphics.
After an initial 1% CPU reading, the test supplied 3%, 3%, 2%, 2%,
1%, 1%, 4%, 4%, 1%, 1% at two-second intervals. Memory stayed at 89%.
The swap counts cover the first 300 ms after each of the five
changes. The four intervening repeats caused no swaps in that window.
The final repeat stopped the test timer and falls outside those counts.

| Median per run | Stock | Canvas trial |
| --- | ---: | ---: |
| Wallpaper swaps | 5 | 0 |
| Bar swaps | 5 | 0 |
| Dashboard swaps | 26 | 35 |
| Quickshell CPU time, ms | 120 | 150 |
| Quickshell i915 render time, ms | 20.34 | 13.05 |
| Niri i915 render time, ms | 138.05 | 141.64 |

Over roughly 20 seconds per run, the trial cost 20–50 ms more
Quickshell CPU time in every pair. Its ending PSS ranged from
2,287 KiB lower to 1,021 KiB higher. We kept the stock animation.
The private `wb/`, `rr/` and `rr-pair3/` records under
`daily-driver-state/validation/codex-resume-20261220/` hold the
traces, scripts and results.

### Three-display CPU retest

After `cb64bc551`, the installed dashboard files on system `d8iipwzp`
matched the merged QML byte for byte. A read-only run waited for zero
windows. It checked for an unlocked session with three visible dashboard
rails, all seven sections enabled and the same display modes as above.
No browser or launcher search was active. Across 60 seconds the eight
logical CPUs were 0.100% busy in aggregate. Quickshell used 19 ticks and
Niri used six. The system recorded 9,653 context switches. Five memory
sweeps had a median of 1,410,348 KiB with zero swap used.

An isolated input test ended during the first settling minute, before
CPU sampling began. A second run settled for a full minute without other
test activity. All three connectors reported power on before and after
sampling. Over 60 seconds, aggregate CPU was 0.106% and individual
logical CPUs ranged from 0.050% to 0.167%. Quickshell used 18 ticks,
Niri used five and the system recorded 9,471 context switches. The
median of five memory sweeps was 1,408,580 KiB. Both idle runs met the
1% CPU target. Both exceeded the 512 MiB memory ceiling.

The measurements cover live idle use without the new input service.
They do not isolate the cause of the difference from the earlier
generation. Local logs and read-only scripts are in `thinkpad-live/`
under `vc1-live-observe` and `vc1-live-repeat`.

### Top bar reservation

The visible top bar [reserves its own height](https://quickshell.org/docs/v0.3.2/types/Quickshell/PanelWindow/#exclusiveZone). Its top margin already
counts toward the [Wayland exclusive zone](https://wayland.app/protocols/wlr-layer-shell-unstable-v1#zwlr_layer_surface_v1:request:set_margin).
In the first experiment, giving the right panel its own zone shifted
the cards down on restore even when Niri reported the same terminal
size. That build kept a separate right reservation. The [follow-up
test](#dashboard-reservation) checks both the cards and the terminal.

On the ThinkPad, a private 2560 × 1440 Niri display at 100% ran the
stock shell from `61d976b52` and the revised shell. After one warmup,
five pairs alternated which shell started first. Removing the extra
top window cut the idle Qt render thread count from five to four.
Quickshell PSS fell in every pair. The last column gives the median
and range of the five paired reductions.

| State | Stock median KiB | Revised median KiB | PSS saved, KiB |
| --- | ---: | ---: | ---: |
| Desktop | 114,625 | 111,548 | 2,880 (2,549–4,003) |
| Yazi, tmux, Neovim and launcher | 123,378 | 119,206 | 4,172 (3,192–4,332) |
| Pause | 132,383 | 128,680 | 3,386 (3,069–3,918) |
| After closing | 126,422 | 122,513 | 3,645 (3,469–4,984) |

The [texture test](#quickshell-texture-memory-on-intel-graphics) describes
the workload and sampling intervals. Idle i915 resident memory fell
by a median 4,404 KiB for Quickshell. The change for Niri ranged from
−448 to +47,456 KiB. These counters overlap. This run cannot establish
a whole-system saving or a three-display result. The private evidence
under `thinkpad-live/edge-final-pairs/` includes the script, log and
paired measurements.

The [five display settings](acceptance.md#dashboard-layout) gave the
same window and tile geometry in all 25 comparisons, including hidden
startup and restore. The 150% captures measured 2560 × 1439 in both
runs on a 2560 × 1440 output. In a separate run, changing scale from
125% to 100%, 150% and back preserved the expected bounds and keyboard
focus. The Wayland trace showed an empty input region on all five
creations of the right reservation.

Two sets of five pairs reversed the starting order. Each shell opened
Command Menu and Pause twice with Yazi and Neovim in tmux. Median Qt
frame intervals were 17 ms for both shells. First search focus took a
median 51 ms in both. The revised shell's first Command Menu frame
ranged from 25 to 79 ms, against 24 to 33 ms for stock. The 79 ms
sample occurred on the first launch and did not recur in the reverse
run. These callbacks cannot establish physical input latency.
The first run logged portal errors after measurement when the private
audio and display servers stopped. Stopping the private portals first
gave a clean exit in the repeat. See `edge-layout-c-*` in the same
evidence directory and `daily-driver-state/validation/codex-resume-20261220/`
for the comparisons, scale trace and menu timings.

### Dashboard reservation

The [dashboard](../../config/quickshell/shell.qml) now reserves its
own width. It waits for the top bar's [backing window](https://quickshell.org/docs/v0.3.2/types/Quickshell/QsWindow/#backingWindowVisible)
so [Smithay](https://github.com/Smithay/smithay/blob/ff5fa7d/src/desktop/wayland/layer.rs#L258-L368)
places the bar first. A negative top margin offsets the height and
top margin that the bar has already reserved. This keeps the first
card at its original height when the dashboard returns.

On the ThinkPad's private 2560 × 1440 Niri output, deliberately
declaring the dashboard first without the visibility check shrank
the bar from 2,044 to 1,575 logical pixels and stretched the rail
from 1,440 to 1,514. With the check, both declaration orders gave
a 2,044-wide bar and a 1,440-high rail at startup and after reload
settled. The [layout checks](acceptance.md#dashboard-layout) compared
six states at five display settings. Window geometry and focus matched
the baseline in all 30 pairs, including a hidden restart and restore.

Two runs compared the Home Manager files at `daae0c1be` with the
revised build on the same Intel GPU. Each warmed up once, then
alternated six pairs. The second run reversed the order. Both used
the [texture test workload](#quickshell-texture-memory-on-intel-graphics)
with an extra reading four seconds after the idle and core samples.
Idle render threads fell from four to three. Neither process swapped.
The table reports Quickshell PSS before the extra wait. The final
column takes the median and range of the twelve paired differences.

| State | Previous KiB | Revised KiB | KiB saved |
| --- | ---: | ---: | ---: |
| Desktop | 110,200 | 106,115.5 | 3,930 (2,570–5,332) |
| Yazi, tmux, Neovim and launcher | 120,711.5 | 117,085.5 | 3,753.5 (1,472–4,952) |
| Pause | 129,264.5 | 124,667.5 | 5,115 (719–6,795) |
| After closing | 121,949 | 118,289 | 3,812.5 (−354–5,999) |

Quickshell's idle i915 resident memory fell in all twelve pairs.
Niri's early reading with the launcher open varied by over 60 MiB
in either direction. Four seconds later the median paired difference
was 68 KiB lower. The GPU counters include shared buffers. Keep them
separate from PSS. Median Quickshell CPU ticks per second were 0.90
in both builds at idle and rose from 1.26 to 1.44 with the launcher
open. The short intervals include dashboard updates. They cannot
establish a whole-system CPU or RAM result.

On the generated profile a pointer click opened the calendar with
the rail shown and hidden. Each partial dashboard kept the same
terminal width until the last card disappeared. With mpv playing
a test track, three captures showed a stable cover and changes in
all 16 spectrum bands. PipeWire had one spectrum stream in media-only
mode and none in the full dashboard or after pausing.

Two sets of twelve pairs opened the launcher and Pause in opposite
orders. The median interval between Qt frame callbacks was 17 ms for
both menus in both builds. On first opening Pause, the 95th percentile
rose from 23 to 30 ms and from 22 to 30 ms. Median time to the first
callback changed from 48 to 49.5 ms, then from 48 to 47 ms. On reopening
the launcher, the median time to search focus rose from 74 to 82.5 ms,
then from 66 to 74 ms. Across those 24 reopens the median paired
difference was zero and the mean was 2.7 ms longer. The longest wait
for search focus in either trial was 108 ms before the change and
97 ms after it.

To check the Pause result, 32 more pairs traced Wayland buffer
commits with unmodified QML. The second set of 16 reversed the
starting order and allowed an extra second to settle. In the 300 ms
from the first buffer, both builds submitted a median 14 buffers on
first open and on reopen. The 95th percentile interval on first open
was 32.97 ms before and 33.46 ms after. On reopen it was 33.49 and
33.50 ms. One revised run had a 69.61 ms gap starting 219 ms into the
trace. Gaps starting in the first 200 ms peaked at 42.38 ms before
and 44.48 ms after on first open. The traces stop at submission.
Measure physical latency separately on the installed displays.

The private evidence is in
`daily-driver-state/validation/codex-resume-20261220/rail1/` under
the Git common directory. See `combined.txt` for memory and CPU,
`both-timing.txt` and `pause-first.txt` for Qt callbacks and
`wire-pair.txt` for the Wayland trace.

### English and Japanese input

The [typing shortcut](../guides/keyboard.md#english-and-japanese-typing)
starts Fcitx 5 through the user bus. It has no systemd user service in
the profile. Home Manager masks the package's XDG autostart entry.
The profile starts with the US keyboard and uses Mozc for Japanese.
Switching back to English leaves the service available for later input.

The ThinkPad ran the generated Niri and Home Manager files in a private
2560 × 1440 session at 125%. With Foot focused, the bus had no Fcitx
owner before the first switch. In `thinkpad-live/ime-stock-c`, Fcitx
and the Mozc server together used 37,026 KiB PSS shortly after switching
and 45,190 KiB after composition. Over ten seconds back in English,
their combined CPU counters stayed at 24 ticks and PSS ended at
45,189 KiB. These are process measurements. They do not estimate
the change in whole-system memory or include browser memory.

The generated profile handled hiragana, katakana and kanji in Foot,
Neovim and an offline LibreWolf window. The private launcher clipboard
returned ひらがな and the field stayed open after the commit.
The tmux pane received カタカナ and `Ctrl+Space` then `c` opened
a second window. A separate private session lock prevented the shortcut
from starting Fcitx. The test did not enter credentials or lock the
owner's desktop. See `ime-stock-c/` and `ime-stock-d/` in the same
evidence directory for the scripts, logs and captures.

### Lock wallpaper memory

The [lock wallpaper picker](acceptance.md#lock-wallpaper) offers Title
and 17 other stock backgrounds. Title, a missing selection or an unknown
key uses the precomposed title. Only the other 17 entries use the new
memory and worker settings. The locker composes those images on a
[2560 × 1536 canvas](sizecoding.md#wallpaper-budget) unless Niri reports
a larger active display. Then it uses the full source image.

Six paired trials compared Box Art on both builds. The integrated
version reduced the lock processes’ combined PSS by a median
**35,972 KiB** over the unreleased draft. The paired reductions ranged
from 35,902 to 36,055 KiB. The comparison measures the canvas, allocator
and worker settings together. Each trial ran on the
ThinkPad’s private Niri display at 2560 × 1440 and 125% with the English
overlay. The trials alternated which build started first after warmup.
The timer stopped when the launcher returned. Sampling followed one
second later and covered the locker and its helper.

| Metric | Draft `e0d42da8c`, median (range) | Integrated `8f385b7c7`, median (range) |
| --- | ---: | ---: |
| Combined PSS, KiB | 75,882.5 (75,841–75,929) | 39,907.5 (39,874–39,946) |
| Largest process high-water mark, KiB | 132,298 (132,164–132,532) | 66,980 (66,884–67,060) |
| Launcher elapsed time, ms | 251.5 (251–282) | 215 (211–220) |

This comparison covers one custom image while locked. The draft was
never the stock release. Neither result lowers the recorded unlocked
whole-system figures. The private logs are in `lw4/boxart-pairs.log`
and `lw4/boxart-method.txt` under the same local evidence directory.

### Earlier observations without verified unlock state

An earlier browser-free check on the installed system found no
windows and three dashboard rails.
It did not record the lock marker. A later check found the marker
and two swaylock processes. Neither check establishes the unlocked
idle or core result. Keep the session unlocked for both acceptance
captures and verify the marker is absent before and after each sweep.

The first check ran on Linux 6.18.66 with two 1920 × 1080 displays at
100% and the internal panel at 125%. All three ran at about 60 Hz.
After a 60-second settle, the next 60 seconds used 0.438% of total
CPU time. The eight logical CPUs used 0.517%, 0.467%, 0.150%, 0.517%,
0.183%, 0.684%, 0.700% and 0.333% in CPU order. The kernel reported
24,515 context switches. Those counters do not identify wakeup sources.

During the same interval Ethernet received 7,520 bytes and sent 1,246.
Wi-Fi received 1,102 bytes and sent 212. The interfaces recorded 44
and 2 receive drops respectively, zero transmit drops and zero errors.
These are interface totals including the test connection. They do not
establish an application bandwidth limit or the cause of the drops.

The five later memory estimates on that run ranged from 1,422,768 to
1,455,496 KiB. The median was 1,449,836 KiB, with no swap in use.
A separate 24-second locked sample began at 1,466,340 KiB. It reported
484,888 KiB of shared memory and 137,664 KiB of unreclaimable slab.
The [kernel estimate](https://github.com/torvalds/linux/blob/v6.18/mm/show_mem.c#L30-L68)
accounted for 318,448 KiB in [reserved pages](https://github.com/torvalds/linux/blob/v6.18/mm/page_alloc.c#L5849-L5882)
and cache deductions in that sample. Keep these in the system result.
Quickshell, Niri and the larger swaylock process reported PSS of
195,636, 95,997 and 65,568 KiB respectively. Quickshell and Niri
reported 280,480 and 226,268 KiB of resident i915 allocations, including
79,232 and 128,400 KiB tagged as [shared](https://docs.kernel.org/gpu/drm-usage-stats.html).
Never add these overlapping counters to the whole-system estimate.

## Wallpaper scaling

The shell used to load the wallpaper before Niri supplied the output
dimensions. Switching a 2560 × 1440 output from 100% to 125% then
requested widths of 3200 and 3000 before returning to 2560. Each
[sourceSize change](https://doc.qt.io/qt-6/qml-qtquick-image.html#sourceSize-prop)
can reload the image.

The [wallpaper view](../../config/quickshell/WallpaperView.qml) uses
the first valid size immediately. Later geometry changes restart a
[one-shot timer](https://doc.qt.io/qt-6/qml-qtqml-timer.html#restart-method).
The view keeps the image visible and requests the final size after
150 ms without a change. Selecting another image still uses the
existing transition and respects reduced motion. A personal image
needs both dimensions. Changing them separately made Qt request
480 × 540 on the way from 480 × 270 to 960 × 540. The view now sets
both in [one size](https://doc.qt.io/qt-6/qml-size.html).
The [Qt test](../../dev/tests/tst_Wallpaper.qml) checks each size Qt
reports while loading a real JPEG. It also changes scale, width and
height 90 ms apart and waits for the last change to settle. Replacing
`restart()` with `start()` in a temporary copy exposed a 563-wide
request on the way back to 480. The original timer made no new request.

On 20 December the ThinkPad ran the generated desktop against
`2c60cc302` on a private 2560 × 1440 Niri output at 60 Hz. After
one warmup pair, six pairs alternated launch order. Each run started
at 100%, switched to 125%, 150%, 200%, 100%, 125% and 100%, then
opened and closed the Command Menu. Both builds used the same Title
image, Qt 6.12.0, Intel graphics and AC power. No shell or compositor
swapped. The table reports Quickshell medians. The last column takes
the median of the six paired differences.

| Metric | Previous | Revised | Paired reduction (range) |
| --- | ---: | ---: | ---: |
| CPU time across six changes, ms | 1,815 | 910 | 910 (690–960) |
| Intel render engine time across six changes, ms | 179.8 | 90.4 | 89.1 (82.6–97.4) |
| PSS after about 2 seconds, KiB | 117,386.5 | 108,974.5 | 7,879 (2,407–12,570) |
| PSS after about 9 seconds, KiB | 117,363.5 | 108,582.5 | 8,719 (3,823–9,514) |

CPU and render time cover the interval from the first scale change
through the two-second sample. Initial PSS varied in both directions.
The revised shell's paired median i915 resident allocation was 20,324
KiB **higher** at two seconds and 116 KiB higher at nine seconds.
These counters overlap system memory. This test establishes no
whole-system idle saving.

The external Command Menu search check took a median 75.8 ms before
and 101.6 ms after the change. This interval includes the IPC calls
and the test client's readiness checks. In six more pairs, timestamps
inside Qt put the first frame swap at 29 and 30 ms and search focus
at 59.5 and 77 ms. The 95th percentile gap between swaps during the
first 285 ms rose from 29 to 43 ms in that run.

A second trace recorded six openings per shell in six pairs. First
focus again took longer at the median, 67 versus 81 ms. All 30 later
openings per build reached focus in a median 49 ms. During the 220 ms
reveal after focus, the median gap between Qt swap notifications was
17 ms in both builds. Wallpaper size and opacity had stopped changing
at least 3.29 seconds before the first toggle.

To check the first opening separately, a third trace distinguished
swaps while the menu was transparent from swaps with positive opacity.
The two generated shell directories matched except for `WallpaperView.qml`.
Each pair started two fresh processes and repeated the six scale changes.
The wait before the toggle varied between pairs but matched within each
pair. After one warmup pair, each build ran first eight times.

| First opening, 16 pairs | Previous | Revised |
| --- | ---: | ---: |
| Median time to first swap, ms | 28 | 28 |
| Median time to search focus, ms | 59.5 | 51 |
| Median time to first swap with positive opacity, ms | 88.5 | 76 |
| 95th percentile gap between visible swaps during reveal, ms | 18 | 18 |

The revised shell reached focus earlier in nine pairs, later in six
and at the same time in one. Across all 28 instrumented pairs, the
median paired change was −0.5 ms and the range was −70 to +52 ms.
The initial delay did not reproduce consistently. These Qt callbacks
do not measure keypress-to-display latency on a physical screen.

Wallpaper crops matched the previous build pixel for pixel at all
four scales on both 2560 × 1440 and 3840 × 2160 outputs. In the 4K
run, selecting Classic for the lock screen left the Box Art desktop
unchanged. A symlink to Tres Style also worked as a personal image
at 100% and 125%. These checks used the picker without locking the
owner's desktop.

The private logs and comparison scripts are in `output-repeat`,
`output-trace`, `output-repeat-focus`, `output-cold-block`,
`output-pixels` and `output-uhd` under
`daily-driver-state/validation/codex-resume-20261220` in the Git
common directory.

## Quickshell depth and stencil buffers

The 2D shell uses less graphics memory with
[`QSG_NO_DEPTH_BUFFER` and `QSG_NO_STENCIL_BUFFER`](https://doc.qt.io/qt-6/qquickgraphicsconfiguration.html#setDepthBufferFor2D)
set to `1`. These [Quickshell startup defaults](https://quickshell.org/docs/v0.3.2/guide/advanced/)
take effect when Quickshell starts, typically at the next sign-in.
A soft reload keeps the old settings.
Qt can batch fewer items this way. Recheck before adding a 3D view or
a [rotated clip](https://doc.qt.io/qt-6/qtquick-visualcanvas-scenegraph-renderer.html#clipping).
The notification diamond rotates inside a stationary clip.

The ThinkPad ran `6270c4bf5` with and without these settings on a
private 2560 × 1440 Niri output at 60 Hz. Both used Qt 6.12.0, the
512 × 512 atlas and the [texture test workload](#quickshell-texture-memory-on-intel-graphics)
below. After one warmup, six pairs alternated launch order. All 12
launches completed with zero Quickshell swap. The table shows the shell's
[i915 resident allocation](https://docs.kernel.org/gpu/drm-usage-stats.html).
The last column compares each pair before taking the median.

| State | Stock median KiB | Without buffers, median KiB | Paired reduction, KiB (range) |
| --- | ---: | ---: | ---: |
| Desktop | 171,760 | 139,228 | 32,276 (31,952–32,848) |
| Core apps and launcher | 165,714 | 133,016 | 32,648 (32,164–33,148) |
| Pause | 242,164 | 168,314 | 65,890 (41,112–90,376) |
| After closing | 192,474 | 135,062 | 57,456 (56,912–58,644) |

Shared allocations matched within each pair on the desktop and with
the launcher open (medians of 65,600 and 71,744 KiB). They varied in
Pause. PSS differences went both ways in every state. These graphics
counters include shared pages and cannot establish a whole-system
RAM saving.

At 100%, 125% and 150% the wallpaper crops matched exactly. The static
Command Menu and Pause crops differed by at most one level per 8-bit
color channel. Clocks and live counters changed between captures. At
150% both captures measured 2560 × 1439 on the 2560 × 1440 output.

The first 12 pairs opened Command Menu and Pause twice per shell. All
96 openings succeeded, with a median Qt frame interval of 17 ms in
both versions. More intervals exceeded 25 ms without the buffers
(59 of 581 against 46 of 593). We measured the first 245 ms of Qt
swap callbacks after search focus or the first Pause swap.

A repeat used the two Home Manager builds with the same timing probes
on temporary copies. Each of 16 pairs opened both menus four times
per shell. All 256 openings passed. Each build had a median interval
of 17 ms and a 95th percentile of 33 ms. Intervals above 25 ms
accounted for 164 of 1,549 intervals with stock settings and 156 of
1,553 without the buffers. Each build had the lower rate in eight
pairs. The longest interval rose from 40 to 45 ms.

The first Command Menu opening still had more long intervals without
the buffers (35 of 183 against 31 of 187). A separate 24-pair run
tested only that opening, varying the wait before each pair. Both
versions took a median 29 ms to the first swap and produced a median
12 swaps in the measured window. Search focus took a median 52 ms with stock
settings and 51.5 ms without the buffers. The long interval rates
were 70 of 263 and 68 of 255 respectively.

Quickshell used a median 124 CPU ticks in both builds over eight
openings. Its i915 render engine time fell in every pair, by a median
33.6 ms (8.6–59.8 ms). Niri's engine time moved in both directions.
This test cannot measure physical input latency or panel refresh.

On a private output at the laptop's 1920 × 1080 resolution and 125%
scale, both uninstrumented shells opened
[Nixpkgs search](../guides/keyboard.md#packages) from the keyboard.
The GNU Hello details matched pixel for pixel. Foot inherited none of
the shell's graphics defaults. Scrolling seven notifications through a
five-row list kept the selection visible. Escape restored terminal input.

Local evidence under `daily-driver-state/validation/codex-resume-20261220/`
includes `buf-pairs` for allocations, `buf-swaps` and `buf-reverse`
for the first traces, `buf-replication` for the repeat, `buf-first-open`
for cold starts and `buf0` for the visual comparisons.

## Quickshell texture memory on Intel graphics

Use [Qt's texture atlas settings](https://doc.qt.io/qt-6/qtquick-visualcanvas-scenegraph-renderer.html#texture-atlas)
to limit the backing texture used to batch small images. At 2560 × 1440
Qt selected atlases up to 4096 × 2048 for this shell. A 512 × 512 atlas
has room for the stock icon set without shrinking the output or changing
the source image sizes. Qt can draw larger images separately. The two
[Quickshell defaults](https://quickshell.org/docs/v0.3.2/guide/advanced/)
apply to the shell at process startup. They preserve user overrides and
leave launched applications alone. A process restart applies the new
defaults. A soft reload leaves startup settings unchanged.

The comparison used the ThinkPad on AC, balanced power, Linux 6.18.66,
Mesa Intel Iris Xe, Niri 26.04, Quickshell 0.3.2 and the original threaded
Qt renderer. A private Niri session ran under Weston GL at 2560 × 1440,
60 Hz and scale 1 with workspace projection enabled. The installed
desktop remained running. These are component comparisons on one output.

Compare the shell at `2cba560cd` with the same files plus the two
atlas defaults. Start a new shell for each trial. Alternate five pairs
in one order and five in reverse. At idle, wait 2.35 seconds after the
rail appears. Open Yazi and a second Foot window with Neovim and Zsh in
tmux. Verify both windows and panes. Open the launcher, check search
focus and wait 660 ms. For each of these states take the median of three
readings about 750 ms apart. Close the launcher, sample Pause after 660 ms,
then close Pause and both terminals and sample again after 1.55 seconds.
Read i915 `drm-resident-system0` once per distinct DRM client ID in
Quickshell's `/proc/PID/fdinfo`. Read process PSS separately.

| State | Original median KiB | 512 × 512 median KiB | Paired reduction, median KiB | Paired range KiB |
| --- | ---: | ---: | ---: | ---: |
| Desktop | 178,914 | 168,310 | 8,566 | 3,936–13,032 |
| Core apps and launcher | 174,600 | 166,594 | 7,804 | 4,548–11,644 |
| Pause | 287,762 | 226,910 | 60,946 | 28,760–62,320 |
| After closing | 238,082 | 193,466 | 45,074 | 40,432–49,932 |

All ten pairs reduced resident GPU memory. The GPU figures include shared
buffers. PSS changes varied in sign in every state. The direct comparison
does not establish a whole-system RAM reduction. The wallpaper crop
matched exactly. The full screenshots include live counters and clocks.

A separate five-pair trace timed the IPC handler, search focus and Qt
frame swaps. First and repeated search focus medians were 51 and 66 ms
in both builds. Median swap intervals during opening were 17 ms for both
launcher trials and the first Pause trial. Repeated Pause reached a median
of 32 ms per trial in both builds. These timestamps measure Qt callbacks
inside a nested session. Direct scanout, physical input latency and three
simultaneous monitors still need measurement. The external polling check
varied by −23 to +49 ms per pair for search readiness.

Keep the default [render loop](https://doc.qt.io/qt-6/qtquick-visualcanvas-scenegraph.html).
A separate five-pair test of `basic` saved a median 7,161 KiB of idle PSS,
but retained 4,315 KiB more PSS after closing and took 31.7 ms longer
to reach the external search check. A marker test on the private display
also found no dashboard samples, gauge paints or bar and rail swaps in
the ten seconds after lock settled. Sampling resumed when the marker
cleared. That test used a private marker without locking the laptop.

Local evidence is under
`daily-driver-state/validation/stock-x86-native-release/codex-20261216/`
in the Git common directory. The physical observations are in
`t14-resource-cpu-network/observe/`. Each trial directory under
`thinkpad-live/` has the test script and log. Use `rs1-pairs` for the
render loop, `rs2-pairs` and `rs2-counterbalanced` for the texture trials,
`rs2-swap` for timing and `rs2-marker` for the lock marker.

## Browser-free x86-64 measurement

The installed VirGL guests used Linux 7.3.7, four virtual CPUs, and a
2560 × 1440 display at 100%, with LibreWolf closed. Audit files live in
`.git/daily-driver-state/validation/stock-x86-native-release/gemini-measured-tuning-20261214/`.
Across all 30 browser-free samples from the three boots at `7716bbccb`
and `b99aa012a`, every sample exceeded 524,288 KiB.

### Installed revision `b99aa012a`

This repeat run after adopting `pkgs/file-roller.nix` booted
`/nix/store/2hbrmg02pwrlivdrkxpzny0qlqgjv90w-nixos-system-nixos-27.05.20261201.c555305`.
From `7716bbccb`, stock medians shifted by −2,144 KiB idle and −14,996 KiB
active core across one boot per revision. That sits within the +29,632 KiB
idle and +19,588 KiB active-core stock-vs-trial boot spread seen at
`1fadaaba3`. `MemTotal` was 6,055,592 KiB, differing by 8 KiB from
`7716bbccb` (`6,055,600 KiB`). Running
`tools/mem_kib_audit.py --memory-ceiling` wrote
`audit-b99aa012a-pair-01-a.json` (`valid: true`, `passed: false`), with
all ten samples above 524,288 KiB. This is neither a memory saving nor a
ceiling pass.

| Workload | Median used KiB | Peak used KiB | Median and peak swap KiB | Guest CPU | Median Quickshell PSS KiB |
| --- | ---: | ---: | ---: | ---: | ---: |
| Stock idle | 721,732 | 721,984 | 0 | 0.99% | 126,473 |
| Stock active core | 776,616 | 776,616 | 0 | 1.22% | 131,080 |

- Idle ranged from 721,520 to 721,984 KiB (`+197,696` KiB peak above
  524,288 KiB). Quickshell `Pss_Anon` was 70,864 KiB, and Niri PSS was
  66,691 KiB. In the 60.34 s idle-CPU window, full-interval CPU was
  `0.986%`. Across four 15 s sub-windows, CPU ranged from `0.792%` to
  `1.030%` (first sub-window at `1.030%`), so a clean repeat is still
  owed.
- Active core ranged from 775,988 to 776,616 KiB (`+252,328` KiB peak above
  524,288 KiB), with `1.215%` full-interval CPU (`0.978%–1.219%` across
  four 15 s sub-windows). Quickshell `Pss_Anon` was 76,128 KiB, and Niri
  PSS was 78,135 KiB.
- In the separate 60.98 s post-workload watcher window (without CPU
  measurement), Niri’s `config_watcher` recorded 0 voluntary switches, 0
  involuntary switches, and 0 ns runtime. Portal owners stayed distinct and
  stable, and Niri established its `seatd` peer.

### Installed revision `7716bbccb`

In the 60.39 s idle-CPU window, full-interval idle CPU was `0.804%`
(`0.657%–0.759%` across four 15 s sub-windows). The collector flagged that
interval (`issues: ["persistent task ticks exceed outer guest execution ticks"]`),
so a clean repeat is still owed. On the `MALLOC_CONF=dirty_decay_ms:0` trial
boot, the active-core CPU interval (`1.035%`) was also collector-flagged. In the separate 61.1 s
post-workload watcher window (without CPU measurement), Niri’s
`config_watcher` recorded 0 switches and 0 ns runtime. Every sample on
both boots exceeded 524,288 KiB (`audit-7716bbccb-pair-01-a.json` and
`audit-7716bbccb-pair-01-b.json`).

| Workload | Median used KiB | Peak used KiB | Median and peak swap KiB | Guest CPU | Median Quickshell PSS KiB |
| --- | ---: | ---: | ---: | ---: | ---: |
| Stock idle | 723,876 | 723,876 | 0 | 0.80% | 127,583 |
| Stock active core | 791,612 | 791,688 | 0 | 1.16% | 130,747 |
| Immediate decay idle | 723,596 | 723,596 | 0 | 0.84% | 122,856 |
| Immediate decay active core | 784,992 | 786,000 | 0 | 1.04% | 127,163 |

- **Allocator comparison rejected:** `MemTotal` differed by 12 KiB between
  `audit-7716bbccb-pair-01-a.json` (`6,055,600 KiB`) and
  `audit-7716bbccb-pair-01-b.json` (`6,055,588 KiB`), failing the pair
  check. `MALLOC_CONF=dirty_decay_ms:0` shifted medians by −280 KiB idle
  and −6,620 KiB active core. Stock medians at `7716bbccb` exceed 524,288 KiB
  by 199,588 KiB idle and 267,324 KiB active core. Stock keeps
  the default allocator.
- **Observed baselines and post-active-core `/proc/allocinfo` sites (kept separate from PSS):**
  Across the 20 stock samples on two boots at `7716bbccb` and `b99aa012a`,
  idle medians were 723,876 KiB and 721,732 KiB (lowest sample 721,520
  KiB). Active-core medians were 791,612 KiB at `7716bbccb` (peak
  791,688 KiB) and 776,616 KiB at `b99aa012a` (lowest sample 775,988 KiB).
  These figures describe observed baselines rather than an irreducible
  minimum. Top kernel allocation sites after active core on `7716bbccb`
  were `mm/readahead.c:200` (717.46 MiB, mostly reclaimable page cache)
  and `mm/memory.c:1289+1291` (198.82 MiB). Next were `mm/shmem.c:1977`
  (154.77 MiB), `mm/slub.c:3353` (66.02 MiB), `fs/btrfs/extent_io.c`
  (47.23 MiB), `mm/execmem.c` (15.86 MiB), and `fs/btrfs/zstd.c` (9.00 MiB).
  Separately, kernel allocation profiling (`mm/page_ext.c` `alloc_page_ext`
  7,936 KiB, `accurate:no`, plus `alloc_slab_obj_exts` 3,435 KiB shared
  with memcg `objcg` pointers) forms an 11,371 KiB upper bound. It is
  rejected as a tuning lever because disabling it weakens observability.
  Keep VM figures separate from physical ThinkPad T14 Gen 2 testing.
- **Idle accounting breakdown (`7716bbccb` `/proc/meminfo` sample 1, minimum at `UsedEstimate` 722,968 KiB):**
  Idle sample 1 reported `AnonPages` 174,572 KiB, `Shmem` 132,288 KiB,
  `Unevictable` 122,472 KiB, and `SUnreclaim` 62,620 KiB. After sampling,
  `user.slice` was charged 113,436 KiB of shmem while processes mapped
  251 KiB (likely DRM buffers, unverified; check DRM `fdinfo`). The
  measurement harness (`python3.14` 16,610 KiB PSS and 9,836 KiB anon,
  growing ~96 KiB per sample) accounts for 9,836 KiB anon. Adding
  `timeout` (1,653 KiB PSS and 732 KiB anon) totals 10,568 KiB anon.
  Socket-activated `nix-daemon` started 2.4 s after `nix-daemon.socket` at
  boot by an unidentified client (10,540 KiB anon, 11,192 KiB post-sample
  cgroup charge). The harness and `nix-daemon` are included in
  `UsedEstimate`. `MemFree + file LRU + SReclaimable`
  totaled 5,559,452 KiB vs `MemAvailable` 5,332,632 KiB. That leaves an
  inferred 226,820 KiB reserve and watermark deduction (inspect
  `/proc/zoneinfo` and `vm` sysctls in follow-up runs).

### Installed revision `1fadaaba3`

At `1fadaaba3`, stock exceeded 524,288 KiB by 194,904 KiB peak idle and
265,816 KiB peak active core. Every sample on all four boots (two per
revision across `1fadaaba3` and `8ad06a11b`) failed the memory ceiling.
Idle CPU exceeded 1% on each boot.
The second boot at `1fadaaba3` and `8ad06a11b` set
[`MALLOC_CONF=dirty_decay_ms:0`](https://jemalloc.net/jemalloc.3.html#opt.dirty_decay_ms)
on the Quickshell launch. Child processes could inherit that setting.

| Workload | Median used KiB | Peak used KiB | Median and peak swap KiB | Guest CPU | Median Quickshell PSS KiB |
| --- | ---: | ---: | ---: | ---: | ---: |
| Stock idle | 719,192 | 719,192 | 0 | 1.31% | 126,830 |
| Stock active core | 789,124 | 790,104 | 0 | 1.67% | 130,419 |
| Immediate decay idle | 748,824 | 748,824 | 0 | 1.25% | 122,991 |
| Immediate decay active core | 808,712 | 809,044 | 0 | 1.65% | 127,416 |

The pair check rejected the comparison because the guest reported
6,055,588 KiB and 6,055,592 KiB for `MemTotal`. Each boot can be scored
separately. These results cannot establish the effect of immediate
decay. Stock retains jemalloc's default dirty page decay. After the
workload, Niri’s configuration watcher made 120 and 119 voluntary context switches,
respectively, over 60 seconds per boot.

### Earlier revision `8ad06a11b`

| Workload | Median used KiB | Peak used KiB | Median and peak swap KiB | Guest CPU | Median Quickshell PSS KiB |
| --- | ---: | ---: | ---: | ---: | ---: |
| Stock idle | 726,844 | 726,844 | 0 | 1.33% | 128,670 |
| Stock active core | 787,844 | 787,844 | 0 | 1.71% | 132,580 |
| Immediate decay idle | 711,660 | 711,660 | 0 | 1.38% | 123,095 |
| Immediate decay active core | 776,916 | 776,916 | 0 | 1.33% | 126,883 |

The second boot used less memory and slightly more CPU at idle. Keep
the allocator setting experimental until repeat measurements establish
the variation across boots and the effect on frame times.

After the workload, Niri’s configuration watcher recorded 121 voluntary
context switches in 61 seconds on each boot. Check reload behavior and
idle activity together before accepting a watcher change.

## Installed package closure

All four x86-64 revisions used Nixpkgs `c555305170f8`.

| Revision | Stock paths | Stock NAR bytes | Guest paths | Guest NAR bytes |
| --- | ---: | ---: | ---: | ---: |
| `8ad06a11b` | 1,475 | 7,040,090,232 | 1,476 | 7,040,770,480 |
| `1fadaaba3` | 1,477 | 7,040,094,312 | 1,478 | 7,040,774,560 |
| `7716bbccb` | 1,477 | 7,040,226,608 | 1,478 | 7,040,907,048 |
| `b99aa012a` | 1,456 | 6,966,527,984 | 1,457 | 6,967,208,232 |

From `7716bbccb` to `b99aa012a`, [the split File Roller derivation](../../pkgs/file-roller.nix)
omits `nautilus-51.1` and 21 exclusive dependencies. That saves 21 paths and
73,698,624 NAR bytes on stock (21 paths and 73,698,816 NAR bytes on guest).
It retains `libnautilus-extension-51.1` (58,960 NAR bytes), `.desktop`,
`ArchiveManager1`, and all 106 locale catalogs. Track closure size separately
from live RAM.

From `8ad06a11b` to `1fadaaba3` the stock closure grew by 4,080 NAR bytes. From
`1fadaaba3` to `7716bbccb` it grew by 132,296 NAR bytes, and from `7716bbccb` to
`b99aa012a` it fell by 73,698,624 NAR bytes.
NAR bytes measure [serialized store sizes](https://nix.dev/manual/nix/2.35/command-ref/new-cli/nix3-path-info).
Measure disk allocation and live memory separately.

At `1fadaaba3`, both systems referenced the same patched Quickshell 0.3.2
output. The nine Home Manager deployment groups totaled 246,364 bytes.
The three system groups totaled 34,510 bytes. The largest individual
group was 63,684 bytes.

To reproduce the stock count on x86-64 with the locked flake, build the
system without activating it and count each referenced store path once.

```sh
system=$(nix build --no-link --print-out-paths .#checks.x86_64-linux.niri)
nix path-info --recursive --json --json-format 1 "$system" |
  jq '{paths: length, narBytes: (map(.narSize) | add)}'
```

The two FFmpeg builds have different consumers. Yazi and yt-dlp both
retain the headless executables. PipeWire and Chromaprint use the headless
libraries. Changing Yazi alone would leave the headless build in place.
The Neovim wrappers share the editor and parsers but differ in their
startup commands and aliases.

## Two matching displays

Six independent x86-64 boots on December 12–13 compared the installed
`eb18b2e61` shell with the one-line change in `a36449149`. The change
allows [Qt to share the packaged wallpaper](https://doc.qt.io/qt-6/qml-qtquick-image.html#cache-prop).
Personal wallpapers still bypass the cache.

Each boot started a fresh Quickshell for each variant in the same Niri
session. The order alternated between boots. With two 2560 × 1440 VirGL
outputs at 100%, the test disconnected and reconnected the second output.
Each phase used five readings at least 2.5 seconds apart. The table gives
the change in Quickshell PSS for each pair of medians, in KiB.

| Displays | Median change | Range across boots |
| --- | ---: | ---: |
| Two connected | −16,338.5 | −18,132 to −15,100 |
| One after disconnect | −653 | −3,285 to +2,618 |
| Two after reconnect | −15,928 | −16,584 to −14,519 |

The comparison checked a 690 × 1050 region of the wallpaper. In the first
boot one of 13 crops differed by up to two levels per RGB channel. All
65 crops in the next five boots matched the reference exactly. The last
four boots waited for exact pixels before sampling. The cause of the
first difference is unconfirmed.

Whole-system changes varied in both directions. Swap use was zero.
This test did not measure CPU or input latency. Use the longer idle and
active tests above for the memory verdict. The private evidence is in
`daily-driver-state/validation/stock-x86-native-release/sol-cache-paired-report-20261213.json`
under the shared Git directory.

## Historical budgets

These earlier targets are retained for comparison under Decision `0019`.
Use the whole-system acceptance rule above for new measurements.

| Measure | Stretch Goal | Target | Hard Ceiling |
| --- | --- | --- | --- |
| Full idle desktop (compositor + Quickshell + system services) | `<= 256–320 MiB` | `<= 384 MiB` | `< 512 MiB` |
| Active core desktop (`foot`, `tmux`, `Zsh`, `Neovim`, `Yazi`, Quickshell Command Menu/HUD open) | `<= 512 MiB` | `<= 640 MiB` | `< 900 MiB` (strictly MiB-range) |
| Compositor (Niri) | `<= 64 MiB` PSS | `<= 96 MiB` PSS | `<= 128 MiB` PSS |
| Quickshell Kingdom Hearts UI | `<= 80 MiB` PSS | `<= 128 MiB` PSS | `<= 160 MiB` PSS |
| Desktop support services combined (`seatd`, `systemd`, `dbus`, `iwd`, `resolved`, `networkd`, `pipewire`, `polkit`) | `<= 80 MiB` PSS | `<= 128 MiB` PSS | `<= 160 MiB` PSS |
| Opt-in heavy workloads (multi-tab `LibreWolf`, VMs, `KiCad`) | Tracked separately | — | Must not inflate idle base |

## ThinkPad minimal NixOS baseline

On 2026-12-08, the physical Intel ThinkPad ran NixOS
`26.05.15439.9aa1957a9779` with Linux `7.3.6` on AC power.
The one-minute run used five samples while SSH was connected.
The workstation desktop profile had yet to be installed.

- Median system memory use was 627,156 KiB
  (612.5 MiB). The range was 626,532 to 628,948 KiB.
- Total CPU use was 0.083% across eight logical CPUs
  over 60.11 seconds. Swap use at the final sample was 0 KiB.
- The kernel reported `intel_pstate` with `powersave` and
  `balance_performance`. The `i915` driver was bound.

One follow-up cgroup snapshot charged 38.7 MiB to `systemd-udevd`, 20.3 MiB
to `systemd-journald`, 17.8 MiB to NetworkManager, and 10.2 MiB to
`wpa_supplicant`. Cgroup charges include cache and kernel pages.

The captured counters and method are in
`daily-driver-state/validation/thinkpad-minimal-baseline-20261208T140950Z/` under the shared Git directory.
Repeat the workload with the stock desktop on the same hardware to measure
the workstation profile. Capture battery discharge in a separate battery run.

### ThinkPad power policy

The ThinkPad profile uses the `powersave` governor on AC and battery. In
[active Intel HWP mode](https://docs.kernel.org/admin-guide/pm/intel_pstate.html#active-mode-with-hwp)
this lets the processor adjust its clock and accept a performance preference.
The `performance` governor forces the highest performance preference and
rejects [TLP's AC setting](https://linrunner.de/tlp/settings/processor.html)
of `balance_performance`. The [pinned TLP defaults](https://github.com/linrunner/TLP/blob/1.10.2/defaults.conf)
select `balance_power` on battery.

Check `tlp-stat -p` after startup, after unplugging and again on AC. Record
the active driver, governor and energy preference each time. Compare idle
power, wakeups, input latency and sustained build time at matched brightness
and display settings. The policy check alone establishes no measured savings.

## Whole-System Computing Resource Efficiency (Non-Negotiable, Decision 0018)

All computing resources share the exact same strict zero-spike, zero-ballooning, justified-use-only rules without sacrificing quality, interactivity, or Kingdom Hearts experience:

| Resource Dimension | Idle Rule | Multi-Process Active Rule | Anti-Ballooning / Anti-Spike Invariant |
| --- | --- | --- | --- |
| **CPU & Per-Core Utilization** | `<= 1%` total across all cores; deep C-states preserved | Lowest possible sustained CPU; zero runaway single-core pinning | Event-driven IPC (`$NIRI_SOCKET` / D-Bus); `kernel.nmi_watchdog = 0`; no background indexers/polls |
| **Timer & IRQ Wakeups** | `0` first-party polling timers; minimal OS wakeups | Coalesced vsync/event-driven wakeups only | Zero QML `Timer` polling; `Loader { active: false }` when overlays closed |
| **GPU / iGPU / VRAM** | Zero off-screen or hidden-surface rendering | Frame-paced tear-free atomic DRM/KMS presentation | Pre-scaled panel textures; no continuous fullscreen shaders/blur on idle |
| **Disk I/O & Swap** | Minimal journal writes and zero zram thrash | `zstd` zram + `compress=zstd,noatime` Btrfs | [Stock journal storage limits](../../modules/system/ultra-low-ram.nix) of `4M` runtime and `64M` persistent. No periodic background scans. |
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

In the x86-64 replay, read the aggregate guest CPU counters before and after
walking the process counters. Use PID and process start time together when
matching endpoints. Report a range for each persistent process group using
the outer and inner aggregate intervals. Withhold group attribution when
either bracket is missing or when the group ticks exceed the outer interval's
busy ticks. The earlier `10bad0b74a4f` replay lacked these brackets. Its
memory samples remain usable. [Linux per-process CPU counters](https://man7.org/linux/man-pages/man5/proc_pid_stat.5.html)

For the initial Linux measurement, use `MemTotal - MemAvailable` (in **KiB** and MiB) for the
system idle figure and report `MemAvailable`, `Slab` (`SReclaimable`/`SUnreclaim`), `Shmem`,
`PageTables`, `KernelStack`, reclaimable caches, and swap separately. Use `Pss`, `Pss_Anon`,
`Pss_File`, `Pss_Shmem`, and private memory from `smaps_rollup` in **KiB** for process groups.
Record iGPU allocations and GPU load separately and identify any shared DRAM
in the OS accounting. Never add process PSS or shared GPU allocations to
system RAM usage. Report idle and active CPU, GPU use, wakeups, input latency,
frame times, startup latency, battery consumption and long-duration memory
growth. Compare changes across these metrics before accepting a memory saving.

Use `tools/mem_kib_audit.py` to compare system estimates and the sampled
processes. `--json` includes the supplied process count, buffer and cache
counters, and the reported slab, page-table, and kernel-stack subtotal.
`MemAvailable` estimates available capacity including some reclaimable
pages. PSS apportions mapped resident pages across processes. Keep these
measurements separate. [Linux proc filesystem](https://docs.kernel.org/filesystems/proc.html#meminfo)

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

## Historical development shell plans at `86807f46c3b8`

Use per-project `devShells` for language toolchains and opt-in host profiles
for tools that need system services, devices, or permissions.

| Domain (§37) | Scope / Toolchain | Isolation & Notes |
| --- | --- | --- |
| **C / C++** | `gcc`/`clang`, `cmake`, `ninja`, `pkg-config`, `gdb`, `valgrind` | Project `flake.nix` + `nix-direnv` |
| **Rust & WebAssembly** | `rustc`, `cargo`, `rust-analyzer`, `clippy`, `wasm32-unknown-unknown`, `wasmtime` | Project `devShell` (avoid global `rustup` drift) |
| **Go** | `go`, `gopls`, `delve` | Project `devShell` |
| **Python** | `python3`, stdlib-first; isolated venv/Nix packages only where justified | Project `devShell` |
| **ARM / MIPS / x86 Assembly** | Cross binutils/GCC (`aarch64`, `arm-none-eabi`, `mips`), `qemu-user`, `qemu-system` | Project `devShell` |
| **Kernel & Bare-Metal** | Kernel headers, `flex`, `bison`, `bc`, `elfutils`, `qemu-system` | Project `devShell` + QEMU boot |
| **Hardware & Firmware** | `openocd`, `picotool`, `esptool`, `sigrok`, `minicom` | Opt-in `embedded` profile (`dialout` + narrow udev rules) |
| **Cybersecurity** | `gdb` + `pwndbg`, `ghidra`, `radare2`, `binwalk`, `wireshark` | Opt-in `security-research` profile; vulnerable targets in isolated libvirt VMs only |
| **Virtualization** | `libvirt`, `qemu`, `virt-manager`, rootless `podman` | Opt-in `virtualisation` profile |
| **Electronics (KiCad)** | `kicad` | Opt-in `electronics` profile |
