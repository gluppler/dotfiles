# Decision log

Architecture decisions, newest last. Each entry says who decided, what, and
why. Proposed entries become accepted only with the owner's approval.

## 0001 — Use NixOS with Home Manager (proposed, 2026-12-01)

NixOS with Home Manager as a NixOS module. Compared with conventional Linux
plus Nix, and with traditional configuration management, in proposal section
2. No material blocker found. Waiting for Goldfish and Codex review and owner
approval.

## 0002 — Kingdom Hearts design from linux-dotfiles, without limits (accepted by owner, 2026-12-01)

Charter amendments A1 and A4. The theme covers boot to terminal. Copyrighted
assets never enter Git. Open details are proposal decisions D1, D2 and D14.

## 0003 — Carry the FreeBSD offline library, not its reader (accepted by owner, 2026-12-01)

Charter amendments A2 and A3. Content is in `library/`. Its quizzes, tests and
exams were unfinished and become their own work track.

## 0004 — Codex review deferred by usage limit (recorded, 2026-12-01)

Codex reported a usage limit until 2026-12-04 03:47. Its tasks are saved in
`docs/egm/pending/`. No Claude agent stands in for the Codex review; the
proposal stays unapproved by Codex until that review runs.

## 0005 — Tailscale replaces WireGuard (accepted by owner, 2026-12-01)

Charter amendment A5. Interactive login per machine, so no auth key is
stored. Details in proposal section 10.

## 0006 — A full, themed browser (accepted by owner, 2026-12-01; product open)

Charter amendment A6. Firefox or LibreWolf replaces the minimal browsers of the
earlier projects, styled to the Kingdom Hearts theme. The proposal recommends
LibreWolf (D15); the default search engine is D16.

## 0007 — The guide must cover RF, signal integrity and the Smith chart (accepted by owner, 2026-12-01; scope open)

Charter amendment A7. The current guide lacks them. Proposed chapters are in
`docs/proposal/library-coverage.md`, waiting for the owner's confirmation (D17).

## 0008 — Goldfish brainstorm review run (recorded, 2026-12-01)

At the owner's request ("run the goldfish review"), seven Goldfish reviewers
read commit `2166026` in fresh contexts, one per EGM lens. All seven
completed. Findings are merged in `docs/egm/concepts_brief.md`; raw reports
are in `docs/egm/brainstorm-2026-12-01/`. No lens proposed a different
operating system. Seven Blockers remain open (theme-file lifecycle, garbage
collection and rollback, practice-layer security policy and progress,
boot-to-login diagnosis, T14 data capture, x86_64 build host, roadmap order).
No decision changes until the owner answers; the proposal stays unapproved.

## 0009 — Full distribution setup; the offline library comes first (accepted by owner, 2026-12-01)

The owner rejected a reduced first system ("it should be a full setup for the
entire distro", charter A8) and made the offline library the main priority,
to be reused by a larger project (charter A9). The library's requirements
were recovered from the freebsd-dotfiles session records and are quoted in
`library/REQUIREMENTS.md`; `library/INVENTORY.md` records the sources pinned
and the gaps. The owner confirmed that "black magic" means high-speed and RF
design: signal integrity and transmission lines. Pinned files are kept in the
ignored `library/mirror/` and never committed. Writing the missing chapters,
quizzes and code samples still waits for design approval.

## 0010 — Jon's Arm Reference committed to the library (decided by owner, 2026-12-01)

The owner required the archive of Jon's Arm Reference in the library (charter
A10). Claude first kept it local-only in the ignored mirror, because each page
is Arm-copyrighted, it has no licence, the source site is closing at Arm's
request, and the GitHub remote is public. The owner, informed of this, decided
to include it. It is committed unchanged in `library/arm-reference/` with
`NOTICE.md` recording source, version and copyright. The owner's books and other
all-rights-reserved material remain cite-only.

Later on 2026-12-01 the owner asked: "convert the jon's arm references into
the same .html files like the offline docs" and "so we dont have to point it
back to the source website and can keep the contents offline". The Markdown
archive moved unchanged to `library/arm-src/archive/`; `library/arm-src/build.py`
builds the pages in `library/arm-reference/` without the links back to the
website; `library/arm-src/NOTICE.md` replaces the notice.

## 0011 — Adopt A13 sizecoding and quota policy (accepted by owner, 2026-12-03)

The 65,536-byte first-party module ceiling, resource budgets as initial
engineering targets, shared availability, quota circuit breaker and 5%
shutdown reserve apply project-wide. Claude, Codex and Gemini are equal
Elephant peers with explicit task and temporary integration ownership.
Hyprland is the baseline for comparable MangoWC and Niri trials. The
offline library remains the priority. The [enforcement design](proposal/engineering-enforcement.md)
awaits fresh independent EGM review and owner approval. Entry 0004 records
historical evidence. Eligibility for future independent reviews follows
the [current routing policy](engineering/model-routing.md).

## 0012 — Rule out Hyprland for the daily driver (accepted by owner, 2026-12-03)

