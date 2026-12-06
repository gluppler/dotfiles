# MangoWM vs Niri Comparative Specification

- **Status:** Historical comparison. Decision 0018 selected Niri on 2026-12-04. The owner retired MangoWM on 2026-12-05.
- **Authority:** [Constitution](../CONSTITUTION.md) §§ 3, 8, 9, 10, 11, 38.
- **Verified IPC Evidence:** [compositor-prototype.md](compositor-prototype.md) (MangoWM `7489df105e834e80b5a58d3bb90b86ac39d0236d`, Niri `81367d1c9ba94ad7b137ef4efab6549057e7b7e3`, Quickshell `v0.3.2`).
- **Compliance:** Hyprland is permanently superseded for production and excluded from the candidate set.

---

## 1. Shared `CompositorAdapter` Interface Contract

Both compositor prototypes must expose an identical QML/JS interface to the shared Kingdom Hearts UI (`CommandRegistry`, `TargetModel`, `WorkspaceModel`):

- **Read-only reactive properties:**
  - `readonly property int connectionGeneration` (incremented on every IPC reconnect; invalidates all prior locks/selections).
  - `readonly property bool ready` (true only after initial window + workspace/tag + focus snapshots have arrived).
  - `readonly property string focusedWindowId` (stringified to preserve 64-bit integer precision across QML).
  - `readonly property var windows` (list of `{id, title, appId, workspaceId, outputName, isFocused, isFloating}`).
  - `readonly property var workspaces` (list of `{id, name, outputName, isActive, isUrgent}`).
  - `readonly property var capabilities` (explicit capability flags populated from verified IPC support, e.g., `canMoveWindow`, `canCloseWindow`, `canSwitchWorkspace`).
- **Bounded action methods:**
  - `focusWindow(generation, windowId)` -> verified on both candidates; rejects if `!ready || generation !== connectionGeneration`.
  - `moveWindowToWorkspace(generation, windowId, workspaceId)` -> *(unverified — gate via capability probe; disable cleanly in UI if unsupported on either compositor)*.
  - `closeWindow(generation, windowId)` -> *(unverified — gate via capability probe; disable cleanly in UI if unsupported)*.
  - `switchWorkspace(generation, workspaceId)` -> *(unverified — gate via capability probe; disable cleanly in UI if unsupported)*.
- **Invariant:** No polling loops. All state updates arrive from event-driven IPC streams; actions return asynchronously or confirm via subsequent state events.

---

## 2. Candidate A: MangoWM (`MangoWC` / `mangowm`)

- **Architecture & Layout Model:** C/wlroots-based compositor supporting per-tag layouts (such as scroller, tile, monocle, deck, grid, floating — *exact layout list and tag bitmask range `1..9` pending live verification*) and tag membership.
- **Verified IPC Mechanism (`7489df10`):**
  - Separate `mmsg` watch subscriptions via Quickshell `Process`: `mmsg watch all-clients`, `mmsg watch focusing-client`, `mmsg watch all-tags`.
  - Explicit window targeting via `mmsg dispatch focusid client,<id>` (`focus_by_id` in `src/dispatch/bind.c`).
  - Per-ID window move, close, and workspace-switch commands are *(unverified — check pinned `7489df10` `binding_parse.c` before enabling in `capabilities`)*.
- **Adapter Engineering & Risks:**
  - Must maintain separate readiness flags (`clientsReady && focusReady && tagsReady`) before setting `ready = true`, tolerating arbitrary arrival order.
  - Multi-tag windows (a client visible on > 1 tag simultaneously) require mapping to a canonical primary `workspaceId` or array membership in `WorkspaceModel` without duplicating window IDs in `TargetModel`.
  - Multiple `mmsg` watch child processes must have their combined PSS measured alongside the compositor and Quickshell.
- **Module Size Target:** `modules/home/compositor/mangowm/` strictly `<= 65,536` uncompressed bytes.

---

## 3. Candidate B: Niri

- **Architecture & Layout Model:** Rust/Smithay scrollable-tiling Wayland compositor with infinite horizontal strip per monitor, dynamic workspaces, and built-in overview/animation model.
- **Verified IPC Mechanism (`81367d1c`):**
  - Single newline-delimited JSON `EventStream` over `$NIRI_SOCKET` via Quickshell `Socket`, plus short-lived request socket for `Action::FocusWindow`.
  - Workspace-switch, window-move, and close actions are *(unverified — check pinned `81367d1c` `niri-ipc/src/lib.rs` before enabling in `capabilities`)*.
- **Adapter Engineering & Risks:**
  - `EventStream` delivers initial state and incremental upserts/removals in one stream, keeping adapter code small and avoiding multi-process `Process` wrappers.
  - Workspace indices can shift dynamically when empty workspaces close; `WorkspaceModel` must key by stable `workspace.id` rather than `idx`.
  - Transient ordering gaps between `WindowOpenedOrChanged` and `WorkspacesChanged` must be handled gracefully without crashing `TargetModel`.
  - X11 compatibility relies on `xwayland-satellite` (must be tested for startup cost, PSS, and clipboard/focus behavior).
