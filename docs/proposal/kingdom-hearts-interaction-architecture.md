# Kingdom Hearts Interaction Architecture Specification

- **Status:** Working specification for EGM Goldfish review and owner approval (M0).
- **Authority:** [Constitution](../CONSTITUTION.md) §§ 2, 6, 7, 8, 9, 10, 11; [Decision 0017](../decisions.md#0017--mib-range-idle--active-ram-budgets-exact-kingdom-hearts-visual-fidelity-openmono-nerd-font-terminal-typography-and-design-before-build-gate-accepted-by-owner-2026-12-04).
- **Visual Design & Asset Spec:** [kingdom-hearts-visual-design.md](kingdom-hearts-visual-design.md) and [kingdom-hearts-inventory.md](kingdom-hearts-inventory.md).
- **Confirmed baseline** includes Quickshell and QML, keyboard navigation, Niri (Decision 0018), `foot` with OpenMono and Symbols, `tmux`, `Zsh`, `Neovim`, `Yazi` and Televo Re:Collection assets under their applicable licenses. The [512 MiB whole-system ceiling](../engineering/resources.md#whole-system-acceptance) applies to idle and active core use with the browser closed.

---

## Architecture Principles

1. **Single Quickshell runtime, shared state:** One Quickshell process hosts a shared `CommandRegistry`, `TargetModel`, `WorkspaceModel`, `GaugeModel`, and `ThemeTokens` singleton. No per-mechanic daemons.
2. **All 12 mechanics work with effects off:** Lightweight, Balanced, and Cinematic visual profiles share identical keyboard state machines and focus restoration.
3. **64 KiB module boundary:** Each QML component group, state model, and compositor adapter must stay within `65,536` uncompressed bytes per [sizecoding.md](../engineering/sizecoding.md).

---

## Conflict-Free Keybinding Summary

| Mechanic | Primary Binding | Secondary / Cancel |
| --- | --- | --- |
| 1. Command Menu | `Super+Space` | `j`/`k`/`Up`/`Down`, `l`/`Enter`, `h`/`Esc`, `1`–`4` (inside menu) |
| 2. Shortcut Menu / Command Deck | `Super+Alt+1..4`, `Super+Alt+Space` toggle, hold `Tab` in Command Menu | — |
| 3. Lock-On & Target Switching | `Super+T` | `Super+]` / `Super+[` cycle targets |
| 4. Shotlock Multi-Target Batch | `Super+Shift+T` | `Space` mark, `Enter` confirm, `Esc` cancel |
| 5. Reaction & Situation Command | `Super+R` | `Super+Shift+R` dismiss/cycle |
| 6. Drive Forms / Workflow Modes | `Super+D` | `1`–`4` (inside selector), `Super+Shift+D` revert to Base |
| 7. World Map & Workspaces | `Super+1..9` direct jump, `Super+W` World Map | `h`/`j`/`k`/`l` + `Enter` (inside World Map) |
| 8. HP / MP / Focus Gauges | `Super+H` toggle Zen HUD | Inspect via Pause Menu |
| 9. Save Points | `Super+S` | `Enter` confirm, `Esc` cancel |
| 10. Journal (Offline Library) | `Super+J` | Type to filter, `Enter` open |
| 11. Pause Menu | `Super+Escape` | `Tab`/`Shift+Tab`, `h`/`j`/`k`/`l`, `Enter` |
| 12. Notifications & Audio | `Super+N` focus/dismiss | `Super+Shift+N` clear all |

---

## Mechanic Specifications (Constitution §6)

### 1. Command Menu (KH1 / KH2 / KH3)
- **Original game & behavior:** Bottom-left 4-slot vertical list (`Attack`, `Magic`, `Item`, `Party`/`Link`) with a gloved cursor, highlighted active row, dimmed unavailable commands, and (KH3) a lower description strip.
- **Verified reference material:** `Opening_Menu_KH.png`, `Opening_Menu_KHFM.png`, `kh-menu-reference.jpg`, `Fonts/KHMenu.otf`.
- **Desktop equivalent:** A six-row page stays at the lower left. The four original command groups keep their order, followed by Packages and the installed app list. Typing filters by name, generic name or keywords. A glove marks the selection and the bottom strip describes it.
- **Practical productivity value:** Replaces separate launcher, window switcher, and power/settings menus with one consistent spatial-memory menu.
- **Input requirements:** Open with `Super+Space`. At the root, text goes to the search field. Arrows select and `Enter` confirms. In a group, `h` returns to the root and `1`–`4` select a command. See [launcher keys](../guides/keyboard.md#launchers).
- **State transitions:** Opening resets the query. Choose an app to launch it directly or open a group to choose an action. `Esc` dismisses the held shortcut strip first, then closes the menu. Removing a selected app invalidates its selection.
- **Required compositor functionality:** Layer-shell exclusive keyboard focus while open; reliable focus restoration to previous surface on close.
- **Required Quickshell functionality:** `WlrLayershell` holds exclusive focus while open. A lazy loader creates the search field and visible rows. [DesktopEntries](https://quickshell.org/docs/v0.3.2/types/Quickshell/DesktopEntries/) supplies the app list. The menu resolves the selection by ID again before launching.
- **Runtime resource costs:** Negligible when `CLOSED` (surface hidden/unloaded); target `< 15 MiB` delta when open.
- **Accessibility & reduced-motion:** High-contrast gold `#f4cf70` border + text indicator (`>`), no reliance on sound or slide animation, instant transitions when reduced motion is enabled.
- **Failure & recovery behavior:** If command execution fails, surface a non-blocking alert in the lower strip and return focus cleanly to the prior window on `Esc`.
- **Acceptance criteria:** Menu opens in `< 50 ms`, navigates all levels via keyboard only, and restores focus to the prior window on cancel in Niri.

### 2. Shortcut Menu / Command Deck (KH2 / KH3 / BBS)
- **Original game & behavior:** Hold `L1` (KH2/KH3) to reveal 4 instant-cast shortcuts mapped to face buttons, or cycle a linear Command Deck (BBS) with cooldowns.
- **Verified reference material:** `Kingdom Hearts ReCollection/Detailed/` & `Minimal/` ability/magic icons.
- **Desktop equivalent:** Four direct shortcuts launch foot, Yazi, and LibreWolf or toggle audio mute. A bottom-left overlay shows the four chords on the focused output. In the Command Menu it sits above the selected row group on the same display.
- **Practical productivity value:** The same four chords work from any application. The overlay helps you recall them.
- **Input requirements:** `Super+Alt+1..4` runs the Niri bindings directly. `Super+Alt+Space` toggles the overlay. Hold `Tab` while the Command Menu owns keyboard focus for a momentary view. Bare `Super` hold-reveal is disabled because unfocused Wayland layer surfaces cannot receive global modifier events.
- **State transitions:** The overlay starts hidden. Press `Super+Alt+Space` again to dismiss it. Opening the Command Menu, Pause Menu, or notification inbox also dismisses it. The four direct bindings leave the toggle alone. Releasing `Tab`, pressing a back key or losing focus, output or workspace state cancels the held view. Recovery requires a fresh press.
- **Required compositor functionality:** Niri dispatches each numbered chord to its command and sends the toggle chord to Quickshell IPC.
- **Required Quickshell functionality:** The bottom-left layer surface uses `WlrKeyboardFocus.None` and an empty pointer region.
- **Runtime resource costs:** Quickshell loads the overlay while it is visible. The numbered chords work independently of Quickshell.
- **Accessibility & reduced-motion:** Keycaps show the full chord. Reduced motion keeps the reveal fade and removes movement.
- **Failure & recovery behavior:** The overlay closes when the compositor connection drops or the focused output disappears. The toggle requires a current workspace snapshot and a matching output.
- **Acceptance criteria:** The four direct chords run while the overlay is hidden or visible. Toggling the overlay leaves keyboard focus on the current application. The held view preserves the current command row and category and ignores key repeats.

### 3. Lock-On & Target Switching (KH1 / KH2)
- **Original game & behavior:** `R1` locks the camera/reticle onto a specific enemy; `R2`/`L2` cycles targets; lock persists while moving until enemy is defeated or unlocked.
- **Verified reference material:** Re:Collection target/reticle iconography (`Detailed/`).
- **Desktop equivalent:** Explicit window targeting (`Lock-On`) independent of current keyboard focus. Locking a window pins its `(connection_generation, window_id)` in `TargetModel` for subsequent actions (move to workspace, close, send input, focus-by-ID).
- **Practical productivity value:** Eliminates accidental actions on newly popped-up windows and enables reliable multi-window workflows (e.g., terminal + browser/doc).
- **Input requirements:** `Super+T` locks/unlocks focused window; `Super+]` / `Super+[` cycles candidate targets.
- **State transitions:** `UNLOCKED -> LOCKED(gen, id) -> UNLOCKED` (or `INVALIDATED -> UNLOCKED` on window close / IPC reconnect).
- **Required compositor functionality:** Stable unique window IDs (`window.id`), focus-by-ID command (`FocusWindow`), close events.
- **Required Quickshell functionality:** `TargetModel` singleton keyed by `(generation, id)` with QML indicator badge on HUD.
- **Runtime resource costs:** Event-driven state updates only; `< 1 MiB` overhead.
- **Accessibility & reduced-motion:** Persistent text/title badge in HUD (`LOCKED: <app_id>`) so lock state is readable without color or reticle animation.
- **Failure & recovery behavior:** Window close or IPC disconnect immediately clears `LOCKED` state; stale IDs are never dispatched.
- The lock survives title and focus changes. Focusing the locked ID returns to that window. Closing the window clears the lock on its close event. See the [Lock-On trial](../engineering/phase-15-keyboard-validation.md#phase-24-target-selection-tests).

### 4. Shotlock Multi-Target Batch Action (BBS / KH3)

In [Birth by Sleep](https://www.khwiki.com/Shotlock), the player aims at
several targets within the Focus limit before committing an attack.
The desktop keeps that sequence without a time limit on selection.
Shotlock gathers windows from several workspaces to the focused one.
The pointer uses `Detailed/Config/Menu Glove.png` from the owner's
`kingdom-hearts/Kingdom Hearts ReCollection/` collection. See its
`Preview.png` and the [asset inventory](kingdom-hearts-inventory.md).

1. Open with `Super+Shift+T`. Move with the arrows or `J` / `K`. Press
   `Space` to toggle a target. Quickshell numbers the marks and exposes
   checked states to accessibility tools. Reduced motion skips the fade.
2. Mark at least two windows. The first `Enter` shows the workspace and
   display. A rename updates the label. A change of destination requires
   confirmation again. The second `Enter` starts the moves.
3. `TargetModel` skips windows already there. The Niri adapter sends one
   [move](https://docs.rs/niri-ipc/latest/niri_ipc/enum.Action.html#variant.MoveWindowToWorkspace)
   at a time by window and workspace ID, with `focus` off. Require both
   the reply and the destination in the window snapshot in either order.
   The selection and placement report use space bounded by the window count.
   The picker unloads on dismissal and no timer polls for placement.
4. Stop on a closed target, changed destination, error or unconfirmed
   placement after two seconds. Show observed positions and keep the
   outstanding live windows marked. If a late move arrives, refresh the
   counts and marks without resuming the batch. A changed set during a
   retry requires confirmation again. Editing a mark or committing a new
   attempt ends this tracking. Losing the event stream clears all marks.
   `Esc` dismisses the picker and cancels unsent moves. A sent request
   may still take effect.
5. A command that receives no reply for three seconds expires. Close
   its [command socket](https://quickshell.org/docs/v0.3.0/types/Quickshell.Io/Socket/).
   If the event stream remains connected, recheck the unsent requests
   on a fresh connection. Never resend the expired request automatically.

The [acceptance test](../engineering/phase-15-keyboard-validation.md#shotlock-on-the-thinkpad)
must gather two windows from distinct workspaces, preserve the focus of
an unmarked window and return keyboard input to it. An acknowledgement
alone must never advance the selection or close the picker.

### 5. Reaction & Situation Commands (KH2 / KH3)
- **Original game & behavior:** Triangle (`Δ`) prompt appears contextually above the Command Menu for high-priority situational actions (e.g., open chest, parry, finisher) with a countdown bar.
- **Verified reference material:** `kh-menu-reference.jpg`, Re:Collection prompt frames.
- **Desktop equivalent:** Single contextual action slot (`Super+R`) bound dynamically to the highest-priority active event: e.g., copy OTP/URL from latest notification, mount/open newly plugged USB device, jump to failed build pane, or accept Bluetooth pairing.
- **Practical productivity value:** One consistent key (`Super+R`) handles transient desktop events without hunting for popups or tray icons.
- **Input requirements:** `Super+R` executes active Situation Command; `Super+Shift+R` dismisses/cycles queue.
- **State transitions:** `EMPTY -> ACTIVE(action, ttl) -> EXECUTING -> EMPTY` (or `-> EMPTY` on TTL expiry).
- **Required compositor functionality:** None beyond optional urgency/notification signals.
- **Required Quickshell functionality:** `SituationQueue` fed by D-Bus notifications, UPower/udev events, and user-approved IPC hooks *(D-Bus server/client availability in Nix-pinned Quickshell `v0.3.2` unverified; fall back to supervised CLI/FIFO bridge if absent)*.
- **Runtime resource costs:** Event-driven D-Bus/IPC listeners; bounded queue (max 8 items).
- **Accessibility & reduced-motion:** Static prompt strip with remaining seconds text; no flashing required.
- **Failure & recovery behavior:** Command failure logs error to Journal/notification and pops item safely.
- **Acceptance criteria:** Contextual notification/event populates `Super+R` within `100 ms` and executes cleanly via keyboard.

### 6. Drive Forms & Command Styles (KH2 / BBS)
- **Original game & behavior:** Drive Forms (Valor, Wisdom, Master, Final) and Command Styles transform abilities and appearance for a specialized combat role.
- **Verified reference material:** `Detailed/Forms/` (`Valor Form Orb.png`, `Wisdom Form Orb.png`, `Master Form.png`, `Final Form Orb.png`).
- **Desktop equivalent:** Explicit desktop workflow modes (`Engineering`, `Research/Security`, `Focus/Minimal`, `Presentation`) switching compositor gaps/animations, notification DND, visual profile (`Lightweight`/`Balanced`/`Cinematic`), and optional pinned Command Deck slots.
- **Practical productivity value:** One keychord adapts desktop distraction level, battery/animation profile, and quick-launch tools to the current workload.
- **Input requirements:** `Super+D` opens Form selector; `1`–`4` activates Form; `Super+Shift+D` reverts to Base Form.
- **State transitions:** `BASE -> FORM(name) -> BASE`.
- **Required compositor functionality:** Dynamic reload or IPC toggle of gaps/borders/animations (or profile-aware config).
- **Required Quickshell functionality:** `ThemeTokens` & `ProfileState` reactive bindings; lazy-unload heavy effects in `Focus/Minimal` (`Lightweight`).
- **Runtime resource costs:** Switching to `Lightweight` must measurably reduce GPU/CPU wakeups.
- **Accessibility & reduced-motion:** `Focus/Minimal` forces reduced motion and disables non-essential audio/blur.
- **Failure & recovery behavior:** Invalid form state falls back to `BASE` (`Balanced`) without killing active windows.
- **Acceptance criteria:** Switching Forms updates visual profile and Command Deck slots without restarting Quickshell or losing windows.
- **Stock implementation:** The Pause layout offers four forms. Enter applies the highlighted form and Escape keeps the current form. A form focuses its named workspace when Niri reports it, including when the workspace is on a different output. Focus and Presentation suppress notification popups and optional sound cues. Focus also reduces shell motion. Base leaves the current workspace and restores independent DND and motion preferences. Compositor profiles, optional Command Deck pins, and on-device motion and wakeup measurements remain open.

### 7. World Map / World Traversal / Gummi Ship Transitions (KH1 / KH2 / KH3)
- **Original game & behavior:** Worlds represent distinct zones connected via the World Map; Gummi Ship transitions bridge worlds.
- **Verified reference material:** Re:Collection `Progression/` & `Wallpapers/`.
- **Desktop equivalent:** Workspaces/tags mapped as named Worlds (e.g., `01 Code`, `02 Web`, `03 Labs`, `04 Docs`, `05 Comms`) with a keyboard-navigable World Map overview (`Super+W`) showing per-workspace window counts and monitor assignments.
- **Practical productivity value:** Spatial overview of all workspaces and monitors without mouse drag.
- **Input requirements:** `Super+1..9` direct jump; `Super+W` opens World Map; `h`/`j`/`k`/`l` selects world; `Enter` switches.
- **State transitions:** `HIDDEN -> WORLD_MAP -> SWITCHING -> HIDDEN`.
- **Required compositor functionality:** Workspace/tag list & active/urgent state; workspace/tag switch action; multi-monitor output mapping.
- **Required Quickshell functionality:** `WorkspaceModel` synchronized from `CompositorAdapter`.
- **Runtime resource costs:** Rendered only while `WORLD_MAP` is open; zero background animation when hidden.
- **Accessibility & reduced-motion:** Instant workspace switch when effects are disabled; clear numeric + name labels.
- **Failure & recovery behavior:** After Niri reindexes workspaces, reconcile workspace IDs from the event stream.
- **Acceptance criteria:** World Map reflects the workspace membership and active output that Niri reports.

### 8. HP, MP & Focus Resource Gauges (KH1 / KH2 / KH3)
- **Original game & behavior:** Bottom-right HUD gauges: HP (green), MP (blue, recharge state), Focus (orange/yellow).
- **Verified reference material:** `Preview.png` gauge lettering (`KHData.otf`).
- **Desktop equivalent:** Compact HUD cluster showing:
  - **HP:** Battery percentage + thermal/power-profile state (AC vs battery, critical low-battery warning).
  - **MP:** Available RAM / swap pressure (charging/reclaimable indicator).
  - **Focus:** CPU/iGPU utilization or active workload indicator.
- **Practical productivity value:** Glanceable system health without running a heavy terminal monitor continuously.
- **Input requirements:** Always-visible minimal HUD (or toggleable with `Super+H` in Zen mode); clicking/selecting via Pause Menu opens `btop` in `foot`.
- **State transitions:** `NORMAL -> LOW_WARNING(HP<15% or RAM>85%) -> CRITICAL` (feeds Situation Command).
- **Required compositor functionality:** Layer-shell anchored top/bottom corner (`ExclusiveZone` or overlay).
- **Required Quickshell functionality:** Single shared `SystemMonitor` reading `/proc/meminfo`, `/sys/class/power_supply`, `/sys/class/thermal` at `>= 2000 ms` intervals (paused when screen locked/idle).
- **Runtime resource costs:** `< 0.5%` CPU; zero child `top`/`free` process spawning.
- **Accessibility & reduced-motion:** Numeric percentages always readable alongside bars; no continuous pulse animations at idle.
- **Failure & recovery behavior:** Missing sysfs sensor (e.g., desktop without battery) hides/marks `AC` gracefully without spamming logs.
- **Acceptance criteria:** Single-process sysfs reads, `< 1%` CPU overhead, pauses sampling on idle/lock.

### 9. Save Points (KH1 / KH2 / KH3)
- **Original game & behavior:** Glowing ring where the player saves progress, restores HP/MP, or boards the Gummi Ship.
- **Verified reference material:** Re:Collection progression and save iconography.
- **Desktop equivalent:** Open the Save Point in the Pause Menu to inspect the active NixOS version and revision or the latest completed snapshot in the configured Restic repository.
- **Practical productivity value:** Verify the active configuration and backup freshness before maintenance or recovery.
- **Input requirements:** Press `Super+S` or choose 保存 in the Pause Menu. Select an inspection with `Enter`. Press `Esc` to return to the current application.
- **State transitions:** `CLOSED -> INSPECT -> RESULT -> CLOSED`. Reopening the panel clears the previous result.
- **Required compositor functionality:** Focus the existing Pause Menu layer while open.
- **Required Quickshell functionality:** Run the selected read-only inspection through the existing bounded process and show its result in the work area.
- **Runtime resource costs:** Each inspection runs once when requested. The booted-system check has a four-second timeout. The backup check has a fifteen-second timeout.
- **Accessibility & reduced-motion:** Display version and snapshot date as plain text. Retain the existing Pause Menu keyboard and reduced-motion behavior.
- **Failure & recovery behavior:** Show missing backup configuration, repository errors, and timeouts in the work area. Follow the [recovery guide](../guides/maintenance-and-recovery.md) for backup or boot repair.
- **Acceptance criteria:** Show the active version and the configured repository's latest snapshot time. Restore focus on closing and avoid background work.

### 10. Journal (Jiminy's Journal — KH1 / KH2 / KH3)
- **Original game & behavior:** Pause-menu compendium of worlds, characters, abilities, and story summaries.
- **Verified reference material:** `Fonts/KHData.otf`, `library/index.html`.
- **Desktop equivalent:** Quick-search launcher into the local Offline Engineering Library (`library/index.html`, Arm Reference, C/C++/Go/Rust/Electronics/Wayland guides) plus recent system/desktop notification history.
- **Practical productivity value:** Instant offline keyboard access to engineering docs and missed notifications.
- **Input requirements:** `Super+J` opens Journal search; type to filter; `Enter` opens selected local HTML page in configured browser (or `less`/viewer).
- **State transitions:** `CLOSED -> SEARCHING -> OPENING_DOC -> CLOSED`.
- **Required compositor functionality:** Layer-shell keyboard focus; browser window focus on launch.
- **Required Quickshell functionality:** Index loaded lazily from `library/catalogue.txt` / local metadata + notification ring buffer.
- **Runtime resource costs:** Lazy-loaded on first open; bounded history ring buffer.
- **Accessibility & reduced-motion:** Full keyboard filtering and clear monospace/serif readability.
- **Failure & recovery behavior:** Missing `library/` path shows clear path error without crashing Quickshell.
- **Acceptance criteria:** Opens offline library index/guides in `< 200 ms` with zero network access.
- **Stock implementation:** `Super+J` opens the local LibreWolf start page, which filters its bundled references with the keyboard. The full library remains in the local repository checkout and can be bookmarked from the browser. Notification history remains available from `Super+N`. Startup timing and packaged file loading still need the stock x86-64 run.

### 11. Pause Menu (KH1 / KH2 / KH3)
- **Original game & behavior:** Full-screen/modal pause overlay exposing Status, Items, Equipment, Config, and Save/Quit.
- **Verified reference material:** `Opening_Menu_KH.png`, `kh-menu-reference.jpg`.
- **Desktop equivalent:** Unified system control center (`Super+Escape`) for session lock, suspend/poweroff/reboot, PipeWire audio sink/volume (`wpctl`), `iwd` Wi-Fi (`iwctl`), `BlueZ` Bluetooth (`bluetoothctl`), and visual profile/reduced-motion toggles.
- **Practical productivity value:** Replaces `pavucontrol`, `nm-applet`, `blueman`, and separate logout menus with one keyboard-driven Quickshell surface.
- **Input requirements:** `Super+Escape` toggles; `Tab`/`Shift+Tab` switches tabs; `h`/`j`/`k`/`l` adjusts controls; `Enter` confirms power actions with two-step confirm.
- **State transitions:** `CLOSED -> PAUSED(tab) -> CONFIRM_POWER -> EXECUTED` (or `-> CLOSED`).
- **Required compositor functionality:** Exclusive layer-shell keyboard focus; DPMS/lock handoff on lock/suspend.
- **Required Quickshell functionality:** PipeWire/BlueZ/iwd D-Bus or on-demand CLI adapters (`wpctl`, `bluetoothctl`, `iwctl`) instantiated only while `PAUSED` *(native D-Bus bindings in Nix-pinned Quickshell `v0.3.2` unverified; CLI adapters remain the baseline fallback)*.
- **Runtime resource costs:** Zero polling when `CLOSED`; adapters torn down on close.
- **Accessibility & reduced-motion:** Two-step confirmation for poweroff/reboot; clear text labels for all toggles.
- **Failure & recovery behavior:** Missing `iwd` or `BlueZ` daemon disables that tab cleanly with status message.
- **Acceptance criteria:** Full audio, Wi-Fi, Bluetooth, lock, and power control via keyboard alone.

### 12. Menu Selection Feedback, Notifications & Audio
- **Original game & behavior:** Crisp cursor chime on move, confirm chime, cancel chime, and distinct notification banners.
- **Verified reference material:** `Kingdom Hearts ReCollection/Sound Effects/`.
- **Desktop equivalent:** Unified notification toast queue + optional `libcanberra` / PipeWire event sounds gated by visual/audio profile (`Muted` / `Subtle` / `Full`).
- **Practical productivity value:** Non-intrusive, consistent feedback for focus, errors, and background completions.
- **Input requirements:** `Super+N` focuses/dismisses latest notification; `Super+Shift+N` clears all.
- **State transitions:** `IDLE -> TOAST_VISIBLE(ttl) -> HISTORY` (or `-> DISMISSED`).
- **Required compositor functionality:** Layer-shell top-right toast surface (`KeyboardFocus.None`).
- **Required Quickshell functionality:** `org.freedesktop.Notifications` D-Bus server in the single Quickshell runtime *(unverified in Nix-pinned Quickshell `v0.3.2`; if unsupported, retain minimal `dunst`/CLI bridge until verified)*.
- **Runtime resource costs:** Bounded toast cache (`<= 50` entries); zero audio daemon overhead when muted.
- **Accessibility & reduced-motion:** All feedback is 100% legible visually without audio; reduced motion disables slide/fade.
- **Failure & recovery behavior:** Audio playback failure never blocks UI state transitions.
- **Acceptance criteria:** `notify-send` renders themed toast, supports keyboard dismiss and Situation Command (`Super+R`) action invocation.

---

## Deferred / Excluded Constitution §6 Candidate Mechanics

To preserve a coherent, keyboard-first interaction language without decorative bloat (Constitution §6), the following franchise mechanics are deferred or excluded from the initial desktop specification:

- **D-Links & Party Systems:** Cooperative multi-user/remote-peer session sharing is out of scope for a single-user workstation; Tailscale peer status lives in the Pause Menu network tab.
- **Flowmotion:** Spatial momentum/wall-kick traversal has no non-gimmicky keyboard desktop equivalent beyond Niri's scrollable strip and World Map (`Super+W`).
- **Inventory, Equipment & Synthesis:** Arbitrary file/package/dotfile management is already handled cleanly by `Yazi`, declarative Nix flakes, and `Neovim`; wrapping them in RPG inventory metaphors would obscure real system state.
