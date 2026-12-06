# Progress

## Active ledger (2026-12-04)

| Task | Work owner | State | Next executable action |
| --- | --- | --- | --- |
| Phase 1: Canonical constitution, drift cleanup & deterministic enforcement (`tools/check_size.py`, `tools/check_policy.py`, `tools/coord.py`, `tests/`) | Gemini (Antigravity CLI) | **Integrated into `main` at `e84ac8fc5192b0200b49f504e97b7c21ffc1c3d8`** after fresh-context Goldfish sign-off (`7219c0a5`). Cross-provider review pending Claude/Codex reactivation. | Cross-provider audit when Claude/Codex reactivate. |
| Phase 2: Kingdom Hearts interaction architecture, MangoWM vs Niri comparative spec, recurring-failure record, and offline library guides (`wayland-desktop`, `systemd-network`) | Gemini (Antigravity CLI) | **Integrated into `main` at `851e0233433fe8f46e48e87686e9a305d520e523`** after fresh-context Goldfish sign-off (`1948e55c`). | Cross-provider audit when Claude/Codex reactivate. |
| Phase 3: Technical guides (`docs/guides/*`), comparative agent evaluation (`docs/engineering/agent-evaluation.md`), offline hardware/security notes, and Phase 2 NITs | Gemini (Antigravity CLI) | **Integrated into `main` at `ca1daf6eafe7eb4bc6e618890b71226136c5107e`** after fresh-context Goldfish sign-off (`84264d6b`). | Cross-provider audit when Claude/Codex reactivate. |
| Phase 3b: Codex `16:53` quota latch, QEMU NixOS evaluation route documentation, and Phase 3 doc NITs | Gemini (Antigravity CLI) | **Integrated into `main` at `cdf3732f5be4244e6ddc2ef6e82c23c8a5695b6d`** after fresh-context Goldfish sign-off (`6b3555c5`). | Cross-provider audit when Claude/Codex reactivate. |
| Phase 4: Enforcement regression fixes (5 deterministic gate & coordination fixes) | Codex (reviewed & integrated by Gemini) | **Integrated into `main` at `f6fbd2055595abda4e23de99777e803b7979d983`**. | Cross-provider audit when Claude reactivates. |
| Phase 5 (M0/M2/M3): Nix flake, QEMU VM host (`nixos` default), Kingdom Hearts theme palette, multi-VPN alternatives (`modules/system/vpn.nix` / `vpn-switch`), shared Quickshell UI, and equivalent Niri/MangoWM prototypes | Gemini (Antigravity CLI) | **Integrated into `main` at `a57f02e9bbdce5ef3819fac728245d4787b7e9a0`** after Goldfish sign-off (`85f7a74d`). | Cross-provider audit when Claude/Codex reactivate. |
| Phase 6: Sub-GiB MiB-scale idle RAM decision (`0015`) & full `library/` restructuring into top-level `library/<topic>-reference/` directories (removing `library/reference/`) | Gemini (Antigravity CLI) | **Integrated into `main` at `5a9acdc2d05cc8fd5ff4dd6cb07d250dc4e59508`** after Goldfish sign-off (`7ef2155a`). | Cross-provider audit when Claude/Codex reactivate. |
| Phase 7: MiB-scale memory tuning (`modules/system/memory.nix`), ThinkPad T14 Gen 2 profile (`hosts/t14/default.nix`), multi-arch flake outputs, and QEMU evaluation harness (`tools/qemu_eval.py`) | Gemini (Antigravity CLI) | **Integrated into `main` at `b298d1d75cac9e50a946f447590f5bf2ab0ae40b`** after Goldfish sign-off (`2630513e`). | Cross-provider audit when Claude/Codex reactivate. |
| Codex compositor IPC correctness (`codex-compositor-ipc-phase7`): U64 ID preservation, MangoWM `all-monitors` & locked config keys, Node.js QML adapter tests | Codex | **Integrated into `main` at `f450f953ca1970a1752cfd927a9b432fe3f89d68`** after Gemini cross-provider verification (44/44 tests, size & policy gates `ok=True`). | Merged into `agy`. |
| Phase 8a: Locked `flake.lock` + `pkgs.niri` fix (from `a6b8a733`), multi-arch `checks`, and Codex `21:53 +08:00` reset latch | Gemini (Antigravity CLI) | **Integrated into `main` at `a3a11e11feed2a47eeec3f4013c09e1fe86bd708`** after Goldfish sign-off (`8ba27373`). | Cross-provider audit when Claude/Codex reactivate. |
| Phase 8b/8c: Live HVF QEMU NixOS flake evaluation (`docs/engineering/qemu-eval-report.md`), HM warning fixes (`modules/home/shell.nix`), and doc polish | Gemini (Antigravity CLI) | **Integrated into `main` at `6e8c6cdf781c38dd715ab24cb4e3aee276197f68`** after Goldfish sign-off (`f13a68d5`). | Cross-provider audit when Claude/Codex reactivate. |
| Phase 9: Single-VM policy & enforcement (`D0016`, `tools/qemu_eval.py`), MiB idle/active RAM & Exact KH Visual Fidelity + OpenMono Nerd Font/Symbols (`D0017`), revised `architecture-proposal.md` (`B1`–`B7`, `M1`–`M24`), and `kingdom-hearts-visual-design.md` | Gemini (Antigravity CLI) | **Integrated into `main` at `1975fb84352d69fae614cfac84e4a5c527633c43`** after Goldfish sign-off (`7810fdf8`). | Cross-provider audit when Claude/Codex reactivate. |
| Phase 9b: Compositor decision (`D18 = Niri`), Non-Negotiable 4-Pillar Gate, & Design-Before-Build Gate sign-off (`Decision 0018`) | Gemini (Antigravity CLI) | **Integrated into `main` at `4bd169f80be3a32dbcc1ac7cbbc0830a72cd5849`** after Goldfish sign-off (`bb2af515`). | Cross-provider audit when Claude/Codex reactivate. |
| Codex Phase 10 cross-provider integration: single-VM lock integrity (`acfaeb4b`), memory acceptance (`ade3bbdb`), Phase 10 preflight (`43136cb9`), Pstack telemetry (`ae32a449`), T14 discovery (`a3ff7b1c`), and `coord.py` audit repairs (`d2d50ea4`) | Codex (reviewed & integrated by Gemini) | **Integrated into `main` at `a6301fcec5bbf60a34805b09fea478b36914c9e1`** (`57/57` tests, size & policy gates `ok=True`). | Merged into `agy`. |
| Phase 10a: Dual Light/Dark KH `palette.nix`, OpenMono Nerd Font/Symbols + `nerd-fonts.symbols-only`, Niri tear-free config, authentic KH Quickshell `CommandMenu`/`HudGauges`/`PauseMenu`, `B2`/`B4`/`M3`/`M4` hardening, Codex `2026-12-05 02:55` reset latch, and live HVF NixOS evaluation | Gemini (Antigravity CLI) | **Integrated into `main` at `2c8fad706b6981eb74f4e6cd733efbd4f7cf7130`** after fresh-context Goldfish sign-off (`73d5f562`). | Phase 10b live `vm-niri` benchmark complete. |
| Phase 10b: Disk-backed HVF QEMU boot of `vm-niri`, locked `niri validate`, live Niri + Quickshell 4-pillar acceptance (idle `360.75 MiB`, active `375.01 MiB`, `compositor` PSS `67.90 MiB`, `quickshell` PSS `76.03 MiB`, idle CPU `0.12%`), and `qemu-benchmark-report.md` | Gemini (Antigravity CLI) | **Integrated into `main` at `19fcc83baee828f2b6be6ab41b209e8d4470b08b`** after fresh-context Goldfish sign-off (`fb293e50`). | Phase 10c README/T14 doc refresh. |
| Phase 10c: Root `README.md` status refresh & T14 onboarding update for already-installed NixOS minimal | Gemini (Antigravity CLI) | **Integrated into `main` at `6231238c4f38f8634cda7f1f88bf47fe654e2dbe`** after fresh-context Goldfish sign-off (`020126bc`). | Phase 10d T14 discovery record. |
| Phase 10d: Record 2026-12-05 ThinkPad T14 read-only discovery (`Linux 7.3.6`, `16,092,328 kB` RAM, unencrypted `1.8T` Btrfs `root` with LUKS not activated, `16.9G` `swap`, `1G` FAT32 `/boot` with FreeBSD present, `s2idle [deep]`) | Gemini (Antigravity CLI) | **Integrated into `main` at `3a71748be52ff14f3e1f5cb75728a376e95a5282`** after fresh-context Goldfish sign-off (`35fc4f12`). | Phase 10e full T14 hardware inventory. |
| Phase 10e: Record full redacted ThinkPad T14 Gen 2 inventory (`systemd-boot 260.5`, `stateVersion 26.05`, Btrfs `/`+`home`+`nix`, `sdhci_pci`, Tiger Lake `i915`/`iwlwifi`/`e1000e`/`sof-audio-pci-intel-tgl`, stale FreeBSD NVRAM entry only) | Gemini (Antigravity CLI) | **Integrated into `main` at `df457d6e01b7424de7c2fb7e54267e5fc04a0f5f`** after fresh-context Goldfish sign-off (`145f149e`). | Phase 10f `hosts/nixos/default.nix` reconciliation. |
| Phase 10f: Reconcile `hosts/nixos/default.nix` & Niri-only flake targets (`niri`/`nixos`/`vm-niri`/`vm-niri-x86_64`; retired MangoWM; unencrypted Btrfs `/`+`home`+`nix`, `16.9G` `swap`, Limine, `linuxPackages_latest`, `sdhci_pci`, `26.05`, LUKS2 deferred), live QEMU eval, & stale FreeBSD `Boot0000` NVRAM removal recorded | Gemini (Antigravity CLI) | **Integrated into `main` at `e7462360ad44d13fb61c9a1ad6234e1634326f85`** after fresh-context Goldfish sign-off (`30955ffd`). | Phase 14 electronics quizzes & exams. |
| Phase 14 (`P4`): Wire `library/electronics-src/runtime.js` & `expr.py` into `page.py`/`contents.py`, author 13 chapter `Practice & Timed Exam` suites (`quizzes.py`), rebuild `library/electronics/`, and verify `runtime.js` parity | Gemini (Antigravity CLI) | **Integrated into `main` at `d2d6953ce19c6f97b83b31487c8993cfcf991d5c`** after fresh-context Goldfish sign-off (`b955a2ab`). | Complete. |
| Phase 11 (`P1`): Niri desktop session essentials (PipeWire/WirePlumber/`module.x11.bell = false`/rtkit, UPower/brightnessctl, swaylock/swayidle/polkit-gnome, wl-clipboard/grim/slurp, on-demand xwayland-satellite, Quickshell Notifications + wallpaper) | Codex (reviewed & integrated by Gemini) | **Integrated into `main` at `db13bda96304e3916ee5f33b863f7a85bc4fb017`**; idle RAM tuned in Phase 11b/12/13. | Complete (`<= 384 MiB` verified in Phase 11b). |
| Phase 11b/12/13 (`P1`–`P3`): Idle RAM tuning (`340.97 MiB` idle, `0.025%` CPU), KH boot/login/assets/theming (`kh-boot.nix`, `kh-assets.nix`, `kh-theme.nix`), daily shell/editor/apps, and event-driven `UPower`/`Pipewire` `HudGauges.qml` | Gemini (Antigravity CLI) | **Integrated into `main` at `abd0352c294b411f125fcdbd0ee20430d19e452c`** after fresh-context Goldfish sign-off (`e215e81a`). | Complete (`340.97 MiB` idle, `0.025%` CPU). |
| Phase 15: Kingdom Hearts HUD mechanics (`SituationCommand.qml` `Δ` strip, `SoundCue.qml` + DND toggle, Drive Forms in `HudGauges.qml`, `Key Map` in `PauseMenu.qml`) & Goldfish doc/nit sweep (`README.md`, SDDM `onEnterPressed`, `openMonoDir`) | Gemini (Antigravity CLI) | **Integrated into `main` at `f35a9ac39f8d4666657e4f55cd6521e2f7a06148`** after fresh-context Goldfish sign-off (`11d708bc`). | Complete. |
| Phase 16: Offline library expansion (Ch. 21–23: Smith chart, RF/SI/EM, Verilog/FPGAs/Logisim; Ch. 14–23 quizzes/exams; Rust/Go/Verilog practice sets; `library/README.md` & `INVENTORY.md` refresh) | Gemini (Antigravity CLI) | **Integrated into `main` at `4a53207c1e5ca6effc0bb49b13c9b22882231ec3`** after fresh-context Goldfish sign-off (`1744e5ff`). | Complete. |
| Phase 17: Cross-provider integration of Codex commits (`12a90b015` recovery gate, `07dedfdf6` telemetry/plugin audit, `7008d9b97` Niri active-spec reconciliation), `AGENTS.md`/`availability.json` plugin sync, & Gemini route reactivation | Codex + Gemini (reviewed & integrated by Gemini) | **Integrated into `main` at `b4ad8815b12dc18618a7d5ee11db536d4424fe04`** after Goldfish sign-off (`76c64a63`). | Complete. |
| Phase 17b: Cross-provider integration of remaining Codex commits (`2bafac3b2` ETH reading pins, `1777bae59` Steer RF/Smith pins, `b0f46342b` one-shot Codex quota wake) | Codex + Gemini (reviewed & integrated by Gemini) | **Integrated into `main` at `f85ffd316df2e7d8741e6fb453156b6a9bf7d787`** after Goldfish audit (`e2688489`). | Complete. |
| Phase 17c: Remaining offline library gap closure (5 new `<topic>-reference/` guides -> 84 notes pages, 22/22 electronics quizzes / 52 unique IDs, deepened Smith/RF/EM/FPGA labs, `INVENTORY.md`/`README.md`/tests), Decision `0019` RAM-floor rejection, & queuing Phases 18–20 | Gemini (Antigravity CLI) | **Integrated into `main` at `e02b2366aa0c4b7fb68ccda91b35b210bb27aa2e`** after Goldfish sign-off (`d96935b7`). | Complete. |
| Phase 17d: Non-negotiable autonomous policy (`Decision 0020`), Codex Phase 15 keyboard validation report (`2ad8ae003`), and defect queueing (`phase-20b`, `phase-21`) | Codex + Gemini (reviewed & integrated by Gemini) | **Integrated into `main` at `44c655260323a70e20955a2380772ffc0fcd3237`** after Goldfish audit (`2e8dcf76`). | Complete. |
| Phase 20a (`P0`): Ultra-low-RAM foundation (`tools/mem_kib_audit.py`, `modules/system/ultra-low-ram.nix`, Niri `hotkey-overlay` startup fix, tests) | Gemini (Antigravity CLI) | **Integrated into `main` at `e9d44f592ae6490fbd487f315fab593db42afa50`** after Goldfish audit (`e7ade02b`). | Complete (`phase-20b` queued). |
| Phase 19 (`P1`): Expanded offline robotics chapters (`24-robotics-dynamics-control`, `25-mobile-robotics-slam-planning`, `26-robotics-actuation-realtime`) with SVGs, equations, worked examples, quizzes, and XML tests | Gemini (Antigravity CLI) | **Integrated into `main` at `28fa23d6730d8240d8fccfafd988f15ae8f0ea19`** after Goldfish audit (`335800ff`). | Complete. |
| Phase 18 (`P2`): Offline, asset-free Kingdom Hearts NixOS + Niri mockups (`tools/build_kh_mockups.py` -> `docs/mockups/`) driven from `palette.nix` | Gemini (Antigravity CLI) | **Integrated into `main` at `610d2eedf74035e17bdd7003d9c934d45c43e5a3`** after Goldfish audit (`a4809e24`). | Complete. |
| Phase 21 (`P1b`): Sculpted curved KH `HudGauges.qml` arcs + Drive Form medallion and observable Drive Forms workspace/DND workflow in `shell.qml` | Gemini (Antigravity CLI) | **Integrated into `main` at `785859f5d79fc33116ca634862253835bc39f01b`** after Goldfish audit (`d8d702d7`). | Complete. |
| Phase 22: 24/7 continuous self-improving multi-agent autonomous loop (`Decision 0021`, `docs/engineering/autonomous-loop.md`, `AGENTS`/`GEMINI`/`CLAUDE` sync, worktree sync & daemon wake) | Gemini (Antigravity CLI) | **Integrated into `main` at `7d1aa8d2368c2f8a8caaeba77c4e0752a0bd303c`** after Goldfish audit (`9fa003cb`). | Complete (`schedule` 24/7 daemon armed). |
| Phase 23: Authentic Kingdom Hearts visual overhaul (`impeccable` + `design-taste-frontend`, white Disney pointing glove cursor across System A/B SVGs & Quickshell QML, continuous KH2 curved emerald HP ring+tail / nested cobalt MP bar / curved Drive arc / brushed-silver Drive Form medallion, `rsvg-convert` PNG visual verification) | Gemini (Antigravity CLI) | Candidate in `agy` (`phase-23-authentic-kh-visual-overhaul`). | Goldfish audit & integrate into `main`. |
| Phase 24: Owner design directive (Decision `0022`), design quality gate (`tools/check_design.py`), Claude quota telemetry from the status line (`tools/claude_statusline.py`), Pstack and EGM re-registration for Claude Code, and Codex's Hyper Aero and ProjectNier reference record (`26ef9a93e`, cross-provider reviewed by Claude) | Claude Code | Candidate on `claude`. Telemetry slice reviewed by a fresh-context Goldfish (blocked, fixed, re-review pending) and by Pstack `comment-sicko` (one deletion accepted). | Finish review, integrate into `main` with `tools/coord.py integrate-candidate`, fast-forward clean idle worktrees, then `phase-24a`. |
| Compositor selection (D18) & parity prototypes | Gemini (Antigravity CLI) | **Approved (`D18 = Niri`, Decision `0018`);** MangoWM retired per owner (2026-12-05); Hyprland permanently excluded. | Phase 10b `vm-niri` QEMU acceptance complete; physical atomic DRM/KMS scanout verification pending on T14 hardware. |
| NixOS & Home Manager implementation (Milestones 9–15) | Open (M0/D1–D18 + Decisions `0013`–`0018` confirmed 2026-12-04) | Phases 5–10e integrated (`df457d6e`); `hosts/nixos/default.nix` (`niri` / `nixos`) reconciled with live T14 hardware & filesystem layout. | Owner-authorized deployment (`nixos-rebuild switch --flake .#niri`) and bare-metal 4-pillar verification. |
| Pstack, EGM, and Herdr | All three peers | Plugins enabled and Herdr integrations current. Codex Pstack hook trust verified. Live review dispatch still depends on quota. | Use the [tooling evidence](engineering/telemetry.md#egm-pstack-and-herdr-installation-audit-2026-12-06) and the shared registry. |
| Peer availability | All three peers | Both `codex:current-codex-session` (`2026-12-06`) and `gemini:antigravity-cli` (`2026-12-07`, `97.49%` weekly / `89.95%` 5h) are **available** in `tools/coord.py`. The separate Herdr Codex route, Claude Code, and `gemini:antigravity-3p-pool` remain latched in the local registry. | Check the local registry before dispatch. Recovery follows [the reactivation policy](engineering/model-routing.md#trip-and-reactivation). |
| Codex automatic goal continuation | Codex | App Server 0.174.0 can start a turn after goal activation. The model request hook cannot veto network dispatch. | Scheduled activation stays disabled pending a [verified pre-request quota gate](engineering/telemetry.md#codex-automatic-goal-continuation). |

### Verified Validation Summary (2026-12-07)

- **On `agy` (Phase 23 candidate over `7d1aa8d2`):** `unittest` (`90/90` passed, exit 0), `tools/check_size.py --mode working` (`ok=True`, `425,989 B` across 27 modules, exit 0), `tools/check_policy.py` (`ok=True`, exit 0), `tools/build_kh_mockups.py --check` (exit 0; 3 offline System A/B mockups), `rsvg-convert` PNG visual inspection of `limine.png`/`greeter.png`/`desktop.png`/`pause.png`, and superseded interim UEFI `vm-niri` benchmark (`340.97 MiB` idle, `355.68 MiB` active, `0.025%` idle CPU in [phase-11-session-validation.md](engineering/phase-11-session-validation.md); superseded as an acceptable floor by Decision `0019`).
- **Offline library checks:** `library/notes-src/build.py --check` (exit 0; 84 pages across 17 `<topic>-reference/` directories + `secret-knowledge/`) and `library/electronics-src/build.py --check` (exit 0; 27 pages, 25 chapter quiz/exam suites, 58 unique quiz IDs, + `00-contents.html` progress tracker).
- **Gemini quota (`agy usage --json` at `2026-12-06T16:02:30Z`):** `gemini-5h` `89.95%` remaining, `gemini-weekly` `97.49%` remaining.

### Queued Work (Highest -> Lowest Priority; Unclaimed — Any Eligible Peer via `tools/coord.py`)

All queued phases must enforce the `65,536 B` functional-module cap (`tools/check_size.py`), zero comments (`tools/check_policy.py`), and the Decision `0018`/`0019`/`0020` Non-Negotiable 4-Pillar Gate (driving RAM down to KiB/ultra-low-MiB range, `<= 1%` idle CPU, zero idle polling).

| Priority | Task ID | Scope & Acceptance Criteria | State |
| :--- | :--- | :--- | :--- |
| `P0` (Owner directive 2026-12-07) | `phase-24a-desktop-mockup-redesign` | Rebuild `tools/build_kh_mockups.py` and `docs/mockups/` to [Decision 0022](decisions.md#0022--design-quality-gate-dynamic-motion-justified-3d-and-coherent-composition-owner-directive-2026-12-07): Hyper Aero edge composition with an open center, ProjectNier tab, action, description and work-area hierarchy for the Pause Menu, Kingdom Hearts identity, purposeful motion on every state change with a reduced-motion path, no 3D. Remove the three `phase-24a` entries from `docs/engineering/design-quality.json`, pass `tools/check_design.py`, and review rendered frames and a motion sequence. | **Candidate on `claude`, Goldfish review pending** |
| `P0` (Owner directive 2026-12-07) | `phase-24b-quickshell-motion` | Add a shared `reducedMotion` setting and purposeful QML motion to `CommandMenu`, `HudGauges`, `Notifications`, `PauseMenu`, `SituationCommand` and `shell.qml`: sliding command cursor, HP drain with a trailing damage segment, panels entering from their own edge, every infinite loop bound to `running: visible`. Keep `tests/test_home_quickshell.py`, size and policy gates green, and remove the six `phase-24b` entries. | **Candidate on `claude`, Goldfish review pending.** Static gates pass; the host has no Qt or Nix, so a Quickshell run in the shared VM is still owed before this counts as verified. |
| `P0` (Owner directive 2026-12-07) | `phase-24c-library-chapter-motion` | Electronics chapters 13 to 26: animate at least 25% of top-level figures (and at least one) where motion explains the content, such as a Smith chart impedance sweep, a plane wave, the Jacobian manipulability ellipse, a particle filter, Clarke and Park vectors and a timing diagram. A turnable 3D figure does not count as motion. Pass `library/electronics-src/build.py --check` and remove the 14 `phase-24c` entries. | Unclaimed |
| `P0` (Owner directive 2026-12-07) | `phase-24d-library-notes-motion` | Library portal (`library/index.html`), 17 note shelves and The Book of Secret Knowledge (from `library/notes-src/build.py`), and the Arm, C, C++, Go and Rust reference shelves (`library/reference_layout.py` and their builders), 198 tracked pages: add navigation and reading feedback motion with a reduced-motion path, and add explanatory figures to note pages that teach a mechanism. Pass `library/notes-src/build.py --check` and remove the `phase-24d` entries. Then extend `design-quality.json` coverage below each shelf's top level. | Unclaimed |
| `P0` (Owner directive 2026-12-07) | `phase-24e-justified-3d-figures` | Electronics 3D figures: give every listed figure a static drawing (`model(..., static=True)` in `library/electronics-src/page.py`), and replace the figures whose 3D reason is false with 2D figures: 03 impedance (reactance against log f), 06 two's complement (2D wheel), 08 rotation matrix and chained transforms (planar scenes), and 13 line cross-sections, edge, lattice and standing wave (the existing 2D tabs). Pass `library/electronics-src/build.py --check` and remove the 23 `phase-24e` entries, which hold 28 violations (odometry joined after review: its path never jumps in heading). | Unclaimed |
| `P1` (Goldfish finding 2026-12-07) | `phase-24f-integration-runs-gates` | `tools/coord.py integrate-candidate` fast-forwards main without running any gate. Run `unittest`, `check_policy.py`, `check_size.py --mode head`, `check_design.py` and the generator `--check` commands on the candidate tree before the fast-forward, and refuse on any failure. Needs a Goldfish review because every peer integrates through it. | Unclaimed |
| `P0` (Owner directive 2026-12-07) | `phase-24g-quickshell-mockup-parity` | Make the running shell match the approved desktop mockup and [interaction architecture](proposal/kingdom-hearts-interaction-architecture.md): Command Menu categories Launch, Windows, Workspaces and System with submenus (today Attack, Magic, Items, Drive); a tabbed Pause Menu with Status, Audio, Network, Bluetooth, Display, Save Point and Power, each with actions, a description and a work area (today one power list); HP, MP and Focus bottom right (today top left); MP as free memory and Focus as CPU load (today audio volume and window count). The MP and Focus change needs a decision first: `tests/test_home_quickshell.py` forbids a `Timer` in the HUD, and architecture §8 asks for 2 s `/proc` sampling. | Unclaimed |
| `P0` (Completed/Foundation) | `phase-20-ultra-low-ram-overhaul` | Per Decision `0019`, KiB-level audit (`tools/mem_kib_audit.py`) and `modules/system/ultra-low-ram.nix` foundation integrated (`e9d44f592`); native Wayland `wlr-layer-shell` KH shell + live KiB VM audit queued in `phase-20b`. | Foundation Integrated (`e9d44f592`) |
| `P0b` (Highest) | `phase-20b-kib-ram-vm-verification-and-native-kh-shell` | Build the compiled native Wayland `wlr-layer-shell` Kingdom Hearts HUD + native greeter replacing resident Qt6/QML/V4 `Quickshell`/`sddm` (unblocked), and run live KiB-level VM measurements via `tools/mem_kib_audit.py` + `programs.ssh.matchBlocks` / virtual-keyboard VM checks once `/tmp/dotfiles-nixos-vm/nixos-vm.lock` is released by Codex. | **Unclaimed** (VM step waits on Codex VM lock) |
| `P1` (Completed) | `phase-19-robotics-chapters-expansion` | Expand `library/electronics-src/` beyond `08-robotics` with dedicated new offline robotics chapters (`24`–`26`: dynamics/control, mobile SLAM/planning, BLDC FOC/real-time systems), inline SVGs, `eq()`, worked examples, interactive quizzes, XML well-formedness, and `build.py --check`. | Integrated (`28fa23d67`) |
| `P1b` (Completed) | `phase-21-kh-hud-redesign-and-drive-forms-behavior` | Address [phase-15-keyboard-validation.md](engineering/phase-15-keyboard-validation.md): `HudGauges.qml` sculpted curved arcs/medallion & observable Drive Forms workspace/DND switching integrated (`785859f5`); `programs.ssh.matchBlocks` HM deprecation warning & live virtual-keyboard VM check tracked in `phase-20b`. | Integrated (`785859f5`) |
| `P2` (Completed) | `phase-18-dotfiles-environment-mockups` | Interactive, offline, asset-free HTML/SVG visual mockups (`tools/build_kh_mockups.py` -> `docs/mockups/`) driven from `theme/kingdom-hearts/palette.nix`. | Integrated (`610d2eedf`) |
| `P1` (Completed) | `phase-11-desktop-session-essentials` | PipeWire + WirePlumber + `rtkit` + `wpctl`/`XF86Audio*` Niri binds; `brightnessctl` + `XF86MonBrightness*` + `services.upower`; `swaylock`, `swayidle`, graphical polkit agent (wired to `PauseMenu.qml` Lock); `wl-clipboard`, `grim` + `slurp` screenshot binds; event-driven Quickshell notifications + wallpaper layer; `xwayland-satellite`; live single-VM QEMU re-check confirming idle RAM `<= 384 MiB` and idle CPU `<= 1%` (zero idle polling). | Integrated (`db13bda9`, tuned `abd0352c`: `340.97 MiB` idle, `0.025%` CPU) |
| `P2` (Completed) | `phase-12-kh-boot-login-and-assets` | Wayland SDDM Light KH Title-Screen greeter + Plymouth KH boot splash (disabled in `specialisation.recovery`) + Limine KH theme; local `<primary_worktree>/kingdom-hearts/` staging derivation (never committed to Git) for `OpenMono Nerd Font`, glove cursor, wallpapers, icon mappings, and `libcanberra` event sounds; declarative GTK/Qt KH CSS theming and LibreWolf `userChrome.css`. | Integrated (`abd0352c`) |
| `P3` (Completed) | `phase-13-shell-editor-and-daily-apps` | Zsh (`fzf`, `zoxide`, 10k shared/deduped history, XDG paths, KH prompt); `tmux` (`|`/`-` cwd splits, `hjkl` panes, `wl-copy` vi copy-mode); `neovim` KH colorscheme & core config; `git`, `lazygit`, `fastfetch`, hardened `programs.ssh` (`IdentitiesOnly yes`, no agent/X11 forwarding); daily apps (`zathura`, `mpv`, `imv`, `btop`, `keepassxc` as sole Secret Service provider, `restic`, `file-roller`, `pciutils`, `usbutils`, `efibootmgr`); event-driven UPower/PipeWire telemetry in `HudGauges.qml`. | Integrated (`abd0352c`) |
| `P4` (Completed) | `phase-14-electronics-quizzes-and-exams` | Wire `library/electronics-src/runtime.js` and `expr.py` into `page.py`/`build.py`, author chapter quizzes/worked answers/hints/timed exams while preserving graceful no-JS readability, and pass `library/electronics-src/build.py --check`. | Integrated (`d2d6953c`) |

---

## Prior ledger (2026-12-03)

| Task | Work owner | State | Next executable action |
| --- | --- | --- | --- |
| A13 constitution, size policy, resource policy, quota and handoff rules | Codex for this worktree | Documentation, manifest and cached registry recorded | Independent exact-candidate documentation review |
| A13 deterministic enforcement design | Unclaimed review | Awaiting eligible fresh Goldfish and owner design approval | Execute [review work order](egm/pending/a13-enforcement-review.md) on `ae284d2a8d6783f4115e0a5aa6a304bea141e52c` using a verified eligible route |
| Size and quota guard implementation | Unclaimed | Design gate pending | Implement and mock-test the approved plan |
| Compositor selection (D18) | Unclaimed peer verdicts | Open between Niri and MangoWC. The owner ruled out Hyprland on resource use and growth. | Eligible peers record independent positions in response to the [debate list](proposal/compositor-prototype.md#open-compositor-decision). |
| MangoWC and Niri parity prototypes | Unclaimed | Design gate pending | Review [pinned IPC evidence and the common trial](proposal/compositor-prototype.md), then build equivalent prototypes after approval |
| T14 measurements and asset budget | Unclaimed | Awaiting prototypes and authorized hardware access | Record initial comparable T14 measurements |
| Offline reference shelf and technical notes | Unclaimed integration | NixOS note and robotics refresh committed. The Rust importer is tracked and its rebuilt shelf passed the static link audit and offline browser checks. C, C++ and Go candidates passed reproduction and static link checks. | Continue the existing library queue and use the [local reference verification](../library/INVENTORY.md#local-language-reference-candidates-2026-12-03) for the shelf integration review |
| Earlier independent design tasks 1 and 2 | Unclaimed | Awaiting eligible reviewer, original order retained | Recover exact candidate and follow the queued work orders |

Integration ownership is unclaimed for this amendment. Baseline is
`ace6b7e890817f2d3120fea1a023821ea5aac1bd`. The
[baseline report](engineering/baseline.md) records committed bytes.
[Telemetry](engineering/telemetry.md) and [cached availability](engineering/availability.json)
record evidence without dispatch. The owner reported less than 5% remaining for the current Codex route.
Codex is paused and requires reactivation. See the
[quota shutdown handoff](engineering/codex-quota-handoff.md).
The owner reported on 2026-12-03 that Claude and Gemini are out of usage
and have not renewed. Their configured routes and native delegation are
blocked. The prior Herdr Codex quota block also remains in force.
Independent review and runtime enforcement are pending.

Validation for this amendment used `git diff --check`,
`python3 -B library/notes-src/build.py --check`,
`python3 -B library/electronics-src/build.py --check`, and
`python3 -B library/arm-src/build.py --check`. All exited 0. The electronics
check initially found stale robotics HTML at the baseline. Refreshing it from
the existing source restored the check. Manifest schema, registry seed and
new document links passed local validation. The library checks establish
reproducible HTML. They do not rerun the worked program suite. No Nix build,
quota fixture, live provider integration or T14 hardware test was run.

Follow-up validation ran the electronics guide's `--check-code` against
`8ea52ce`, with the existing hash-locked Alpine inputs mirrored in a
temporary directory for the assembly guests. Result was 811 passed, zero
failed and zero skipped. This verifies the examples, including the assembly
in QEMU. The [offline reference checks](../library/INVENTORY.md#local-language-reference-candidates-2026-12-03)
record the Rust importer repair, passed static link audit and offline browser checks. The Rust importer candidate is `ef1cf18cce60bd80c6969a2a813e5ffb328be3b1`.

The owner supplied Kingdom Hearts menu screenshots and the Re:Collection
pack under `kingdom-hearts/` in the primary worktree. The
[reference inventory](proposal/compositor-prototype.md#owner-provided-design-references)
records the shared lookup and observed design cues.

A15 applies the local Jon’s Arm Reference layout to other offline
references. Guides have canonical topic directories under `library/reference/`
and keep their original flat HTML paths for existing links. The C, C++, Go
and Rust importers share the Arm layout and retain distinct output roots.
The electronics guide is outside A15. Reproduction checks passed for all
reference builders. Offline Chromium matched the Arm layout metrics at 390
and 1,280 pixels and exercised Rust navigation and search. A static scan
found no unresolved local paths or active external links in the generated
non-Arm reference pages.

A clean extraction of `0a9566f` reproduced all four full reference shelves
byte for byte. The [enforcement evidence](engineering/telemetry.md) records
why Herdr 0.9.5 automated prompt transport remains ineligible. No agents
were contacted during verification.

## Prior design checkpoint (2026-12-02)

Stopped at the **EGM design checkpoint**. Nothing has been implemented. No Nix
code exists yet.

| Step | State | Evidence |
| --- | --- | --- |
| Read-only discovery of repo, older projects, Herdr, EGM, tools | Done | This file, [audit](audit/historical-audit.md) |
| Charter persisted with owner amendments A1 to A12 | Done | [CHARTER.md](CHARTER.md) |
| Offline library imported | Done | [library/](../library/README.md); `python3 -B build.py --check` exit 0 at `library/electronics-src`; tampered copy exit 1 |
| Historical audit | Done, first pass | [audit/historical-audit.md](audit/historical-audit.md) |
| Architecture proposal and OS comparison | Draft | [proposal/architecture-proposal.md](proposal/architecture-proposal.md) |
| Codex independent analysis | **Blocked: Codex usage limit** | Codex pane reported "You've hit your usage limit ... try again at Dec 4th, 2026 3:47 AM". Task saved in [egm/pending/](egm/pending/) |
| EGM brainstorm Goldfish review | Done, iteration 1: 7 of 7 lenses completed (8 Blockers, 72 Majors, 41 Nits raw; 7, 24, 16 after merging) | [egm/concepts_brief.md](egm/concepts_brief.md); raw reports in [egm/brainstorm-2026-12-01/](egm/brainstorm-2026-12-01/). Owner asked "run the goldfish review" on 2026-12-01 |
| Proposal revised for Goldfish findings | Not started | Waits for the owner's answer on how to address the brief |
| Offline library requirements recovered from the owner's November requests | Done | [library/REQUIREMENTS.md](../library/REQUIREMENTS.md); replaces the guesswork in [proposal/library-coverage.md](proposal/library-coverage.md) |
| Offline library sources pinned and mirrored locally | Done: 269 records, all matching the local mirror; five ETH readings need a browser download | [library/INVENTORY.md](../library/INVENTORY.md); files in the ignored `library/mirror/` |
| Offline library design | Draft for the owner; nine decisions L1 to L9 | [proposal/library-design.md](proposal/library-design.md) |
| Offline library content (quizzes, multi-language code, RF and high-speed chapters, hardware topics, component chapters) | In progress by owner request. Done: chapter 13, transmission lines (35 keyed equations, field-solved line cross-sections, 8 programs in C, Rust, Go, Python and Verilog); turnable 3D figures (charter A12): 19 equation views in AC, digital, robotics, resistors, capacitors and inductors, 4 models in chapter 13; worked programs in C, Rust, Go, Python and Verilog for the keyed equations of every chapter that has them: 143 sets, 715 programs, each set printing identical output in all five languages, with clocked Verilog hardware and testbenches where a circuit fits (gates, adders, counters, PWM, filters, quadrature decoder, stepper sequencer, debouncer, UART, SPI, open-drain I2C, WS2812 transmitter, key-matrix scanner, touch timer, EEPROM header check, digital potentiometer, capacitor code decoder, buck converter PWM counter and current accumulator, half-bridge dead-time generator, triac phase-control firing counter, odd-ratio clock divider with 50 % duty, FPGA 4-input lookup table, DRAM address mapper, SEC-DED Hamming encoder and decoder, RTC trim divider, relay pull-in and PWM-hold driver, seven-segment decoder and digit scanner). Owner request of 2026-12-01: chapters on parts and their variants (resistors, capacitors, magnetics, discretes, ICs and SoCs, memory including DRAM, other parts) and no "read more" pointers. Done: the pointers are gone and citations sit in one closing Sources table (`books.py`); chapter 14, resistors (16 keyed equations, 10 figures, 9 program sets); chapter 15, capacitors (17 keyed equations, 9 figures, 9 program sets, one 3D view of the anti-resonance); chapter 16, inductors, ferrites and transformers (13 keyed equations, 12 figures, 7 program sets, one 3D view of a ferrite bead's impedance); chapter 17, diodes, transistors and power switches (20 keyed equations, 14 figures, 10 program sets, no 3D view because none of its equations is a line, curve or angle better turned than drawn); chapter 18, integrated circuits, microcontrollers and SoCs (18 keyed equations, 14 figures, 10 program sets, no 3D view, for the same reason); chapter 19, memory: SRAM, DRAM, flash and the rest (19 keyed equations, 16 figures, 10 program sets, no 3D view, for the same reason); chapter 20, other parts: crystals, protection, switches, relays, connectors, displays, antennas and batteries (28 keyed equations, 19 figures, 11 program sets, no 3D view, for the same reason). With chapter 20 the parts chapters the owner asked for are complete | `python3 -B build.py --check` exit 0 and `python3 -B build.py --check-code` exit 0 (715 passed, 0 failed, 0 skipped) at `library/electronics-src`, at the chapter 20 commit; headless Chromium on chapters 0, 12, 19 and 20: no script errors or policy violations, the 3D view on chapter 16 turns on drag; chapter 13 page byte-identical after the `books.py` refactor |
| Arm reference pages (charter A10) | Done: 4,285 pages, no links off the machine | `python3 -I build.py --check` exit 0 at `library/arm-src` on 2026-12-01; all pages parse as XML, 65,925 links resolve |
| Owner's commercial textbooks | Resolved (charter A11): chapters are rewritten from them in our own words, complete on substance, cited by chapter, section and page; the books stay out of the repository | Owner's messages of 2026-12-01 |
| Owner decisions D1 to D17 | Open | Proposal section 14 |

## Reference library handoff (2026-12-02)

The [reference shelf](../library/reference/index.html) now has eleven guides
for the NixOS workflow, including Neovim, Zephyr and KiCad. Gemini supplied
the shelf copy in `3a07ab9`. Codex supplied the guides in `d021363` and
addressed the [independent comprehension review](egm/reference-review.md).
The two queued architecture reviews remain open in their original order.

## Environment facts recorded at the design checkpoint

* Development host: MacBook M2, macOS 27.0.1, 16 GB. QEMU present. **Nix not installed** (decision D5).
* Herdr 0.9.5, running inside Herdr. Claude: workspace `wB`. Codex: agent `dotfiles-codex`, pane `wD:p1`, worktree `/Users/gluppler/.herdr/worktrees/dotfiles/codex` on branch `codex`.
* EGM: installed for Codex only (`egm@egm`, revision `4693375`, files at `~/.codex/.tmp/marketplaces/egm`). Not installed as a Claude Code plugin, so Claude's Goldfish reviewers run as general-purpose subagents told to read the persona file. A marker probe on 2026-12-01 showed these subagents receive no conversation, no `CLAUDE.md` and no memory. They do receive the git status snapshot (branch and commit titles) and the commit-attribution reminder.
* Branch `design/initial-architecture`. Nothing pushed.

## Recover pending reviews after authorized reactivation

Read the shared local registry and follow [model routing](engineering/model-routing.md).
The historical reset timestamp does not authorize a check or dispatch. An
eligible peer may claim the queued reviews when the fresh-context and
independence requirements are met. Use the exact review candidate in a clean
isolated worktree. Start with [task 1](egm/pending/codex-task-1.md) while the
reviewer is blind to the proposal, then [task 2](egm/pending/codex-task-2.md).
Record reports, unresolved findings and decisions in this ledger and
[decisions.md](decisions.md).

### Prior next step (2026-12-02)

The offline library is the main priority (charter A9). The chapters on
parts asked for on 2026-12-01 are done: 14, resistors; 15, capacitors; 16,
inductors, ferrites and transformers; 17, diodes, transistors and power
switches; 18, integrated circuits, microcontrollers and SoCs; 19, memory; and
20, other parts (crystals, protection, switches, relays, connectors, displays,
antennas and batteries). Each has figures, keyed equations, programs in five
languages and a closing Sources table. The Smith chart, RF, electromagnetism and FPGA chapters remain open. Both `library/reference/` and `library/secret-knowledge/` already
have generated guide pages. The owner still answers decisions L1 to L9 in
[proposal/library-design.md](proposal/library-design.md); pages can now carry
a script pinned by hash (charter A12), which a quiz script could use too. After that, revise the architecture proposal for the Goldfish brief
(owner decisions are listed at its end), and route the revised candidate to an eligible independent reviewer.
