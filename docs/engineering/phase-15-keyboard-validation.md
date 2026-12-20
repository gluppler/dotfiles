# Phase 15 keyboard validation and visual handoff

The owner rejected the initial visual direction on 2026-12-07
(Asia/Kuala_Lumpur) and assigned the full-environment mockup queue to
Gemini. The VM sections record behavior before the redesign. The
[ThinkPad run](#shotlock-on-the-thinkpad) covers the later picker.

## Build and session

The run used the desktop sources at
`4a53207c1e5ca6effc0bb49b13c9b22882231ec3`. The locked flake evaluated
`vm-niri`, `vm-niri-x86_64`, `niri`, and `nixos`. The `vm-niri` closure
installed and booted twice on a disposable AArch64 HVF disk. The installed
guest ran Niri 26.04 and Quickshell 0.3.2. `niri validate` exited 0, and
`systemctl --failed` listed zero failed units. Home Manager reported that
`programs.ssh.matchBlocks` is deprecated.

Canonical `main` advanced to `b4ad8815b12dc18618a7d5ee11db536d4424fe04`
during the test. The flake inputs and desktop sources were identical at
these two revisions. The single shared VM ran one guest at a time. Cleanup
removed its disk and firmware state. No QEMU process remained.

## Keyboard and IPC results

The asset-free guest rendered Niri inside Weston at 1280 × 800 and 60 Hz.
A follow-up rendered inside headless Sway to test key delivery through the
parent compositor. Both keyboard fixtures exited 1. Input delivery limits
the claims below.

| Interaction | Observed result |
| --- | --- |
| Pause Menu Key Map | Weston delivered Up and Enter inside the menu. The Key Map opened. Escape returned to the pause menu. A second Escape closed it. Niri's startup help obscured the Key Map in the captured frame. |
| Do Not Disturb | The IPC toggle suppressed a new notification banner. The inbox remained accessible, and Escape closed it. A new notification showed a banner after DND was disabled. |
| Drive Forms | IPC cycled four visible HUD labels and returned to the original label. The current implementation changes the label and requests a sound. The planned workspace and effects changes remain open. |
| Situation Command | An IPC request displayed the prompt and executed a fixture action. The prompt expired after its configured interval, and triggering the expired action produced no side effect. Neither keyboard fixture proved the global shortcuts. |
| Quickshell | Both runs rendered the wallpaper layer and HUD. Neither matched the QML error patterns in the fixture log check. |

The Sway fixture's virtual keyboard connection reported broken pipes.
Treat its keyboard-dependent failures as input fixture failures pending
a test with working input delivery. Native keyboard bindings, DRM/KMS
presentation, audio playback, and physical resource behavior remain open.

## Visual evidence for the mockups

The HUD currently reads as a bordered status card with generic bars.
The design work needs to address the overall composition and selection
language across the environment. Use separate game references for the
title-screen composition and in-session interaction. A Drive Form also
needs observable workflow behavior for the HUD to describe.

The owner's local reference inventory and the interaction specifications
describe the surfaces and keyboard states the mockups should cover.
[Visual reference inventory](../proposal/kingdom-hearts-visual-design.md)
· [Interaction specification](../proposal/kingdom-hearts-interaction-architecture.md)

Test scripts, cropped asset-free captures, and the sanitized run summary
are available in the Git common directory under
`daily-driver-state/validation/phase15-vm-4a53207c/`.

## Phase 24 target selection tests

The original AArch64 trials used Niri 26.04 nested in Weston at
`a25c86e0a`. The old `Mod+T` binding cycled windows. The Lock-On
prototype pinned one ID without moving focus. It survived a title and
focus change. Both cycling directions and release worked. Closing the
target or losing the event stream cleared the pin.

The Shotlock trial moved two windows without taking focus from a third.
The destination's ID survived a rename. Niri replied `Handled` to a move
involving a closed window and to a move targeting an unknown workspace.
Neither changed a window's position. An earlier move remained in effect.
The original records are in `lock-on-keyboard-a25c86e0/evidence.json`
and `shotlock-niri-actions-a25c86e0/evidence.json` under
`daily-driver-state/validation/` in the shared Git directory.

## Shotlock on the ThinkPad

On 21 December 2026, the x86-64 test used the built Home Manager files
and an isolated Niri session on the ThinkPad. Three foot windows started
on Engineering, Research and Focus. The first two had fixture titles
`Yazi` and `Neovim`. The test recorded window IDs, workspace IDs and
focus before and after the [keyboard sequence](../guides/keyboard.md#command-states-and-notifications).

- After the first `Enter`, `Esc` restored input with the snapshot unchanged.
- Confirming twice moved the first two windows to Focus. The third kept
  focus and received the next typed line. Repeating the selection showed
  two already present. Closing a marked window during confirmation left
  the other one selected.
- `Super+T` pinned the third window. After a separate focus change,
  `lockOn focus` returned to its ID. Both bracket keys cycled correctly.
  Releasing the pin left a subsequent focus change intact.
- A separate move in the private compositor targeted a nonexistent
  workspace. Niri again returned `Handled` with an unchanged snapshot.
  The shell checks both the [reply](https://docs.rs/niri-ipc/latest/niri_ipc/enum.Response.html)
  and [window events](https://docs.rs/niri-ipc/latest/niri_ipc/enum.Event.html).

The Qt tests control reply order and simulate timeouts, late moves,
cancellations, renames, output changes, partial moves and windows closing.
Run them with `nix build --no-link .#checks.x86_64-linux.quickshell-qml`.
The [adapter test](../../dev/tests/test_compositor_niri.py) puts a focus
request behind a move, then places the window before Niri receives the
move request. Only the focus request may proceed. The picker stays open.

The [queue test](../../dev/tests/ShotlockQueue.qml) runs the packaged
Quickshell against a private socket. The server withholds the first
reply. After the picker times out, the test queues two focus requests
and a confirmed retry, then closes one focus target. Before the fix,
the server received one request in total. Afterward the fresh connection
received one valid focus request and both retry moves.

The separate desktop test exercised real Niri and Quickshell without
activating a system or moving any windows in the owner's session.
