# MangoWM vs Niri Comparative Specification

- **Status:** Working comparative specification for Milestone 6 / Decision D18 (awaiting equivalent prototypes, VM/T14 benchmarks, and owner approval).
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
- **Bounded action methods:**
  - `focusWindow(generation, windowId)` -> rejects if `!ready || generation !== connectionGeneration`.
  - `moveWindowToWorkspace(generation, windowId, workspaceId)` -> rejects stale generation.
  - `closeWindow(generation, windowId)` -> rejects stale generation.
  - `switchWorkspace(generation, workspaceId)` -> switches active workspace/tag.
- **Invariant:** No polling loops. All state updates arrive from event-driven IPC streams; actions return asynchronously or confirm via subsequent state events.

---

## 2. Candidate A: MangoWM (`MangoWC` / `mangowm`)

- **Architecture & Layout Model:** C/wlroots-based compositor supporting per-tag layouts (including scrolling, tile, scroller, monocle, deck, grid, floating) and bitmask tag membership (`1..9`).
- **Verified IPC Mechanism (`7489df10`):**
  - Separate `mmsg` watch subscriptions via Quickshell `Process`: `mmsg -w` / `watch all-clients`, `watch focusing-client`, `watch all-tags`.
  - Explicit window targeting via `mmsg dispatch focusid client,<id>` (`focus_by_id` in `src/dispatch/bind.c`).
- **Adapter Engineering & Risks:**
  - Must maintain separate readiness flags (`clientsReady && focusReady && tagsReady`) before setting `ready = true`, tolerating arbitrary arrival order.
  - Multi-tag windows (a client visible on > 1 tag simultaneously) require mapping to a canonical primary `workspaceId` or array membership in `WorkspaceModel` without duplicating window IDs in `TargetModel`.
  - Multiple `mmsg` watch child processes must have their combined PSS measured alongside the compositor and Quickshell.
- **Module Size Target:** `modules/desktop/adapters/mangowm/` strictly `<= 65,536` uncompressed bytes.

---

## 3. Candidate B: Niri

- **Architecture & Layout Model:** Rust/Smithay scrollable-tiling Wayland compositor with infinite horizontal strip per monitor, dynamic workspaces, and built-in overview/animation model.
- **Verified IPC Mechanism (`81367d1c`):**
  - Single newline-delimited JSON `EventStream` over `$NIRI_SOCKET` via Quickshell `Socket`, plus short-lived request socket for actions (`Action::FocusWindow`, `Action::FocusWorkspace`, etc.).
- **Adapter Engineering & Risks:**
  - `EventStream` delivers initial state and incremental upserts/removals in one stream, keeping adapter code small and avoiding multi-process `Process` wrappers.
  - Workspace indices can shift dynamically when empty workspaces close; `WorkspaceModel` must key by stable `workspace.id` rather than `idx`.
  - Transient ordering gaps between `WindowOpenedOrChanged` and `WorkspacesChanged` must be handled gracefully without crashing `TargetModel`.
  - X11 compatibility relies on `xwayland-satellite` (must be tested for startup cost, PSS, and clipboard/focus behavior).
- **Module Size Target:** `modules/desktop/adapters/niri/` strictly `<= 65,536` uncompressed bytes.

---

## 4. Controlled Validation & Benchmark Protocol (Constitution §38)

Both prototypes will be evaluated on identical pinned inputs (same Nixpkgs revision, Linux kernel, Mesa, Quickshell revision, visual profile, `foot` + browser + Yazi workload, and 1920x1080 / native T14 panel):

| Metric / Capability | Measurement Method | Acceptance / Comparison Gate |
| --- | --- | --- |
| Full graphical idle RAM | `MemTotal - MemAvailable` (`/proc/meminfo`) after 60s settle | Target `~1.5 GiB`, acceptance ceiling `<= 2.0 GiB` |
| Compositor PSS | `/proc/<pid>/smaps_rollup` `Pss` | Target ceiling `<= 256 MiB` |
| Quickshell + IPC helpers PSS | Sum of Quickshell + `mmsg`/`xwayland-satellite` `Pss` | Target ceiling `<= 256 MiB` |
| Support services PSS | Combined `systemd` user/system desktop services `Pss` | Target ceiling `<= 256 MiB` |
| iGPU & shared DRAM | Separate sysfs/DRM/debugfs reporting (never double-counted) | Recorded separately |
| Cold startup & key-to-visible latency | Timestamps from session start & `Super+Space` keypress to frame | Recorded across 5 cold runs |
| Frame times & CPU/GPU wakeups | Compositor frame stats + `powertop`/wakeups over 10-min idle | Zero idle polling wakeups |
| Interaction parity | Equivalent keyboard trace (§6 Command Menu, Lock-On, Shotlock, World Map) | Zero silent capability drops |
| Desktop integration | Multi-monitor, `xdg-desktop-portal` screen share, XWayland, clipboard, lock, suspend/resume | Verified in VM + authorized T14 |
| Adapter & Nix closure size | `tools/check_size.py` + `nix path-info -Sh` | Adapter `<= 65,536 B`; closure delta recorded |

---

## 5. Gemini (Antigravity) Independent Peer Position on D18

- **Preliminary leaning (subject to prototype & benchmark evidence):** **Niri** is the preferred first prototype candidate for its single newline-delimited JSON `EventStream` over a Unix socket (avoiding multiple `mmsg` watch processes) and scrollable-tiling spatial model that naturally complements Kingdom Hearts World Map traversal and Lock-On targeting.
- **Strongest case against Niri:** Dynamic workspace reindexing and reliance on `xwayland-satellite` for X11 apps may add complexity or memory overhead compared to MangoWM's native wlroots tag model and flexible per-tag layouts (which include both scrolling and traditional tiling).
- **Decision status:** **OPEN.** Neither compositor is selected until equivalent prototypes are built, VM/T14 benchmarks are recorded, independent peer verdicts are logged, and the owner approves D18.
