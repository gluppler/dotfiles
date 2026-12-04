# Phase 10 acceptance preflight

Phase 9b is integrated at `4bd169f80be3a32dbcc1ac7cbbc0830a72cd5849`.
Decision 0018 selects Niri and Quickshell and approves the Phase 10 design.
The six profile evaluations show that Nix can resolve the system derivations.
Graphical session, interaction, and resource acceptance still need runtime
evidence. [Decision 0018](../decisions.md#0018--compositor-selection-d18--niri-non-negotiable-4-pillar-acceptance-gate-and-design-before-build-gate-approval-accepted-by-owner-2026-12-04) · [QEMU evaluation](../engineering/qemu-eval-report.md)

## Pinned Niri capabilities

The Nixpkgs pin `c555305170f8bdcc9d420912c04cdf3d6d61d08c` packages Niri
26.04 from `v26.04`. Its IPC defines `FocusWorkspace`,
`MoveWindowToWorkspace`, `FocusWindow`, and `CloseWindow`. Both workspace
actions accept `WorkspaceReferenceArg::Id(u64)`. A workspace ID survives
reindexing, so the adapter can use that ID in its model and IPC actions.
Window and workspace IDs need exact integer handling at the QML boundary.
[Pinned Nix expression](https://github.com/NixOS/nixpkgs/blob/c555305170f8bdcc9d420912c04cdf3d6d61d08c/pkgs/by-name/ni/niri/package.nix) · [IPC actions and references](https://github.com/niri-wm/niri/blob/v26.04/niri-ipc/src/lib.rs#L478)

`EventStream` sends full initial state and then updates. The upstream
protocol permits a workspace removal to arrive before a window update
that changes its workspace ID. Wait for the initial workspace and window
snapshots after each reconnect. Test the removal sequence with an active
window target. Prevent an action from resolving against the missing workspace
and verify that the next valid update restores targeting.
[Niri event stream contract](https://github.com/niri-wm/niri/blob/v26.04/niri-ipc/src/lib.rs#L100)

## Evidence required for the four gates

| Gate | Evidence to capture |
| --- | --- |
| Visual design | Capture the same named screens at fixed resolution, scale, and visual profile. Record approval of the visual design, input feedback, legibility, and asset provenance. Use the owner-supplied references in the primary worktree. |
| Keyboard interaction | Record a trace for each of the twelve mechanics. Include confirmation, cancellation, focus restoration, and a window or workspace disappearing mid-action. Repeat the traces with reduced motion. |
| Presentation | Record refresh rate, frame times, and key-to-visible latency. Include dropped frames and missed actions. Check tearing and variable refresh rate on the authorized T14 display. |
| Resources | Measure whole-system and component memory, CPU and per-core activity, wakeups, GPU, disk and network I/O, and power. Keep the core desktop and optional workloads in distinct runs. |

Run the idle trace after the 60-second settle. Capture the full ten-minute
idle window specified for wakeups. Use the same captured input sequence for
each core-active run. Open the HUD and Command Menu and confirm that `foot`,
`tmux`, Zsh, Neovim, and Yazi perform their scripted work. Record errors,
completed actions, and a range for each metric. For a measured Niri and
MangoWM comparison, alternate profiles for at least five runs of each and
report the median and range. [Approved resources](../engineering/resources.md) · [Comparative protocol](../proposal/compositor-comparative-spec.md#4-controlled-validation--benchmark-protocol-constitution-38)

For the `<= 1%` idle CPU gate, record the numerator, denominator, sample
interval, and online logical CPU count. The proposed basis is the change
in active CPU ticks divided by the change in available ticks across all
online logical CPUs. Also report each core's peak and the aggregate usage
in single-core equivalents. A package average can hide a saturated core.
Confirm the interpretation of the `<= 1%` threshold before a pass verdict.
Keep I/O wait and VM steal visible as separate counters.
[Linux `/proc/stat` documentation](https://docs.kernel.org/filesystems/proc.html#miscellaneous-kernel-statistics-in-proc-stat)

Use a separate diagnostic run to attribute wakeups and other spikes. A
sampling tool can create wakeups of its own. Record start and end counters
for disk and network. Record the exact GPU and power counters available to
the guest. Use the T14 for physical display, battery, thermal, and Intel GPU
results. The guest can verify session behavior and guest measurements.

## Findings for the acceptance record

- The desktop proposal says the stack was verified against all four gates.
  Record the owner decision and leave runtime status pending until the
  evidence exists. [Architecture proposal](../proposal/architecture-proposal.md#5-desktop-session)
- Decision 0018 describes the Niri event stream as atomic. Retain the
  documented ordering exception in the acceptance criteria. The prototype
  currently starts `niri msg --json event-stream` as a child process. Direct
  socket IPC is a design change with its own reconnect and state tests.
  [Current Niri adapter](../../modules/home/compositor/niri/Adapter.qml)
- The benchmark table names `Super+Space`. The current prototype binds
  `Mod+D`. Capture the configured key and verify the approved binding in
  the final session. [Current Niri configuration](../../modules/home/compositor/niri/default.nix)
- The resource table lists `kernel.nmi_watchdog = 0` as a fixed tuning step.
  The setting disables hard-lockup detection. Preserve the baseline setting
  during comparative runs and require a separate decision and evidence for
  any change. [Linux lockup detector](https://docs.kernel.org/admin-guide/lockup-watchdogs.html)
- Decision 0017 now agrees with the resource table on the per-component
  PSS hard ceilings. The compositor ceiling is 128 MiB. Quickshell and the
  combined desktop support services each have a 160 MiB ceiling. The
  earlier 96, 128, and 128 MiB figures are targets.
