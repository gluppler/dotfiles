# MangoWC and Niri prototype evidence

This source comparison prepares the prototype gate in the
[architecture proposal](architecture-proposal.md). The revisions below were
inspected on 2026-12-03. They are evidence points, with package pins and VM
validation still pending.

## Open compositor decision

Select one compositor for the daily-driver configuration after independent
peer verdicts and comparable trials. The owner asked the federation to
debate these options before selecting one.

| Option | Argument to test | Counterargument to test |
| --- | --- | --- |
| Niri | Codex suggests trying Niri first. Its scrollable tiling and single event stream may suit the keyboard workflow and keep the Quickshell adapter small. | Scrolling alone is available elsewhere. Verify daily workflow, workspace semantics, compatibility and the actual resource footprint. [Design principles](https://niri-wm.github.io/niri/Development%3A-Design-Principles.html), [IPC](https://niri-wm.github.io/niri/IPC.html) |
| MangoWC | Per-tag layouts offer scrolling as well as traditional tiling. This may preserve useful patterns from the current workflow. | The documented watcher path uses separate subscriptions for windows, focus and tags. Measure their cost and test state consistency. [Layouts](https://mangowm.github.io/docs/window-management/layouts/), [IPC](https://mangowm.github.io/docs/wm/ipc/) |
| Hyprland | Keep the known baseline if switching yields no material improvement. Its current scrolling layout can also support a keyboard-first comparison. | Confirm whether maintaining the baseline still costs less after accounting for closure, resource use and maintenance. [Scrolling layout](https://wiki.hypr.land/configuring/layouts/scrolling-layout/) |

Each eligible peer should record an independent recommendation, the
strongest case against it, the evidence used and any open verification.
Compare keyboard focus recovery, target locking and multi-selection, desktop
compatibility, adapter byte size, and the agreed resource and latency metrics.
Keep the decision open until the equivalent trials and peer verdicts are
recorded and the owner approves the selection.

## IPC capabilities

| Capability | MangoWC at `7489df105e834e80b5a58d3bb90b86ac39d0236d` | Niri at `81367d1c9ba94ad7b137ef4efab6549057e7b7e3` |
| --- | --- | --- |
| Window inventory and focus | Independent `mmsg watch all-clients` and `watch focusing-client` subscriptions. The implementation sends initial state for each. All-client views are snapshots keyed by client ID. | One JSON `EventStream` supplies initial state and changes, including window replacement, upsert, close and focus. A focused window can arrive through an upsert. |
| Workspace model | `watch all-tags` provides the tags by monitor. Inspect tag membership and output identity. Test windows visible on multiple tags. | Workspace events report workspace IDs and activation. Window membership refers to workspace ID. A workspace index can change. |
| Address an explicit window | `mmsg dispatch focusid client,<id>` maps to `focus_by_id` in the inspected source. The IPC server rejects an unknown explicit ID. It can acknowledge dispatch independently of an observed focus change. | `Action::FocusWindow` accepts a window ID. Use the resulting focus state to verify the outcome. |
| Smallest transport to trial | Use the upstream `mmsg` watches in supervised Quickshell processes and one-shot actions. Measure the cost of the watcher processes. Direct socket use requires separately proving the pinned protocol contract and a meaningful resource benefit. | One Quickshell Unix socket for the event stream and a short-lived request socket for explicit actions. Use the documented newline-delimited JSON protocol. |

MangoWC evidence: [IPC manual](https://github.com/mangowm/mango/blob/7489df105e834e80b5a58d3bb90b86ac39d0236d/docs/ipc.md),
[watch snapshots and dispatch](https://github.com/mangowm/mango/blob/7489df105e834e80b5a58d3bb90b86ac39d0236d/src/ipc/ipc.c#L907),
[focusid registration](https://github.com/mangowm/mango/blob/7489df105e834e80b5a58d3bb90b86ac39d0236d/src/config/binding_parse.c#L534),
[focus implementation](https://github.com/mangowm/mango/blob/7489df105e834e80b5a58d3bb90b86ac39d0236d/src/dispatch/bind.c#L2810).

Niri evidence: [IPC guide](https://niri-wm.github.io/niri/IPC.html),
[pinned request and event types](https://github.com/niri-wm/niri/blob/81367d1c9ba94ad7b137ef4efab6549057e7b7e3/niri-ipc/src/lib.rs).

Quickshell supplies [Unix sockets](https://quickshell.org/docs/v0.3.2/types/Quickshell.Io/Socket/),
[process streams](https://quickshell.org/docs/v0.3.2/types/Quickshell.Io/Process/)
and [layer-shell keyboard focus](https://quickshell.org/docs/v0.3.2/types/Quickshell.Wayland/WlrLayershell/).
Verify the exact Nix-pinned Quickshell version before relying on these APIs.
Use an exclusive command panel only while the menu is active. Verify that
cancel restores application keyboard focus and closing the panel releases
its layer surface.

## Owner-provided design references

On a host with the owner's files, resolve the primary checkout from any
linked worktree:

```sh
primary_worktree=$(git worktree list --porcelain | sed -n '1s/^worktree //p')
asset_reference_dir="$primary_worktree/kingdom-hearts"
```

| Local reference | Design evidence |
| --- | --- |
| `Opening_Menu_KH.png` and `Opening_Menu_KHFM.png` | A vertical command list, a compact marker on the focused row, and visually distinct unavailable commands. |
| `kh-menu-reference.jpg` | The Kingdom Hearts III menu puts a highlight on the focused command and describes the command in a separate lower strip. |
| `Kingdom Hearts ReCollection/Preview.png` | Televo's Re:Collection preview shows detailed and simplified icon families, gauge lettering, typefaces and wallpapers. |

Use these visual cues when reviewing an original command menu. Focus,
availability, confirmation and cancellation need visible feedback without
motion or sound. Static title-screen images provide visual evidence.
Use the shared interaction contract and trial below for target lock,
multi-selection and workspace behavior.

The ZIP is 402,400,740 bytes as supplied. It is reference storage, and a
deployed profile needs a separate budget for the assets it selects. The
directory stays local under the charter's asset rules. Exact-commit review
and VM checks must remain possible with the directory absent, using the
asset-free profile.

## Shared interaction contract for review

Use one model for the command menu, target selection and shortcut deck.
The compositor adapter exposes the current focused window, available targets,
workspace or tag membership, and actions addressed by ID. Keep the target
lock and multi-selection in the shared model. A lock retains the chosen
entity when focus changes. Confirmation resolves an explicit selection set.
An absent selection disables actions requiring a target.

Use a connection generation with compositor IDs. Reject stale IDs across
restarts and preserve ID precision across QML and IPC. Treat incomplete or
inconsistent data as unavailable for actions that require it. Niri describes
transient inconsistency across related workspace and window events. MangoWC
uses separate streams, so the adapter must tolerate either update order and
wait for the needed initial snapshots before exposing actions. Reconcile
from streams after reconnect. Drop stale pending commands. Use a bounded
confirmation wait for actions, without polling.

## Equivalent trial

1. Use the same Quickshell revision, asset pack, visual profile and keyboard
   bindings. Open a fixed set of applications with two same-title windows,
   two workspaces or tags, and the same output arrangement. Record the
   exact commits and package closure for each trial.
2. Open the command menu, move the selection, cancel and verify keyboard
   focus recovery. Lock a target, change application focus, then invoke
   focus-by-ID. Confirm the intended window receives focus. Verify the lock
   survives title changes and clears on close. Repeat with a window closed
   between selection and dispatch.
3. Select multiple windows, then perform the same allowed batch action
   where verified on both. Record each affected window. Exercise workspace
   switching and the shortcut deck in both workflow modes. Test a MangoWC
   window on more than one tag and a Niri workspace reindex. Record any
   capability gap without silently changing the common action.
4. Disconnect IPC during a selection. Reconnect and verify that actions
   cannot target recycled IDs or run from stale snapshots. Repeat with
   effects disabled and under all three visual profiles.
5. Record PSS for Quickshell and all IPC helper processes, closure size,
   startup, frame times and key-to-visible-response latency, alongside
   the [desktop resource protocol](../engineering/resources.md). The
   compositor decision follows the equivalent VM trials and authorized
   T14 measurements.

This work verifies the source interfaces only. It leaves both candidate
comparisons open and makes no runtime parity or resource claim.
