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

Supersedes Entry 0005 on VPN client selection. The owner approved supporting three mutually-exclusive on-demand VPN client alternatives in `modules/system/vpn.nix` (`networking.vpnAlternatives`) and retaining the default `nixos` hostname in `hosts/vm/default.nix`:

- **Primary (WireGuard):** Default tunnel for laptop, server, and NAS connectivity (`wg-quick`, `autostart = false`).
- **Secondary fallback (Tailscale):** Activated on demand when WireGuard is blocked or inconvenient (`tailscaled.wantedBy` forced empty when `autostart = false` to preserve the 1.5 GiB idle memory target and avoid route/DNS conflicts).
- **Tertiary fallback (OpenVPN):** Kept available via `openvpn` + `update-systemd-resolved` (`autoStart = false`, `script-security 2`) as a last-resort fallback.
- **Switching & secrets:** `vpn-switch` stops all active competing VPN units before starting the requested client (escalating via `sudo` when invoked unprivileged); private keys and `.ovpn`/`.conf` files stay out of Git.

## 0015 — Sub-GiB (MiB-scale) idle memory target (accepted by owner, 2026-12-04)

The owner tightened the idle memory target from `1.5 GiB` (`2 GiB` ceiling) to **well below 1 GiB — measured in hundreds of MiB on idle**:

- **Measurement:** Phase 7 QEMU and ThinkPad T14 Gen 2 benchmarks (`D18`) must report full idle `MemTotal - MemAvailable` as well as per-process `Pss`/`Rss` in **MiB** for the compositor (MangoWM vs Niri), Quickshell (`Qt6/QML`), and support services.
- **Service discipline:** Optional daemons (`tailscaled`, `wg-quick`, `openvpn`, etc.) stay stopped at idle and activate on demand.