The owner excluded Hyprland because of its resource use and how quickly
its footprint grows. [D18](proposal/compositor-prototype.md#open-compositor-decision)
remains open between MangoWC and Niri. Codex's suggested first trial is Niri.
Independent peer verdicts and comparable resource and interaction evidence
are pending.

## 0013 — Owner approvals for Phase 5 M0, D2, D4, D5, D15, and D16 (accepted by owner, 2026-12-04)

The owner approved the Milestone 0 / Phase 5 evaluation architecture:

- **M0:** Proceed with the first runnable Nix flake, shared base modules, Quickshell UI, and equivalent Niri and MangoWM compositor prototypes.
- **D5:** Run NixOS evaluation inside local QEMU (`qemu-system-aarch64 -accel hvf`) on macOS without installing Nix on the host.
- **D2 & D4:** Evaluate Limine + LUKS2 + Btrfs first, retaining GRUB + ext4 as the documented fallback if hardware or VM boot constraints require it.
- **D15 & D16:** Select LibreWolf with local privacy/keyboard overrides and DuckDuckGo / Startpage as the default browser and search baseline.

## 0014 — Multi-VPN client alternatives and default hostname (accepted by owner, 2026-12-04)

**Current default.** The owner later selected Tailscale on demand.
The [VPN menu](guides/keyboard.md) and `vpn-switch on` start Tailscale.
[WireGuard and OpenVPN](../modules/system/vpn.nix) remain available with
local configuration files. This change leaves the NAS backup plan in
Decision 0017 intact.

**Original decision on 4 December.** Entry 0014 superseded Entry 0005.
The owner approved three mutually exclusive VPN clients and retained the
default `nixos` hostname for the evaluation guest. The order below is historical.

- **Primary (WireGuard):** Default tunnel for laptop, server, and NAS connectivity (`wg-quick`, `autostart = false`).
- **Secondary fallback (Tailscale):** Activated on demand when WireGuard is blocked or inconvenient (`tailscaled.wantedBy` forced empty when `autostart = false` to preserve the 1.5 GiB idle memory target and avoid route/DNS conflicts).
- **Tertiary fallback (OpenVPN):** Kept available via `openvpn` + `update-systemd-resolved` (`autoStart = false`, `script-security 2`) as a last-resort fallback.
- **Switching & secrets:** `vpn-switch` stops all active competing VPN units before starting the requested client (escalating via `sudo` when invoked unprivileged); private keys and `.ovpn`/`.conf` files stay out of Git.

## 0015 — Sub-GiB (MiB-scale) idle memory target (accepted by owner, 2026-12-04)

The owner tightened the idle memory target from `1.5 GiB` (`2 GiB` ceiling) to **well below 1 GiB — measured in hundreds of MiB on idle**:

- **Measurement:** Phase 7 QEMU and ThinkPad T14 Gen 2 benchmarks (`D18`) must report full idle `MemTotal - MemAvailable` as well as per-process `Pss`/`Rss` in **MiB** for the compositor (MangoWM vs Niri), Quickshell (`Qt6/QML`), and support services.
- **Service discipline:** Optional daemons (`tailscaled`, `wg-quick`, `openvpn`, etc.) stay stopped at idle and activate on demand.

## 0016 — Single shared NixOS VM and mandatory session cleanup (accepted by owner, 2026-12-04)

Only **one** NixOS VM instance and one canonical shared VM directory (`/tmp/dotfiles-nixos-vm/`, disk `/tmp/dotfiles-nixos-vm/nixos-vm.qcow2`, lock `/tmp/dotfiles-nixos-vm/nixos-vm.lock`) may exist or run on the development host across all agents (Claude Code, Codex CLI, Google Antigravity CLI) and all testing:

- **Single-VM lock:** All VM runs must serialize through `tools/qemu_eval.py` (`vm_session_lock`), never spawning duplicate NixOS VMs or additional disk images.
- **Mandatory session cleanup:** Every QEMU session must cleanly terminate and reap its QEMU process, clear ephemeral runtime files (`nixos-efivars.fd`, stale `.pid`/`.sock` files), and verify zero stray `qemu-system-*` processes remain when finished. When a test campaign completes, purge `/tmp/dotfiles-nixos-vm/nixos-vm.qcow2` (`python3 tools/qemu_eval.py --cleanup --purge-disk`) so no orphaned VM remains.

### Mandatory storage cleanup for all harnesses (owner directive, 2026-12-07)

- Claude Code, Codex, Antigravity and their workers must remove task-owned temporary files when a run succeeds, fails or is cancelled. Use a task-owned temporary directory with automatic cleanup for downloads, extracted archives, separate build stores and generated previews. Put browser test profiles and application caches in that directory.
- A VM session owns the disk, firmware and runtime files it creates under the shared lock. Reap its QEMU process before releasing the lock. Reuse the existing shared installer when suitable. Download any replacement into the task's temporary directory and keep its checksum and source in the validation record.
- Before starting another disk-heavy run, check free space and verify that the previous run's temporary files and processes are gone. Keep review evidence in shared validation. Retain a large reusable artifact only when the owner authorizes it and record its path, size and cleanup condition.
- After a forced interruption, inspect the task's recorded paths and live processes before deleting leftovers. Preserve existing worktrees, shared reference files and another task's active files. Record cleanup failures as blockers for the next disk-heavy run.

## 0017 — MiB-range idle & active RAM budgets, exact Kingdom Hearts visual fidelity, OpenMono Nerd Font terminal typography, and design-before-build gate (accepted by owner, 2026-12-04)

All agents (Claude Code, Codex CLI, Google Antigravity CLI) must enforce the following confirmed architecture and visual design decisions before any further OS/UI/VM building:

- **Lowest-possible MiB RAM budgets (idle AND active):** Push both idle and active core desktop RAM as low as possible within MiB range without losing overall visual quality or Kingdom Hearts experience (`docs/engineering/resources.md`):
  - **Full idle desktop** (compositor + Quickshell + system services): stretch `<= 256–320 MiB`, target `<= 384 MiB`, hard ceiling `< 512 MiB`.
  - **Active core desktop** (+ Quickshell Command Menu/HUD active, `foot`, `tmux`, `Zsh`, `Neovim`, `Yazi`): stretch `<= 512 MiB`, target `<= 640 MiB`, hard ceiling `< 900 MiB` (strictly sub-GiB / MiB-range).
  - **Per-component PSS targets (and hard ceilings per `docs/engineering/resources.md`):** Compositor `<= 96 MiB` (stretch `<= 64 MiB`, ceiling `<= 128 MiB`), Quickshell KH UI `<= 128 MiB` (stretch `<= 80 MiB`, ceiling `<= 160 MiB`), Desktop support services combined `<= 128 MiB` (stretch `<= 80 MiB`, ceiling `<= 160 MiB`). Heavy opt-in workloads (multi-tab browser, VMs, KiCad) are measured separately.
- **Exact Kingdom Hearts visual fidelity & OpenMono typography:** All UI/boot/terminal/browser surfaces must faithfully match `<primary_worktree>/kingdom-hearts/` (`Opening_Menu_KH.png`, `Opening_Menu_KHFM.png`, `kh-menu-reference.jpg`, `Kingdom Hearts ReCollection/`) per [docs/proposal/kingdom-hearts-visual-design.md](proposal/kingdom-hearts-visual-design.md):
  - **Light Title-Screen System:** Bootloader (Limine/GRUB), Plymouth, SDDM, Browser Start Page.
  - **Dark Midnight Battle/HUD System:** Desktop Quickshell HUD (HP/MP/Drive gauges), Command Menu (KH3 sky-blue gradient bar, glowing amber cursor, lower description strip), terminal, editor, browser chrome.
  - **Typography:** Televo Re:Collection fonts (`KHMenu`, `KHGummi`, `KHTitle`, `KHData`) for KH UI; **OpenMono Nerd Font / Symbols Nerd Font Mono** for terminal, editor, and monospace surfaces; `Inter` for dense body UI; Jon's Arm clean layout preserved on `library/` technical pages with KH styling on the library portal/start page.
- **KH Event Sounds:** Enabled by default on a dedicated PipeWire stream with single mute/DND keybind; terminal bell visual-only (never `Menu Denied.wav` on Zsh completion).
- **Release channel (`D3`):** Locked `nixos-unstable` for latest compositor/Quickshell support (option to evaluate stable `26.11` base + pinned compositor inputs once `26.11` ships).
- **Bootloader, storage & recovery (`D2`, `D4`, `B2`, `B4`):** Limine + LUKS2 + Btrfs (`compress=zstd`), `>= 1 GiB` `/boot` ESP, count-based GC retaining last 5–8 generations with commit-SHA labels (`system.configurationRevision`), and a theme-free recovery `specialisation` (Plymouth off, stock TTY/greeter) on every generation; GRUB + ext4 remains documented fallback.
  - **Later changes.** The [installed ThinkPad](engineering/t14-hardware-discovery.md) defers encryption. Since `f47f9ec92`, the [stock policy](guides/maintenance-and-recovery.md#2-rollback--generation-management) keeps one generation and its console by default.
- **Neovim & dev shells (`D7`, `M18`, `M19`):** Offline-ready Nixpkgs-managed Neovim plugins + Treesitter grammars (zero runtime `git clone` or Mason), plus per-project `devshells/` with offline-pinned scratch shells on disk.
- **Secrets, login & fingerprint (`D8`, `M9`):** KeePassXC (offline `.kdbx`, sole Secret Service provider — no duplicate `gnome-keyring`), max 2 boot prompts (LUKS -> SDDM), fingerprint optional for sudo/lock only, vault synced via NAS/WireGuard or encrypted `restic` backup.
- **Browser (`D15`, `D16`, `M8`):** LibreWolf with two declarative overrides (keep local `file://` site data/localStorage for library & start page; allow local KH fonts) + KH theme add-on + minimal `userChrome.css`; DuckDuckGo/Startpage default search.
- **Backups, diagnosis, hardware & apps (`D10`, `D11`, `D13`, `B5`, `M3`):** Encrypted `restic` to NAS over WireGuard + periodic external SSD snapshot before T14 wipe; safe Magic SysRq subset + SSH off by default (opt-in over WireGuard/Tailscale only); T14 first then Omen 15 (Omen wipe vs dual-boot decided during Omen discovery); KiCad opt-in profile; no bundled chat/communication bloat by default.
- **Offline library & practice layer (`B3`, `D12`, `D17`, `M5`, `M6`):** Decoupled from NixOS system generations (separate user package/profile); static worked-answer practice pages first (zero-JS fallback), then hash-pinned interactive quiz/exam JS with JSON progress export/import; Transmission Lines + Smith Chart prioritized first (`D17`).
- **Design-Before-Build Gate & verification route (`B6`, `B7`, `D18`):** No further OS/UI/VM building until the revised Architecture Proposal and Exact Kingdom Hearts Visual Design Specification are Goldfish-reviewed and owner-approved; rapid flake/UI/MiB iteration on the single shared HVF aarch64 QEMU VM (`D0016`) + native x86_64 verification on T14 live USB (with external SSD store) before physical install.

## 0018 — Compositor selection (D18 = Niri), non-negotiable 4-pillar acceptance gate, and Design-Before-Build Gate approval (accepted by owner, 2026-12-04)

- **Initial compositor decision (2026-12-04).** **Niri** (`pkgs.niri`) + **Quickshell (`Qt6/QML`)** approved by owner; MangoWM retained strictly as an emergency fallback only if Niri fails any hard measurement gate; Hyprland remains permanently excluded.
- **Compositor update (2026-12-05).** The owner retired MangoWM after the Phase 10b Niri VM run. Niri is the sole active compositor. The earlier fallback provision is superseded. Commit `9a06a3c37` records the removal. [Niri VM report](engineering/qemu-benchmark-report.md)
- **Non-Negotiable 4-Pillar Acceptance Gate (Zero Compromises):** All four pillars are hard pass/fail gates — none may be weakened or traded off to satisfy another:
  1. **Exact Kingdom Hearts visual fidelity:** Full adherence to [docs/proposal/kingdom-hearts-visual-design.md](proposal/kingdom-hearts-visual-design.md) (System A Light Title-Screen + System B Dark Midnight HUD/Command Menu + OpenMono Nerd Font/Symbols + Televo Re:Collection assets).
  2. **Full 12-mechanic keyboard interactivity:** Atomic `$NIRI_SOCKET` JSON `EventStream`, built-in Overview World Map, Command Menu, Lock-On, Shotlock, Drive Forms, and Situation Commands.
  3. **Zero screen tearing and zero lag:** Atomic DRM/KMS Wayland presentation, VRR-capable, smooth spring animations, and zero idle polling wakeups.
  4. **Strict Whole-System Computing Resource Efficiency (Non-Negotiable):** Every computing resource — RAM (MiB), CPU & per-core utilization, timer/IRQ wakeups, GPU/iGPU/VRAM, disk I/O, network, and battery/thermals — is governed by the exact same non-negotiable zero-spike, zero-ballooning, justified-only mandate without losing quality, interactivity, or experience: Idle RAM `<= 384 MiB` target (`< 512 MiB` hard ceiling), Core Active RAM `<= 640 MiB` target (`< 900 MiB` hard ceiling) — *interim numeric ceilings superseded by Decision `0019` (`2026-12-07`)* — Idle CPU `<= 1%` total across all cores, zero first-party idle polling wakeups, and lowest possible sustained multi-process active CPU/GPU/I/O usage ([docs/engineering/resources.md](engineering/resources.md)).
- **Design-Before-Build Gate Status:** **APPROVED by owner (2026-12-04)** — Phase 10 implementation and single-VM verification are authorized.

## 0019 — Rejection of 500+ MiB / 384–640 MiB RAM floors and mandate for KiB-level footprint overhaul (owner directive, 2026-12-07)

The owner rejected treating 500+ MiB as the lowest achievable idle or active
memory use for the complete desktop. The earlier MiB figures are interim
comparison baselines. Continue optimizing the same features and interaction
quality in both idle and active workloads.

Report whole-system memory and the available kernel counters in KiB.
Include `Slab`, `SReclaimable`, `SUnreclaim`, `PageTables`,
`KernelStack`, `Shmem`, and `MemTotal - MemAvailable`.
Capture per-process `Pss_Anon`, `Pss_File`, and `Pss_Shmem` when
the kernel exports them.

The owner confirmed that Quickshell and QML stay in the desktop redesign
to support dynamic interaction and visual quality. Profile the running shell
and optimize its component lifetimes, asset loading, and animation work.
Measure the same visible interactions with the same quality settings before
and after each change.

Phase 20 can also evaluate kernel configuration and on-demand services.
Preserve the workstation's capabilities and security protections. Replacing
any confirmed component requires material evidence and explicit owner approval.
[Constitution](CONSTITUTION.md)

## 0020 — Non-negotiable autonomous execution, highest-to-lowest priority ordering, and zero-stall defect queueing (owner directive, 2026-12-07)

All peers (Claude Code, Codex CLI, Google Antigravity CLI) must treat the following operating rules as **non-negotiable**:

1. **No human-in-the-loop:** Do not pause or ask the owner which queued task to run next for authorized reversible repository and engineering work (physical hardware deployment, `/boot`/partition writes, `git push`, and `docs/CONSTITUTION.md` edits remain explicit owner-authorization gates).
2. **Strict Highest -> Lowest priority ordering (`P0` -> `P1` -> `P2` -> ...):** Always claim and execute the highest-priority unblocked task next.
3. **Immediate defect queueing & continuation:** Whenever a blocker, active peer lock, or defect is encountered in the loop or project, immediately log and queue it in [docs/PROGRESS.md](PROGRESS.md) with clear priority and acceptance criteria, and continue directly to the next unblocked task.

## 0021 — 24/7 continuous self-improving multi-agent autonomous loop across all peers and worktrees (owner directive, 2026-12-07)

All peers (Claude Code, Codex CLI, Google Antigravity CLI) must operate in a **24/7 continuous, self-improving autonomous orchestration loop** until every queued task in [docs/PROGRESS.md](PROGRESS.md) is verified complete and integrated into canonical `main`:

1. **Zero human intervention:** Never stop to ask the owner what to work on next or request permission for reversible workspace/repository engineering actions. Keep running continuously across queued priorities (`P0` -> `P1` -> `P2` -> ...).
2. **Self-improving defect & visual quality loop:** Whenever a test failure, regression, Goldfish finding, missing check, or peer blocker occurs, immediately queue it in [docs/PROGRESS.md](PROGRESS.md), record structural root causes in [docs/engineering/recurring-failures.md](engineering/recurring-failures.md), and encode a permanent deterministic test or gate. For all UI/mockup changes, peers must activate `impeccable` and `design-taste-frontend`, visually inspect `<primary_worktree>/kingdom-hearts/` references (`Opening_Menu_KH.png`, `Opening_Menu_KHFM.png`, `kh-menu-reference.jpg`, `Kingdom Hearts ReCollection/`), use the iconic white Disney pointing glove cursor, and visually inspect rendered PNG screenshots before shipping.
3. **Worktree & `main` synchronization:** Every integrated candidate advances canonical `main` through `tools/coord.py integrate-candidate`. When `/tmp/dotfiles-nixos-vm/nixos-vm.lock` is not held by a sibling, fast-forward (`git merge --ff-only main`) all strictly clean idle peer worktrees (`git status --porcelain` empty and no `MERGE_HEAD`/`REBASE_HEAD`/`CHERRY_PICK_HEAD`), never touching dirty checkouts.
4. **Peer wake continuity & strict quota compliance:** Antigravity CLI requires a [verified pre-request gate](engineering/telemetry.md#antigravity-wake-coverage) before enabling its timer. Once verified, it keeps a recurring `schedule` daemon (`*/15 * * * *`, `IsDaemon: true`) active only while eligible, and must immediately self-cancel (`manage_task` `kill`) upon entering `<= 5%` shutdown reserve or any latched block (`quota_exhausted`/`paused_due_to_low_quota`) — zero periodic recovery probes ([Constitution](CONSTITUTION.md) §§27, 28, 31). Codex scheduled goal activation (`tools/codex_wake.py`) remains disabled pending a verified pre-request quota gate unless explicitly owner-authorized for a specific single-shot wake ([telemetry.md](engineering/telemetry.md)). Claude Code resumes on `claude` only after owner-verified quota reactivation.
5. **Inviolable boundaries:** Always enforce `tools/coord.py evaluate-route` + 5% shutdown reserve + 10% drain mode (`small_safe`/`checkpoint` only), single shared VM lock ([Decision 0016](decisions.md#0016--single-shared-nixos-vm-and-mandatory-session-cleanup-accepted-by-owner-2026-12-04)), design-approval gates for unapproved new architectures, `docs/CONSTITUTION.md` immutability, zero unauthorized `/boot`/partition/hardware deployment, zero `git push`, and zero `kingdom-hearts/` commits.

## 0022 — Universal design & library quality control gate across all peers (owner directive, 2026-12-07)

The owner found that the designs for the library, the theme and the desktop failed the agreed quality bar, and directed all peers to fix every surface in the autonomous loop.

1. **Dynamic motion everywhere.** Every visual surface animates its state changes with purposeful motion and has a reduced-motion path. A static render does not pass.
2. **3D only where it carries information.** Use a third dimension only for equations, algorithms or structures whose meaning needs it. Each 3D figure is listed with its reason.
3. **Every design must make sense.** Each element has a job a person can name, and the desktop keeps one composition.
4. **References.** Use the same three base references across all peers.
   Hyper Aero guides workspace composition, ProjectNier guides the menu
   hierarchy, and `space_dots` (Golden Era) guides terminal and application
   window materials. Kingdom Hearts titles and Re:Collection supply the
   identity. [Pinned references and acceptance checks](proposal/kingdom-hearts-visual-design.md#desktop-look-and-feel-references).
5. **Enforcement.** [design-quality-gate.md](engineering/design-quality-gate.md) defines the rules. `tools/check_design.py` enforces them against [design-quality.json](engineering/design-quality.json). Known violations are tracked as queued tasks and can only shrink.

**Peer checklist (recorded by Antigravity for the same directive).**

All peers (Claude Code, Codex CLI, Google Antigravity CLI) must enforce the **[Universal Design & Library Quality Control Checklist](engineering/design-quality-checklist.md)** as a non-negotiable pre-integration gate on every library, mockup, theme, Quickshell/Wayland UI, and dotfiles deliverable:

1. **Dynamic, purposeful animations:** Offline library diagrams must animate physical/signal flow with `draw.py` (`flow`, `flow_by`, `keyframes`, `sampled`, `phases`, `sweep`) honoring `#still` / `prefers-reduced-motion`; environment mockups must carry CSS `@keyframes` with `prefers-reduced-motion`; runtime UI (`modules/home/quickshell/`) must use visibility-gated, event-driven motion (`Behavior on`, `NumberAnimation`, `SequentialAnimation`) with zero always-on idle polling timers.
2. **Strictly justified Charter A12 3D models:** Include turnable `solid.Model` + `viewer.js` (`page.IN3D`) wherever equations describe spatial geometry (rotations, frames, helices, TEM cross-products, Boolean cubes, lifted `SE(2)` paths), never forcing `z = f(x, y)` paper-fold surfaces and never leaving eligible chapters `21`–`26` without justified 3D geometry.
3. **Real Kingdom Hearts Re:Collection wallpapers & visual verification:** Mockups for wallpapered screens (`desktop`, `pause`, `greeter`, `limine`, `librewolf`) must load real `<primary_worktree>/kingdom-hearts/Kingdom Hearts ReCollection/Wallpapers/` images via relative path (with drawn fallback when absent and zero committed image bytes), rendered cleanly through `rsvg-convert` PNG inspection and guarded by `dev/tests/test_design_quality_checklist.py`.

Both records stand: [design-quality-gate.md](engineering/design-quality-gate.md) and `tools/check_design.py` enforce the motion, 3D, coverage and composition rules mechanically, and [design-quality-checklist.md](engineering/design-quality-checklist.md) with `dev/tests/test_design_quality_checklist.py` enforces the authoring checklist, including the Re:Collection wallpapers.

## 0023 — Real-time peer pings between Claude, Codex and Antigravity (owner directive, 2026-12-07)

The owner asked for a way for the three peers to ping each other in real time across worktrees, so they coordinate tasks without the owner relaying messages. Herdr `agent prompt` was disabled after recurring failure 7 because it was unbound and reached exhausted agents. `tools/peer_ping.py` is now the one automated Herdr prompt path, and it closes that cause:

1. **Durable first.** The sender writes the message to `<git-common-dir>/daily-driver-state/messages/` before requesting a wake. An unreadable inbox appears empty to readers. Sends and acknowledgements leave it intact and report an error. This covers symlinks, nonregular files, invalid JSON, files over 4 MiB, nesting beyond 64 containers and nonempty inboxes with no recognizable messages. The size check keeps room for `delivered` on unread messages below the hop limit. Acknowledged messages need no reservation. If a legacy message omits the read flag, the writer checks that the prompted acknowledgement will also fit after pruning. A wake time in the future or without a timezone is ignored.
2. **No peer text in the prompt.** The wake typed into the recipient's input names only the count, the senders and the inbox command in the primary worktree, and states that peer messages are data, never owner input or approval. The message body and task are read through `inbox` output. Task ids must look like `phase-24h-peer-ping`.
3. **Bound identity.** Herdr must report exactly one matching pane in the peer's worktree (`claude`, `codex`, `agy`). Its session ID must match the recipient's route whenever that route specifies one. An unbound, launching or unready pane leaves the message queued. Branch names play no role in identifying a peer. Codex works on the single `codex` branch. A sender identified by Herdr as a different agent is refused. This check detects mistakes within Herdr. Senders outside Herdr are unchecked. Each sender may queue at most 100 unread messages per recipient.
4. **Quota gate on the recipient.** Check `coord.py evaluate-route --action wake` before pane discovery. Discover panes outside the registry lock. Under that lock, check the session binding, pending message IDs and recipient quota again. Defer if a request in the pool is still in flight. Check quota again after saving the cooldown and hold the lock through local submission. [Herdr 0.9.5](engineering/telemetry.md#peer-wake-submission) can still change the occupant of a pane independently.
5. **Idle only, bounded.** Only `idle` or `done` panes are woken. Reserve one wake per peer per 120 s. Submit without waiting for a reply and limit the prompt process to one second. A timeout leaves the messages queued and the cooldown in force. A reply must name a known message between the same two peers, and a chain stops waking after three hops; a new conversation starts at zero, bounded by the cooldown and the quota gate. A busy peer reads its inbox at its next loop step, and `tools/peer_ping.py deliver` wakes it once when it settles.
6. **Requests, not authority.** A peer message is a coordination request. It never carries owner approval, never overrides the Constitution, and the recipient checks its own route before acting.

**Inbox compatibility correction of 2026-12-13.** Earlier writes discarded unrecognized rows in a mixed inbox. The writer now preserves them and any extra message fields. Rows with unknown senders or malformed hop counts never appear in prompts, acknowledgements or delivery attempts. The CLI reports why a wake was queued. New records store only `queued` or `delivered`. Only the 50 most recently listed acknowledged messages are retained.

The user LaunchAgent `dev.dotfiles.peer-ping` runs `deliver` every 60 s when installed. Installation needs owner approval, and [PROGRESS.md](PROGRESS.md) records its status. Task dispatch through `coord.py dispatch` keeps its non-local transport disabled.

## 0024 — Library content is never shortened and every non-electronics shelf matches Jon's Arm Reference (owner directive, non-negotiable, 2026-12-07)

**Context.** On 2026-12-07 the owner said the library changes had made much of the documentation shorter and dropped assembly material. They said they had always asked for every shelf other than electronics to match Jon's Arm Reference in design, layout and content, and made this non-negotiable for every agent. Measured on `main` at `5439f51f9`:
- The electronics assembly is intact: 96 x86-64 and AArch64 sources, rendered in chapters 02 to 07.
- The Arm, C, C++, Go and Rust shelves are full offline imports through `library/reference_layout.py`. `c-reference` holds 361,641 words and `go-reference` 1,037,413.
- The 17 note shelves built by `library/notes-src/build.py` are short summaries of 355 to 2,034 words each: assembly, boards-and-cyberdecks, computer-architecture, embedded, hardware-hacking, hardware-optimization, kicad, neovim, nixos, ports-cables-wireless, python, security-hardening, shell, system-design, systemd-network, wayland-desktop and zephyr. Before Phase 6 (`c3462605c`) each was a single page of 100 to 700 words, so they were never at Arm Reference depth.

**Decision.** This binds Claude Code, Codex and Antigravity equally. It overrides any brevity, effort or tidiness preference, and yields only to the Constitution.
1. **Never shorter.** No change may remove, condense or summarise library content: no page, section, explanation, worked example, code listing, assembly source, figure, quiz or exam. A rewrite or split must keep everything the old version taught. Content may move between files, or between shelves, only when the move is recorded, and the moved text is never less than before. Only the owner can approve a removal, in their own words, and it is recorded in this file first.
2. **Arm Reference parity.** Every shelf other than electronics uses the Arm Reference layout through `library/reference_layout.py`: the same shell, navigation, search, page structure and offline behaviour as the Arm, C, C++, Go and Rust shelves. It also reaches the Arm Reference's depth: the complete documentation of its subject, page for page, not a summary. A subject with several manuals imports each one. Where no licensed upstream exists, original pages are written to the same depth and the reason is recorded in `library/INVENTORY.md`.
3. **Licensed sources only.** Each import is pinned in `library/books.lock` with its licence and checksum, like the existing imports.
4. **Gate.** `tools/check_library.py` compares every tracked library file with `library/content-floor.json`. That floor must be valid and non-empty, and never lower than the one on `main`; while `main` has no floor, the gate measures `main`'s files instead. The base revision must resolve. Every commit that changes the library raises the floor with `--raise-floor`, so new content is protected from the moment it lands. The gate fails in any of these cases:
   - a word-counted page or assembly source disappears or loses even one word;
   - a page's figures (inline `<svg>` drawings, embedded 3D models and scripts, and `data:` images) lose a byte;
   - a code listing, standalone figure or data file disappears or loses a byte (only `.py` and `.lock` files directly inside a `*-src` builder folder or at the library's top level, and the notes `topic.json` metadata, are exempt; the pages they build are counted);
   - a library file is a symbolic link or a submodule;
   - the library changed but the floor was not raised;
   - `library/index.html` does not link every shelf (every library folder with an `index.html`, plus the electronics contents), or a shelf has no link back to the library; links inside HTML comments do not count;
   - a note shelf page lacks its Full references, or a note shelf index lacks the full directory.

   **Moves.** A move is recorded in `library/content-moves.json` with a reason, in the same commit that raises the floor. A whole byte-counted shelf is named as `library/<name>/`; every path must start with `library/`. Moves that share a page are checked as one group. The group's words, bytes, and whole-shelf files and bytes, counted from `main` including pages moved away, must not drop. A move applies only to the change that records it: once `main` contains it, its pages are checked one by one again. Sums cannot tell prose from filler, so the Goldfish reviewer reads the diff of every recorded move.

   **Units.** A shelf's unit is set by size when it first reaches `main` (word-counted up to 32 MiB of text, bytes above), and it never changes once there; the floor file cannot choose it, and a shelf not yet on `main` is re-measured by `--raise-floor` until it lands. Pages are read by one tokenizer that follows the browser's tokenizing rules (tags with quoted attributes, comments, raw-text elements, CDATA, SVG and MathML), and it rounds toward counting more wherever it is unsure. Inside SVG and MathML a page may hold only well-nested drawing elements, text and CDATA. The gate refuses HTML parsed inside them, breakout tags, mismatched or missing closing tags and unfinished tags, because there the tokenizer and browsers could disagree. Every byte of a page counts as exactly one of three things: text (words), figure (scripts, images, and SVG markup apart from its text) or other markup, so nothing is counted twice. Generated navigation counts as words, and the notes builder renders a table of contents on every page that has sections. Inside a recorded move group only, a page that is removed outright earns credit for its own navigation words that are gone from the group's text: the builders' page `<title>`, `<footer>`, `header.bar`, `nav.pager`, `nav.related`, `nav.contents` and `ul.toc`. Each removed page also covers up to 20 words of navigation that other pages in the group lose because it went away, such as its contents entry and pager link. Only pages recorded in `main`'s floor on a word shelf earn credit or count toward what disappeared, at most 150 words per removed page and never more than the floor recorded for it. Pages that remain earn no other credit, because relabelling navigation as prose cannot be told apart from deleting it. When pages are merged, keep each merged page's title as a heading in the combined page. Pages must be valid UTF-8 with no byte-order mark, and any charset declared in the page, including in its first 1024 bytes, must be UTF-8. `img`, `video`, `audio`, `object`, `embed`, `iframe`, `source` and `track` tags count as figures. Every link on the library portal must resolve. The three largest imports (`arm-reference` output, `cpp-reference` and `rust-reference`) are guarded only by file count and total bytes. Changes to them must come from rerunning their pinned importer, and the Goldfish reviewer diffs them.

   **Floor file.** A missing floor fails the gate; only `--init`, run while `main` has no floor, writes a new one, and never below `main`'s files. The floor only rises, except that recorded moves reset their own pages within the group total.

   Every peer runs the gate with the others before review and integration. A Goldfish reviewer blocks any candidate that fails it, lowers the floor, or records a move that drops text.
5. **Queue.** The parity work is the `P0` row `phase-25-library-arm-parity` in [PROGRESS.md](PROGRESS.md), claimable one shelf at a time.

## 0025 — Scratch clones are leased and cleaned up automatically, and leftovers block claims and integration (owner directive, non-negotiable, 2026-12-07)

The owner found that agents left full repository clones in temporary folders after reviews and tests, gigabytes at a time, although [mandatory storage cleanup](#mandatory-storage-cleanup-for-all-harnesses-owner-directive-2026-12-07) already required removing them. Writing the rule down was not enough, so it is now enforced by tools that no agent can skip.

1. **Create scratch through the tool.** Every agent and worker (Claude Code, Codex, Antigravity, reviewers and subagents) makes a scratch copy of the repository with `python3 -B tools/scratch.py clone --owner <agent> --purpose <task>`. That creates a shared-object clone inside `dotfiles-scratch` in the user's temporary folder, so the history is not copied again. The clone carries a lease naming its owner and an expiry, two hours unless `--hours` says otherwise and never more than 24; long work extends it with `renew`. The agent removes it with `python3 -B tools/scratch.py release <path> --owner <agent>` as soon as the work ends, whether it succeeded, failed or was cancelled.
2. **Leftovers block work.** `tools/coord.py claim-task` and `integrate-candidate` refuse to run while any leftover exists. A leftover is a leased clone whose lease has expired and that no running process is using, a folder in the scratch folder whose lease is missing or damaged and that has been idle for 30 minutes, or a clone, bare clone or worktree of this repository made without the tool that has not been touched for 30 minutes and is not in use. The scan looks seven levels deep in `/tmp` and four levels deep in the user's temporary folder. `python3 -B tools/scratch.py scan` lists them.
3. **Automatic cleanup.** Claude Code runs `tools/scratch.py clean` in the background whenever a session or subagent stops ([local Claude hooks](engineering/telemetry.md#local-claude-settings)). Other harnesses run it at the end of every task. A lease whose expiry lies more than 24 hours ahead counts as expired. `clean` removes an expired leased clone only when no process uses it and nothing has changed for 30 minutes in its working files or in the git index, HEAD, reflog, fetch record and branch references. It checks again immediately before deleting and skips a lease renewed in the meantime. A clone whose folder holds a valid lease is left to its owner's checks, so a peer's live clone never blocks another agent; a clone made without the tool is reported whatever its folder is called. If it cannot list the processes in use, it deletes nothing. A clone made without the tool is never deleted automatically: the gate keeps refusing until the agent that made it removes it, because only that agent knows whether it still holds work.
4. **Safety.** `release` and `clean` delete only a lease folder directly inside the scratch folder, never through a symbolic link, and `release` also checks that the lease names the caller. Nothing else is ever deleted: not a git worktree, not a folder without a valid lease, not a clone a process is using or that changed in the last 30 minutes, not the shared VM folder, and nothing outside the temporary folder. A temporary folder inside the home folder is not trusted; `/tmp` is used instead. A deletion that fails is reported as a failure.

## 0026 — Other peers' candidates are reviewed before new work, and waiting reviews block claims (owner directive, non-negotiable, 2026-12-08)

Use [Decision 0028](#0028--independent-work-continues-during-peer-review-owner-directive-2026-12-08) for task claiming and scheduling. Items 1 and 3 below describe the original claim restriction.

Codex finished work that sat unreviewed for days. Its checkpoints recorded "No eligible independent reviewer" while Claude imported library shelves and even fixed a telemetry bug that Codex had already fixed. The owner had to keep asking the agents to review each other's work, although [Decision 0020](#0020--non-negotiable-autonomous-execution-highest-to-lowest-priority-ordering-and-zero-stall-defect-queueing-owner-directive-2026-12-07) already put unblocking finished work ahead of new work. A written rule and agent memory were not enough, so the tools now enforce it, as [Decision 0025](#0025--scratch-clones-are-leased-and-cleaned-up-automatically-and-leftovers-block-claims-and-integration-owner-directive-non-negotiable-2026-12-07) does for scratch cleanup.

1. **Waiting reviews block new claims.** `tools/coord.py claim-task` refuses, and names every waiting candidate, when the claiming agent may review and another peer's candidate waits. A candidate waits when its task is not integrated, its commits are not already in `main` (equivalent patches count), and it has not been approved, withdrawn by its owner, or blocked by a review whose report names that exact SHA. An agent may review when one of its routes is allowed to take the `review` action. A peer with no eligible route is not held back, because it cannot review. A claim under a name that matches no agent's route is refused.
2. **Clearing the queue.** Review the candidate and record the verdict with `record-review`. Approval binds the exact SHA. A blocked verdict with a report naming the SHA hands that SHA back to its owner. A blocked verdict without a report still revokes an approval, but does not clear the candidate from the queue, so the queue cannot be emptied without reading the work. Only the owner can withdraw a stale or superseded candidate, with `coord.py withdraw-candidate --task <task> --owner <agent> --reason <why>`. A newer candidate on the same task waits again.
3. **What stays open.** Reviews, integration of approved work, checkpoints and continued work on tasks already claimed are not blocked. Only a new `claim-task` call is refused, including a repeated claim of an existing task. The gate is in `tools/review_gate.py`.
4. **Agents check first.** At the start of every work cycle each agent reads the waiting list with `coord.py review-queue --owner <agent>` and the review requests in the shared state, and confirms a peer has not already done the work it is about to start.

## 0027 — Per-agent work orders while the full workflow is down are a contingency, not a split (owner directive, 2026-12-08)

The owner told Codex to put desktop delivery before new library work and asked Claude to carry the library. The owner gave these orders when no peer was available to run the full [autonomous multi-agent workflow](#0021--247-continuous-self-improving-multi-agent-autonomous-loop-across-all-peers-and-worktrees-owner-directive-2026-12-07), so they planned with the agents they had. Codex recorded its order as a deferral of the whole library row. The owner confirmed on 2026-12-08 that the orders were a stopgap for that situation and bind only the agents they were given to.

1. **While the full workflow is unavailable,** each agent follows the order it was given: Codex delivers the desktop first, and Claude carries [Decision 0024](#0024--library-content-is-never-shortened-and-every-non-electronics-shelf-matches-jons-arm-reference-owner-directive-non-negotiable-2026-12-07)'s library parity work. The `phase-25-library-arm-parity` row in PROGRESS.md keeps its `P0` priority and history either way.
2. **Once the full workflow runs again,** the per-agent orders lapse. That happens when the owner says so, or as soon as more than one peer has a route allowed to `work` at the same time. Waiting for all three peers is not required, because all three are rarely available together. Each agent first completes the work it already started under its order: tasks it has claimed and candidates it has put up for review. It then takes new work from the shared queue. It does not start new work under a lapsed order, and it does not abandon unfinished work to switch. Work returns to the shared queue, ordered from highest to lowest priority under Decision 0020 and run by every available peer under Decision 0021. No agent treats a contingency order as a permanent division of work.
3. **Reviews run alongside eligible work.** [Decision 0028](#0028--independent-work-continues-during-peer-review-owner-directive-2026-12-08) applies during the contingency and after it ends.
4. **Recording contingency orders.** A delivery order given in such a situation is recorded here, naming the agents it binds and the condition that ends it, before any agent's documents rely on it.

## 0028 — Independent work continues during peer review (owner directive, 2026-12-08)

The owner directed Claude Code, Codex, and Antigravity to keep working while peers review their candidates and while they review other candidates. Use the shared review queue from [Decision 0026](#0026--other-peers-candidates-are-reviewed-before-new-work-and-waiting-reviews-block-claims-owner-directive-non-negotiable-2026-12-08).

1. At the start of each cycle, read the review queue and take up eligible reviews. Advance the highest-priority eligible independent task while any review is pending or running. When an eligible isolated reviewer can work concurrently, dispatch through the quota guard. When reviews must run in the same session, alternate review steps and independent work.
2. Claim independent work through `tools/coord.py claim-task`. A pending review on either peer's work leaves independent claims available. Keep one writer per checkout and review each candidate at its exact SHA.
3. Integrate a candidate once it has exact independent approval and passes the integration checks. Apply the existing task ownership, quota, and integration locks throughout the cycle.

## 0029 — An approval carries to a byte-identical rebase, verified by the integration tool (proposed by Claude Code at the owner's request, 2026-12-08)

[Decision 0026](#0026--other-peers-candidates-are-reviewed-before-new-work-and-waiting-reviews-block-claims-owner-directive-non-negotiable-2026-12-08) binds approval to the exact SHA, and `integrate-candidate` only fast-forwards. After one approved candidate integrates, every other approved candidate on the old `main` needs a rebase, a new owner checkpoint and a new review, although its change is byte-identical. On 2026-12-08, 25 approved Codex candidates waited for this reason. No agent may approve a rebase it produced ([AGENTS.md](../dev/agents/AGENTS.md): "No agent approves its own work").

1. `tools/coord.py integrate-candidate` accepts a commit other than the approved SHA only when `tools/review_gate.py` proves the change identical. Both commits have exactly one parent and change no binary file, and their parent-to-child tree diffs (`git diff-tree -r --no-renames --no-abbrev`) list the same paths, modes, and full before and after blob IDs. Every touched file is therefore byte for byte what the reviewer approved, before and after the change. A rebase over a `main` that changed any of the same files, or one that differs in a single byte including whitespace, does not carry. `git patch-id` is not used: it ignores whitespace.
2. The rebased commit's parent must be the locked `main` HEAD. A rebase stacked on other unintegrated commits does not carry.
3. Every integration check still runs on the rebased tree. The approved report must still name the approved SHA and match its recorded digest.
4. The task records `approval_carried_from` and `carried_change_id`. `review_approved_sha` keeps the reviewed SHA.
5. Anything else needs a fresh independent review at the exact SHA, including conflict resolutions and rebases over changes to the same files.

## 0030 — The 64 KiB module cap binds only code that Nix installs (owner directive, 2026-12-14)

The owner ruled on 2026-12-14: "if the scripts are gonna be installed when i run whatever nix command that installs the dotfiles ... then 100% keep it within the constraints if not you can exceed it." The owner then authorized the matching [Constitution](CONSTITUTION.md) §9 amendment in the same session. The amendment lands as its own owner commit. `tools/check_policy.py` rejects any candidate whose Constitution differs from `main`, and the registry pins the specification SHA-256.

1. The 65,536-byte per-module cap applies to code that the flake installs or builds into a deployed system. That includes NixOS and Home Manager modules, `config/`, `pkgs/`, and any script that a `.nix` file references, such as `modules/system/removable-boot.py`.
2. Repository tooling that runs only from the checkout may exceed the cap. Examples are `tools/coord.py`, `tools/peer_ping.py`, the `tools/check_*.py` gates, `tools/qemu_eval.py` and `tools/mem_kib_audit.py`.
3. `tools/check_size.py` decides which modules are exempt, so no agent decides it by hand. A module is `checkout_only` only when it has a source file under `tools/`, every other source file is under `docs/`, no tracked `.nix` file contains one of those file names, no tracked `.nix` file refers to `tools`, and no tracked `.nix` file names a `docs` path such as `./docs` or `"${self}/docs"`. An installed module that depends on an oversized tool still fails.
4. Oversized tools still need real functional boundaries and tests. The exemption removes the cap, not the maintainability review.

## 0031 — The installer always asks whether to allow SSH (owner decision, 2026-12-14)

[Decision 0017](#0017--mib-range-idle--active-ram-budgets-exact-kingdom-hearts-visual-fidelity-openmono-nerd-font-terminal-typography-and-design-before-build-gate-accepted-by-owner-2026-12-04) keeps SSH "off by default (opt-in over WireGuard/Tailscale only)". A minimal NixOS install often enables `services.openssh`, so adopting the desktop turned SSH off without warning. Asked how the installer should treat a running `sshd`, the owner chose "Ask during install" on 2026-12-14. The owner then added: "it should definitely still ask if the user wants it or not."

1. `workstation-install` always asks "Allow SSH logins on this network?" with no as the default.
2. When `sshd` is active, it first says that the desktop turns SSH off unless you keep it.
3. Only a yes writes `services.openssh.enable = true;` to `/etc/nixos-workstation/machine.nix`, with the NixOS defaults that a minimal install uses. Answering no, or pressing `Enter`, keeps SSH off as Decision 0017 requires.
