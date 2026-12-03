# MangoWC and Niri prototype evidence

This source comparison prepares the prototype gate in the
[architecture proposal](architecture-proposal.md). The revisions below were
inspected on 2026-12-03. They are evidence points, with package pins and VM
validation still pending.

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