- **Module Size Target:** `modules/home/compositor/niri/` strictly `<= 65,536` uncompressed bytes.

---

## 4. Controlled Validation & Benchmark Protocol (Constitution §38)

Both prototypes will be evaluated using identical controlled inputs: same Nixpkgs revision, Linux kernel, Mesa version, hardware, display resolution and refresh rate, system services, Quickshell version, UI prototype, asset set, and workload (`foot` + browser + Yazi). Upstream Pstack 0.9.176 (including `benchmark-checklist`, §38) is installed across Claude Code, Codex, and Antigravity CLI; live subagent dispatch remains gated by quota eligibility (`docs/engineering/telemetry.md`).

| Metric / Capability | Measurement Method | Acceptance / Comparison Gate |
| --- | --- | --- |
| Full graphical idle RAM | `MemTotal - MemAvailable` (`/proc/meminfo`) after 60s settle | **Decisions `0015`, `0017`, `0018`:** Stretch `<= 256–320 MiB`, target `<= 384 MiB`, hard ceiling `< 512 MiB` |
| Core active desktop RAM | `MemTotal - MemAvailable` with `Command Menu`/HUD + `foot` + `tmux` + `Zsh` + `Neovim` + `Yazi` active | **Decisions `0017`, `0018`:** Stretch `<= 512 MiB`, target `<= 640 MiB`, hard ceiling `< 900 MiB` (strictly MiB-range) |
| Compositor PSS | `/proc/<pid>/smaps_rollup` `Pss` | Stretch `<= 64 MiB`, target `<= 96 MiB`, hard ceiling `<= 128 MiB` |
| Quickshell + IPC helpers PSS | Sum of Quickshell + IPC helper `Pss` | Stretch `<= 80 MiB`, target `<= 128 MiB`, hard ceiling `<= 160 MiB` |
| XWayland / `xwayland-satellite` PSS | Separate `/proc/<pid>/smaps_rollup` `Pss` for X11 compatibility layer | Recorded separately (unused at idle on Niri) |
| Support services PSS | Combined `systemd` user/system desktop services `Pss` | Stretch `<= 80 MiB`, target `<= 128 MiB`, hard ceiling `<= 160 MiB` |
| iGPU & shared DRAM | Separate sysfs/DRM/debugfs reporting (never double-counted) | Recorded separately |
| Idle & active CPU / GPU utilization | Sampled during settled idle and scripted interaction sequence | Recorded with sample counts and ranges |
| Whole-system CPU, per-core, wakeup, GPU, & I/O efficiency | Idle + multi-process active CPU (`mpstat`/`pidstat`), wakeups, GPU, disk/net I/O | **Decision `0018`:** `<= 1%` idle CPU, zero first-party polling, zero unjustified spikes/ballooning |
| Cold startup & key-to-visible latency | Timestamps from session start & `Super+Space` keypress to frame | Recorded across 5 cold runs |
| Frame times & background wakeups | Compositor frame stats + `powertop`/wakeups over 10-min idle | Zero first-party Quickshell idle polling wakeups |
| Long-duration stability | Sustained session soak test tracking PSS/private memory growth | Zero unbounded memory growth |
| Power consumption | Controlled battery discharge / `power_now` run on T14 | Comparable or lower idle/active draw |
| Interaction parity | Equivalent keyboard trace (§6 Command Menu, Lock-On, Shotlock, World Map) | Zero silent capability drops |
| Desktop integration | Multi-monitor, `xdg-desktop-portal` screen share, XWayland, clipboard, lock, suspend/resume | Verified in VM + authorized T14 |
| Maintainability & reproducibility | Adapter complexity, Nix closure (`nix path-info -Sh`), `tools/check_size.py` | Adapter `<= 65,536 B`; clean declarative Nix build |

---

## 5. Gemini (Antigravity) Independent Peer Position on D18

- **Pre-selection rationale:** **Niri** was favored for its single newline-delimited JSON `EventStream` over `$NIRI_SOCKET` (avoiding multiple `mmsg` watch processes), native Overview World Map, custom GLSL shaders, atomic DRM/KMS tear-free presentation, and official `pkgs.niri` Nixpkgs packaging.
- **Strongest case against Niri:** Dynamic workspace reindexing and reliance on `xwayland-satellite` for X11 apps may add complexity or memory overhead compared to MangoWM's native wlroots tag model and flexible per-tag layouts (which include both scrolling and traditional tiling).
- **Decision status (`Decision 0018`, accepted 2026-12-04):** **Approved: `Niri`** (`pkgs.niri`) + Quickshell (`Qt6/QML`) under the **Non-Negotiable 4-Pillar Gate** (exact KH fidelity, full 12-mechanic interactivity, tear-free/lag-free presentation, and strict MiB idle/active RAM). The owner retired MangoWM on 2026-12-05. The comparative findings remain available as historical evidence.
