# Kingdom Hearts NixOS daily driver: concepts brief

* **Author:** gluppler (synthesis drafted by Claude as Elephant)
* **Date:** 2026-12-01
* **Status:** EGM brainstorm, iteration 1. **Not approved.** The Codex independent review has not run (Codex usage returns 2026-12-04 03:47).
* **Concept reviewed:** commit `2166026` on `design/initial-architecture`: [architecture proposal](../proposal/architecture-proposal.md), [library coverage](../proposal/library-coverage.md), [charter](../CHARTER.md) with amendments A1 to A7, [historical audit](../audit/historical-audit.md), [library README](../../library/README.md).
* **Raw reviewer reports:** [brainstorm-2026-12-01/](brainstorm-2026-12-01/)

## Overview

The concept is one NixOS configuration with Home Manager, kept in a Git flake.
It turns the owner's two laptops (ThinkPad T14 and HP Omen 15) into a Kingdom
Hearts-themed Hyprland desktop, from the boot menu to the terminal. It carries
the offline electronics and hardware-hacking library from freebsd-dotfiles,
whose quizzes, tests and exams are still to be finished. It uses Tailscale for
the VPN and a full browser styled to the theme, and keeps toolchains in
per-project development shells. The user is the owner alone: one person who
wants to practise engineering offline on a system they can rebuild and roll
back without helper scripts.

Seven Goldfish reviewers read the concept with no memory of the conversation.
No lens proposed a different operating system. Every lens that mentioned them
accepted the two-input flake, the absence of a custom installer, and the
interactive Tailscale login.

What did not hold up is mostly what happens around the configuration, not the
configuration itself:

1. The licensed theme files have no lifecycle. Garbage collection deletes them, and the next routine update then fails to build the whole system.
2. The proposal's garbage-collection rule deletes the rollback generations it claims to keep.
3. The practice layer cannot run as the pages are built (their security policy blocks all scripts), and its progress has no stable identity or home.
4. A failure in the themed boot-to-login chain shows artwork or a blank screen, with no tested way around it.
5. The T14 install would wipe the current system and the old password store's keys with nothing captured to go back to.
6. No machine can run the x86_64 builds and VM tests the plan relies on before the first install.
7. The roadmap schedules the daily driver last, which is the pattern the audit found in all three earlier projects.

The raw reports hold 8 Blockers, 72 Majors and 41 Nits. After merging
duplicates this brief lists 7 Blockers, 24 Majors and 16 Nits.

## Review record

| Lens (role) | Persona file | Status | Blocker | Major | Nit | Report |
| --- | --- | --- | --- | --- | --- | --- |
| Skeptical Architect Brainstormer | `design_critic.md` | completed | 1 | 9 | 6 | [skeptical-architect.md](brainstorm-2026-12-01/skeptical-architect.md) |
| Contrarian YAGNI Brainstormer | `zoom_out.md` | completed | 1 | 9 | 9 | [contrarian-yagni.md](brainstorm-2026-12-01/contrarian-yagni.md) |
| Observability Brainstormer | `codebase_details.md` | completed | 2 | 12 | 5 | [observability.md](brainstorm-2026-12-01/observability.md) |
| UX & Ergonomics Brainstormer | `comprehension.md` | completed | 1 | 12 | 7 | [ux-ergonomics.md](brainstorm-2026-12-01/ux-ergonomics.md) |
| Migration & Rollout Brainstormer | `implementation_readiness.md` | completed | 1 | 11 | 5 | [migration-rollout.md](brainstorm-2026-12-01/migration-rollout.md) |
| Maintainability Brainstormer | `structural.md` | completed | 2 | 11 | 4 | [maintainability.md](brainstorm-2026-12-01/maintainability.md) |
| Inventive Catalyst Brainstormer | `inventive_catalyst.md` | completed | 0 | 8 | 5 | [inventive-catalyst.md](brainstorm-2026-12-01/inventive-catalyst.md) |
| **Total (raw)** | | **7 of 7** | **8** | **72** | **41** | |

How the review ran, and its limits:

* EGM is installed for Codex, not as a Claude Code plugin. Each reviewer ran as a general-purpose Claude subagent told to read its persona file from `~/.codex/.tmp/marketplaces/egm/agents/` (EGM revision `4693375`), which the EGM brainstorm skill allows when named subagents are not registered.
* Isolation was checked before the review with a marker probe. The probe subagent saw no conversation, no marker, no `CLAUDE.md` and no memory. It did see the git status snapshot (branch and commit titles) and the commit-attribution reminder. Reviewers that later read `CLAUDE.md` read it from disk as a repository file.
* Dispatch was direct from the Elephant; no synthesizer subagent ran. This synthesis, including which findings count as duplicates and the severity after merging, is the Elephant's judgment. The raw reports are kept so it can be checked; each was saved with light condensing for length, and each file says so.
* All reviewers were read-only and used no network. Nix is not installed on the Mac, so no Nixpkgs or Home Manager option named here has been evaluated. Claims marked *verify* are unverified.
* The Elephant checked these reviewer claims against the files, and each holds: the page security policy at `library/electronics-src/page.py:240` blocks all scripts; `architecture-proposal.md:260` claims age-based collection never removes kept boot generations; `linux-dotfiles/desktop/hyprland.lua:27` binds Super+Shift+Escape to an immediate exit; SDDM's compositor is Hyprland (`stage.py:97-98`); the greeter's only error text is at `Main.qml:136`; the Plymouth theme and greeter sounds use `/usr/share` paths; foot colour 0 is `#202943` on background `#10182b`.
* This Goldfish review does not replace the Codex review the charter requires. The Codex tasks remain in [pending/](pending/).

## Analysis

### Blockers

Merged from the 8 raw Blockers and the Majors that several lenses raised about
the same problem. Severity after merging is the highest any lens gave.

**B1. The licensed theme files have no lifecycle, so a routine update can stop the whole system from building.**
*Raised by all seven lenses (Blocker for Maintainability and UX & Ergonomics).*

* **What is wrong.** The proposal adds the Re:Collection ZIP and the Square Enix artwork with `nix-store --add-fixed` and reads them through `requireFile` (proposal:178, 181-183). Nothing in the running system refers to them, and `--add-fixed` creates no garbage-collection root, so the first collection deletes them. The theme build uses Python with Pillow, FFmpeg and `grub-mkfont`, which stable Nixpkgs updates often; each such update rebuilds the theme and asks for the files again. GRUB, Plymouth, SDDM, the cursor and the fonts all depend on that build, so a missing file stops every update, security fixes included. The files are also needed in every store that builds the theme: each laptop, any builder, the target store under `/mnt` during `nixos-install`, and the QEMU guest for the visual check. They are not in the backup plan (backups skip the store, proposal:233), and no automated test builds the assets-on configuration that real machines run.
* **What the design must do.**
  - Commit one manifest listing every owner-supplied file: name, size, SHA256, source release and the paths expected inside the ZIP. Hashes are not copyrighted content.
  - Keep the files at a fixed location on each machine, outside Git and inside the backup, with a documented GC root (or `system.extraDependencies`) so collection cannot remove the store copies.
  - A per-host switch builds a complete palette-only system, and each machine's first install uses it. When files are missing, the build either lists all of them at once with the exact command and hash for each, or falls back to palette-only with a NixOS warning plus a level-0 check that real hosts carry no such warning.
  - A committed stand-in pack with the same layout (free fonts renamed, silent sounds, solid-colour images), generated from `recollection.json`, so automated builds exercise the assets-on path. Only the artwork itself is checked by eye.
  - A new Re:Collection release is a documented change in one place.
* **Inventive option.** A private local binary cache on the backup disk (`nix copy --to file:///...`) holding the ZIP, the artwork and the fetched documents. Install and recovery then work offline with one stock command. Whether content-addressed paths import without a signing key needs checking.

**B2. The garbage-collection rule deletes rollback targets, and boot entries cannot be traced to commits.**
*Observability (Blocker), Skeptical Architect, Migration & Rollout.*

* **What is wrong.** The proposal keeps 10 boot entries (proposal:229) and says weekly `--delete-older-than 30d` "never removes the kept boot generations" (proposal:260). That is not how it works: the entry limit only limits the menu, and age-based deletion removes every generation older than 30 days except the current one. After a month without a rebuild only one generation is left, which breaks the charter's known-good-generation rule (CHARTER.md:748-750). Collection does not rewrite the boot menu, so the menu can list entries whose system was deleted; choosing one fails at boot. Separately, the menu shows "Configuration N (date, release)" with no commit, so test results recorded by SHA cannot be matched to what is running.
* **What the design must do.** Keep generations by count for the system and Home Manager profiles, and rewrite the boot menu after collection. Check that every boot entry's system still exists. Set `system.configurationRevision` from the flake revision, and put the short SHA (with `-dirty` when relevant) and the active profiles in the generation label or tags. Never activate a dirty tree on a physical machine. Extend the rollback test to "boot an older entry after a collection".

**B3. The practice layer cannot run as the pages are built, and its progress has no stable identity or home.**
*Maintainability (Blocker), Migration & Rollout, Skeptical Architect, Observability, UX & Ergonomics, Inventive Catalyst. Contrarian YAGNI disagrees on the remedy; see "Where the lenses disagree".*

* **What is wrong.**
  - Every page sends `Content-Security-Policy: default-src 'none'; style-src 'unsafe-inline'` (page.py:240), and the builder promises the pages "carry no scripts" (page.py:4). That blocks `runtime.js` and any web font. The pages are designed to work without the script, so the owner would see questions that are never checked, timed or saved, and no error.
  - Progress lives in browser `localStorage` under `guide:` keys with no version (runtime.js:229-243). Keys use page ordinal names and form ids (runtime.js:394-408, 439), so inserting chapters or questions moves progress onto the wrong items. The contents page caps its count with `Math.min` (runtime.js:529), so retired ids inflate it without notice.
  - If pages open from their `/nix/store/<hash>` path, each library rebuild may change the storage key (*verify*). The contents summary needs all `file://` pages to share storage (*verify*). LibreWolf clears site data on close (proposal:163). Storage errors are swallowed (runtime.js:235). "Forget" clears every chapter at once with no confirmation. A running exam is lost on reload. The two laptops never share progress, and the browser profile is not a named backup item.
* **What the design must do, before the first question is written.** Decide whether progress is stored at all (owner decision 6 below). If it is: stable author-assigned ids that are never reused; a schema version key; pages opened from a path that does not change between builds (for example `/run/current-system/sw/share/doc/...`); progress export and import as a JSON file; a visible notice when the script is not running or a write fails; a security policy that allows the guide's own script and fonts, checked by `build.py --check`; and an acceptance test that progress survives a browser restart, a library rebuild and a rollback.

**B4. A failure anywhere in the themed boot-to-login chain cannot be diagnosed, and there is no tested way around it.**
*Observability (Blocker), UX & Ergonomics, Migration & Rollout, Skeptical Architect.*

* **What is wrong.** GRUB, Plymouth (which draws the LUKS passphrase prompt, `kingdom-hearts.script:15-25`) and the SDDM QML greeter all replace text with artwork. The GRUB theme has no countdown or key hints. The greeter's only error is "Sign-in failed. Check your credentials." (`Main.qml:136`), so a session that dies right after login sends the owner back to the greeter in a loop with no message; the greeter also has no power controls. The source runs SDDM inside Hyprland (`stage.py:97-98`), so one Hyprland problem breaks login and desktop together. The Plymouth theme and greeter sounds point at `/usr/share` paths, which do not exist on NixOS. Tests run with the asset layer off and never unlock LUKS, use the real greeter, or lock and unlock the screen. freebsd-dotfiles' first reboot ended at "a blank console with a cursor" because its greeter was tested only against a mock (`freebsd-dotfiles/docs/VALIDATION.md:31-51`).
* **What the design must do.**
  - A theme-free boot path for every generation, for example a `specialisation` with Plymouth off and the stock greeter.
  - A visible menu with a countdown and a reachable "All configurations" entry; Esc in Plymouth switches to text.
  - The greeter runs on SDDM's own compositor, not Hyprland.
  - VM tests that unlock LUKS through Plymouth, log in through the real greeter with stand-in art (a wrong password, then the right one), lock and unlock with hyprlock, and include one deliberately broken session to prove the fallback works.
  - Boot-path changes (kernel, boot loader, theme, NVIDIA) go through `nixos-rebuild boot` and a reboot, not `test`, which never exercises them.
  - A plain-text recovery runbook installed on the system and readable from a TTY: journal commands for the previous boot and the display manager, `systemctl --failed`, where the Hyprland and SDDM logs are, and how to recover from a dead lock screen.

**B5. The T14 install would wipe the current system with nothing captured to go back to.**
*Migration & Rollout (Blocker); the Omen part from Migration & Rollout and Skeptical Architect.*

* **What is wrong.** The roadmap goes from discovery (M8) straight to install (M9). The T14's current OS is recorded inconsistently: freebsd-dotfiles says its installer completed on the T14, and openbsd-dotfiles lists the machine as OpenBSD after a reinstall. The FreeBSD layout uses the whole disk as ZFS on GELI. The old password store's decryption keys live in tcli's own key store, not GnuPG (`freebsd-dotfiles/docs/PASSWORDS.md`), so the entries become unreadable after a wipe unless exported first. The backup target (D13) is still open. On the Omen, the current OS, Windows and BitLocker state, factory EFI partition size, and which GPU drives each display port are unknown.
* **What the design must do.** A capture step before each install:
  - an inventory of personal data (home, the password store and its keys, SSH, GPG and WireGuard keys, browser data, repositories);
  - D13 decided first;
  - a full image of the old disk on external media;
  - a restore proved on another machine (decrypt one password entry, use one SSH key);
  - the tpass-to-KeePassXC move done while the old tools still run;
  - a point-of-no-return step the owner signs off.

  For the Omen, the owner decides wipe or dual-boot before its host file is written, and discovery adds BitLocker, EFI partition size, RAM, disk, and display-port wiring.

**B6. No machine can run the x86_64 builds and VM tests the plan depends on before the first install.**
*Skeptical Architect (Blocker), Migration & Rollout, Contrarian YAGNI, Inventive Catalyst.*

* **What is wrong.** D5 plans aarch64 VM tests on the M2 Mac and x86_64 builds on the T14 from a live USB. NixOS VM tests start QEMU inside a Linux builder. On the M2 that builder has no nested virtualisation (Apple offers it on M3 and later, *verify*), so test VMs would run under software emulation, where a Hyprland session may time out. A live USB keeps its Nix store in RAM and loses it at each reboot. So the T14 and Omen configurations, including NVIDIA, would first build during the destructive install, and the aarch64 VM builds the whole desktop for an architecture no target machine uses.
* **What the design must do.** D5 names one persistent x86_64 Linux host with KVM and an on-disk store before any level 2 or 3 claim: for example the live USB with its store on an external SSD, or a builder install on a spare disk, with the owner's authorisation. Install from a prebuilt closure (`nix copy`, then `nixos-install --system`). Label any result produced under emulation as such. Drop the aarch64 VM host. As a bridge, an aarch64 NixOS VM on the Mac with Rosetta can build x86_64 packages faster than QEMU, but it cannot run x86_64 VM tests, and Apple has said Rosetta will be reduced after macOS 27, the version this Mac runs (*verify for Linux VMs*).

**B7. The roadmap schedules the daily driver last and repeats the pattern that stalled the earlier projects.**
*Contrarian YAGNI (Blocker); supported by Maintainability (library tied to the OS, document weight) and Skeptical Architect (Codex quota and token cost, colliding library tracks).*

* **What is wrong.** The audit found that each earlier project built infrastructure before a usable desktop (audit:25-40). This roadmap puts the first physical install at M9, after the builder, VM harness, asset pack, shells, library packaging and four profiles. Meanwhile two library tracks run in parallel: P1 (practice) and P2 (up to ten new chapters, roughly 5,000 lines of generator code plus a question bank). Every milestone needs a Codex review, Codex is out until 2026-12-04, and no other agent may stand in, so Codex's quota caps how fast the project moves. The charter requires a VM boot and authorisation before a physical install (CHARTER.md:871, 887). It does not require every other milestone to come first.
* **What the design must do.** Build a thin vertical slice first: flake, `vm` and `t14` hosts, a palette-only Hyprland session, and the boot-to-login tests from B4. Do the T14 capture and discovery alongside it, then install. Add the asset pack, browser styling, profiles and the Omen on a working machine, with `build-vm`, `nixos-rebuild test` and generations as the safety net. Take the library tracks off the OS critical path. Set an owner-approved review and token budget, scale review to the size of the change (CHARTER.md:229), and let work queue rather than stop when Codex is unavailable.

### Major findings

Grouped by area. Each entry gives the problem, what the design must do, and
which lenses raised it.

#### Boot, storage and recovery

* **M1. Boot loader, LUKS layout and boot partition size are one decision (D2 with D4).** Kernels and initrds for 10 generations go on the unencrypted EFI partition, with GRUB theme files and Plymouth art in every initrd, plus NVIDIA on the Omen. Factory EFI partitions are often about 260 MB (*verify*). A full partition makes `switch` fail after the new system is already running. GRUB unlocking LUKS2 itself risks a second, unthemed prompt and an unsupported key-derivation function (*verify*). **Must:** decide D2 and D4 together; an EFI partition of at least 1 GiB with `/boot` on it; state the LUKS2 key-derivation setting; scale boot art to panel resolution; measure initrd size per host and set the generation limit from it; check free space on `/boot` before each switch. *Maintainability, Migration, Skeptical, Observability, Inventive, UX.*
* **M2. The themed GRUB menu costs Secure Boot for a screen seen a few seconds per boot.** What the owner sees on each boot is Plymouth (with the passphrase prompt) and the greeter, and neither depends on the boot loader. **Option:** systemd-boot with lanzaboote, the menu hidden unless a key is held, and the KH look carried by Plymouth (on the systemd initrd) and SDDM. Limine might offer a styled menu with Secure Boot on the pinned release (*verify*; less layout control than GRUB). Owner decision under A4, to be presented in these terms. *Contrarian, Inventive.*
* **M3. A frozen session cannot be diagnosed.** The SSH server and Tailscale SSH are off, and a GPU hang leaves only the power button, which loses the end of the journal. **Must:** decide, as a recorded security decision, Magic SysRq (sync, remount read-only, reboot) and/or an opt-in per-host SSH server that listens only on `tailscale0` with keys only; keep the journal persistent (*verify the default*). *Observability.*
* **M4. A rebuild can fail partway and look successful.** `switch-to-configuration` can exit nonzero after the new generation is already the default. Home Manager's activation fails on any unmanaged file in its way (first install, restored home) while the system part succeeds. **Must:** treat any nonzero exit as a failure; check `systemctl --failed`, `systemctl --user --failed` and the Home Manager unit after each activation; set `home-manager.backupFileExtension`; define the restore order and the list of managed paths a restore must skip; a VM test with an already-populated home. *Observability, Migration.*

#### Library and practice

* **M5. The 58 library downloads, and the library itself, are tied to the system build.** One dead or changed URL would stop `nixos-rebuild`, security updates included: 18 entries are not pinned to a commit, several hosts serve files that change, and GitHub archive bytes can change. Personal-use files cannot go to a public cache. A guide edit creates a new system generation and pushes known-good ones off the boot menu, and `build.py --check` at OS level 0 lets an unfinished chapter fail the OS check. **Must:** build the library and the downloads as separate outputs installed through a user profile or on demand, never as part of system activation; a GC root or local mirror on the backup target; GitHub archives by content hash (`fetchzip`); a library index that marks missing documents; a separate check target; measured total size. *Maintainability, Migration, Skeptical, Contrarian, Observability.*
* **M6. The practice scope is larger than the evidence for it, and the started engine is a small language with two interpreters.** `expr.py` (467 lines) parses a subset of Python and `runtime.js` (547 lines) re-implements it operation for operation; nothing uses either yet. Ten new chapters at 360-740 generator lines each is roughly 5,000 lines plus questions, based on the owner saying "im not sure", with "black magic" a guess. P2 also depends on P1's question format. **Options raised:**
  - build the no-script version first (questions in the page, worked answers in `<details>`, numbers computed by chapter Python at build time, exam pages that state their time limit) and add the script only when asked;
  - or generate numeric drills from each named equation (about 135 `eq(` calls exist) so practice grows with the guide;
  - finish one chapter completely before widening;
  - ask the owner which one or two topics they want;
  - add open material by checksum (an open electromagnetics text covering transmission lines and the Smith chart, MIT OpenCourseWare problem sets with solutions, Kuphaldt's question sets; *verify each*), and practice tools from Nixpkgs (KiCad's PCB calculator, ngspice or qucs-s, scikit-rf, sigrok/PulseView, OpenOCD, flashrom, binwalk, can-utils).

  *Contrarian, Inventive, Skeptical, Maintainability.*
* **M7. The library has no single front door and keeps its old look.** Only the electronics guide has a launcher entry. `reference/*.md` is raw Markdown with stale `nostromo-*` and FreeBSD commands. The downloads have no browse-by-title page. A `file://` new-tab page is generally not allowed (*verify*). The guide keeps its monochrome look and the Michroma and Azeret Mono fonts that the audit removes. **Must:** one landing page linking all parts at a stable path, reached from Wofi, a key binding and the start page; Markdown rendered at build time; stale commands fixed or marked. The owner decides whether the guide follows the KH palette; re-theming it regenerates all 13 pages. *UX, Skeptical, Maintainability.*

#### Desktop and daily use

* **M8. The browser decision (D15) is framed only around the theme add-on.** LibreWolf clears every other site's data on close, so the owner is logged out everywhere each time. With fingerprinting resistance it may report UTC and force a light colour scheme (*verify*), and it has historically disabled WebGL. Its 4-week release cycle multiplies `userChrome.css` breakage. Rolling back a generation after a browser update pairs an older browser with a newer profile, which Firefox refuses. Switching browsers after install loses the profile. **Options raised:** Firefox ESR with `userChrome.css` generated from the palette (linux-dotfiles already did it in 12 lines), search set by policy and a library home page, adding the add-on only if the CSS breaks; or two profiles of one browser, strict for the web and a `library` profile with storage kept and network blocked, started by the launcher entry. **Must:** D15 lists each option's daily costs in plain words; one owner-approved list of overrides; the chosen styling proved on the pinned build in the VM before any install; the profile in backups. *Contrarian, UX, Migration, Maintainability, Inventive, Observability, Skeptical.*
* **M9. The credential path from power-on to desktop is undefined.** The number of prompts (LUKS, greeter, vault) is not stated. Two Secret Service providers are proposed (gnome-keyring "or the password manager's own" versus KeePassXC), and only one can own the D-Bus name. Wi-Fi secrets may wait for a user store to unlock. Fingerprint use on the T14 is undecided, and there is no way for the vault to reach both laptops. **Must:** write out the prompt sequence (aim for two at most); name one Secret Service provider and how PAM unlocks it at SDDM and hyprlock; decide fingerprint use per surface; state how the vault reaches both machines. *UX.*
* **M10. There is no key map or session menu.** The source binds only launchers, close, workspaces, mouse and volume. Super+Shift+Escape exits Hyprland at once (`hyprland.lua:27`). There is no lock, log out, suspend, reboot or power-off menu, although the charter requires suspend and authentication controls (CHARTER.md:417-420). The owner's last T14 habits (dwl, oksh, vis, qutebrowser, fuzzel, and the Zsh history path) are not inventoried. **Must:** one key-map table checked against tmux, Neovim and foot, viewable with a key; a themed session menu from a key and from Waybar; confirmation on exit, log out and reboot; an owner-approved key map; the history path and a bookmark import. *UX, Migration.*
* **M11. Every everyday adjustment needs a full system rebuild.** Changing the wallpaper, using an unknown projector, turning effects off on battery or changing a tmux colour all go through `sudo nixos-rebuild`, because Home Manager runs as a NixOS module. GUI tools fail on read-only linked files. **Must:** separate declared defaults from runtime overrides: one writable Hyprland include for monitors, wallpaper and effects; a key that turns effects off; a documented fast loop for frequently edited user files. *UX, Contrarian.*
* **M12. Desktop programs are unsupervised and their logs disappear.** Waybar, dunst, hypridle, hyprlock, hyprpaper, the polkit agent and the applets were started by `exec_cmd` (`hyprland.lua:17-21`), with no restart and no journal. Hyprland's log is held in memory and lost on reboot. A dead hypridle means no lock before suspend, and a dead hyprlock needs a TTY and a `hyprctl` command to recover. **Must:** systemd user units tied to the graphical session with restart on failure (Home Manager services, Hyprland's systemd integration, or UWSM); one launch mechanism; runbook entries; a VM check that no user unit has failed. *Observability, UX.*
* **M13. Health, backups and resource use are invisible.**
  - Waybar shows audio, network, Bluetooth, battery, workspaces and tray. Nothing shows failed services, root and `/boot` free space, temperature, Tailscale state or backup age.
  - Without hibernation, UPower's critical-battery action may power off (*verify*).
  - restic has no schedule, integrity check or restore test.
  - Of the charter section 20 measurements, only shell start-up has a method.

  **Must:** a fixed small set of indicators using built-in modules or one-line commands; dunst alerts for low battery, unit failure and backup failure; explicit UPower thresholds; a restic timer with a failure notice and a regular `restic check`, or a maximum backup age shown on screen; a named command and conditions for each section 20 measurement, recorded per commit, with VM and hardware figures kept apart; a per-profile store-size budget (`min-free`/`max-free`, `kicad-small`). *Observability, Skeptical.*
* **M14. Tailscale and DNS failures are silent.** Node keys expire (about 180 days, *verify*). NetworkManager and tailscaled both want to write `/etc/resolv.conf`. Dropped packets on the untrusted `tailscale0` look like service failures. The predecessor stalled on DNS. WireGuard peers such as the planned homelab must move over, and a reinstall creates a new node. **Must:** systemd-resolved with split DNS, decided now and tested in the VM; Tailscale state shown; a key-expiry policy per host; the owner set as Tailscale operator; a peer cutover list; a decision on whether node state is backed up; runbook commands. *Observability, UX, Skeptical, Migration, Inventive.*
* **M15. Hardware-hacking work will hit prebuilt binaries and unknown USB devices.** Vendor tools, AppImages and downloaded toolchains fail with "No such file or directory" on a file that exists. The proposal names nix-ld, FHS environments and Flatpak but picks none. Only named probes get udev rules, so a new device needs a rebuild, possibly while offline. **Must:** a default route for prebuilt binaries (for example nix-ld with a stated library set); a symptom, cause and fix entry for that error; a one-line procedure to allow a new USB device. *UX.*

#### Build, theme and maintenance

* **M16. The asset build ports a configuration pipeline where NixOS options already exist.** `stage.py` writes `/etc/default/grub`, `/etc/sddm.conf`, plymouthd.conf, fontconfig, GTK settings and `/etc/skel` (`stage.py:92-119`), and includes a hand-written Xcursor encoder and parsed `grub-mkfont` output. **Must:** the asset derivation outputs files only, in a fixed layout; every setting goes through NixOS or Home Manager options (`boot.loader.grub.theme` and `font`, `boot.plymouth.themePackages`, `services.displayManager.sddm.theme`, `home.pointerCursor`, `fonts.packages`, `xcursorgen`; *verify names*); Python only for image and cursor conversion; check whether PipeWire downmixes the multichannel sounds before keeping FFmpeg. *Maintainability, Contrarian.*
* **M17. One palette list does not cover the source's two colour systems, and 18 programs are wired by hand.** Boot and login use a light KH1-menu set (`#f5f5f5`, `#4d5056`, `#181923`, `#ffac40`, `#d2dce2`, `#e9eced`), and the desktop uses extras (`#384462`, `#302338`, `#ffacb1`). None of them is in the listed palette, so editing `palette.nix` would not change GRUB, SDDM or Plymouth. **Must:** semantic role names in `palette.nix`, with format helpers (hex, bare hex, `rgb()`, 0-1 floats); a check that fails on colour literals outside it; proof by evaluating every host with a second palette. **Options for the wiring:** Stylix with a base16 scheme from the palette, for routine targets only (GTK, Qt, tmux, fzf, btop, foot, Neovim), with its boot, browser and Hyprland targets off; or theme the seven programs linux-dotfiles proved plus Waybar and hyprlock first, and leave the rest at defaults until asked. *Maintainability, UX, Contrarian.*
* **M18. LazyVim as planned breaks on NixOS and offline.**
  - It bootstraps with `git clone` and follows the latest commits, and no lock file exists yet to commit.
  - nvim-treesitter compiles 18 parsers with a C compiler the base system will not have.
  - A lock file placed by Home Manager is read-only, so `:Lazy update` fails. Plugins in `~/.local/share` do not roll back.
  - Language servers exist only inside dev shells.
  - The audit marks `plugins/freebsd.lua` for removal, but it holds the Mason-off settings the proposal needs.

  **Must:** treesitter grammars (and ideally lazy.nvim and the plugins) from Nixpkgs with LazyVim's own install turned off, or the compiler only on Neovim's path through `programs.neovim.extraPackages`; a writable lock location and a stated way back into Git; keep the Mason-off settings; a colour scheme generated from the palette (mini.base16) rather than written by hand; "Neovim starts cleanly with no network on a fresh machine" in acceptance. *Maintainability, Migration, Skeptical, Contrarian, UX, Inventive, Observability.*
* **M19. Dev shells are tied to the OS pin and may be missing offline.** Shells in the dotfiles flake change every project's compilers at each release upgrade and do not roll back with the project. Shells entered with plain `nix develop` have no GC root and need the network after a collection. The rule for what goes in a profile versus a shell is unstated: the Wireshark group is in a profile, while Ghidra sits in a shell with no launcher. Group changes need a re-login. **Must:** projects own their lock (templates through `nix flake init -t`), with at most a few generic scratch shells; a per-host list of offline-ready shells kept on disk (GC root or `system.extraDependencies`) and checked with the network off; a "tool, where, how to get it" table; profiles state when a re-login is needed. *Maintainability, Migration, Contrarian, UX, Inventive.*
* **M20. The test plan is both too wide and aimed at the wrong places.** Level 3 lists ten behaviours on x86_64 and aarch64, with effects, assets, hosts and profiles as toggles, while the boot-to-login chain, the lock screen and the assets-on build go untested. **Must:** drop the aarch64 VM; for each host, evaluate the defaults, all effects off, and assets on with the stand-in pack; assert `config.warnings` is empty; a small number of x86_64 VM tests aimed at B4; `build-vm` for visual review and `nixos-rebuild test` on hardware. *Contrarian, Maintainability, Observability, UX, Inventive.*
* **M21. Test and validation evidence has no home.** The charter requires a hardware support matrix, test results and known limitations, with evaluation, build, VM and hardware claims kept apart. Screenshots and logs behind `result/` links are lost at collection. **Must:** one fixed-format record per run (date, SHA, clean or dirty, host or VM, architecture, level, command, exit code, artefact, result) with a cap on prose; a per-host feature matrix showing the SHA each feature was last verified at; discovery output kept with serial numbers and UUIDs removed, because the remote is public. *Observability.*
* **M22. Flake maintenance has traps no runbook covers, and the document set repeats the old weight.**
  - New files are invisible to the flake until `git add`, including the generated `hardware.nix` before `nixos-install --flake`.
  - The host attribute must equal the hostname.
  - Running sudo against a user-owned clone gives Git ownership errors.
  - The update loop is six steps, with no split between routine updates and release upgrades.
  - The charter lists 17 documents, and the repository already holds about 1,600 lines of design text and no Nix.

  **Must:** one runbook page per task (install, update, rollback, add a machine, add assets) with exact commands and the expected result; host directory = flake attribute = hostname; a fixed checkout location; routine and release-upgrade checks kept separate; each guide written when its subject exists; option descriptions in `mkOption` instead of prose; fewer documents. *UX, Maintainability, Contrarian.*
* **M23. Release timing.** 26.05 support ends 2026-12-31 and 26.11 has not been released. Writing modules against 26.05 risks rework around the Hyprland configuration format. **Must:** pin whichever stable release is current when the first Nix file is written (evaluate on `release-26.11` as soon as it exists); a per-release checklist (Home Manager news, renamed options, Hyprland format); a fallback if 26.11 slips; fail checks on deprecation warnings; `stateVersion` set only in host files. *Maintainability, Migration, Skeptical, Contrarian.*
* **M24. Standalone Home Manager is promised but untested, and the `dd.*` options have no bound.** **Must:** either a standalone `homeConfigurations` evaluated by `nix flake check`, with shared options declared in one module that both sides import, or drop the promise (the charter says "where reasonably possible"); `dd.*` options declared in one file, listed and logged; consider a self-explanatory prefix, since `dd` collides with `dd(1)` in searches. *Maintainability, Contrarian, Inventive, UX.*

### Where the lenses disagree

1. **Practice layer: interactive or static first.** Contrarian: build the no-script version the library README already requires, park `runtime.js` and `expr.py`, and store no progress. Five other lenses assume stored progress and ask for stable ids, export and import, and a separate browser profile; Inventive proposes drills generated through `expr.py`. A3 asked for quizzes, tests and exams, and timed exams and answer checking need the script. *Owner decision.* Elephant's reading: the static version comes first either way, and the script follows once B3's security policy, id scheme and storage path are settled.
2. **Theme checks: port them or drop them.** Contrarian: drop the `check-theme.py` and `check-greeter.py` ports, since the visual check is the real acceptance. Observability and Inventive: move the checks into the derivation's check phase with a stand-in pack, because a silent fallback to default fonts or sounds is otherwise invisible. Elephant's reading: keep the checks that catch a silent fallback (fonts resolve, cursor sizes, sound formats), and replace the offscreen PyQt greeter harness with a VM login through the real greeter, since a mock greeter is what failed last time.
3. **Test volume.** Contrarian wants one boot-to-Hyprland test. Observability and UX want LUKS, greeter, lock-screen and broken-session tests. The conflict mostly goes away once the aarch64 host and the toggle matrix are dropped: a handful of x86_64 tests, aimed at the boot-to-login chain.
4. **Boot loader.** The proposal recommends GRUB for the theme (D2). Contrarian and Inventive both recommend systemd-boot with lanzaboote and a hidden menu, with the KH look carried by Plymouth and the greeter. *Owner decision under A4.*
5. **Browser.** Proposal: LibreWolf plus an add-on. Contrarian: Firefox ESR with `userChrome.css` only. Inventive: two profiles. UX: state the daily costs first. *Owner decision (D15).*
6. **New chapters.** Proposal: ten chapters. Contrarian: ask which one or two topics, and download open material for the rest. Skeptical: cap the first batch. *Owner decision (D17).*
7. **Theme wiring.** The proposal rejected Stylix. Contrarian offers it for routine targets only, or else fewer hand-wired targets. *Owner decision.*
8. **Order of work.** Contrarian: install early. Migration: a capture step must come first. Skeptical: a persistent x86_64 builder must exist first. These fit together: builder, thin slice and capture in parallel, then install.

### Contradictions and resolutions (Inventive Catalyst)

| Contradiction | Pattern suggested | Trade-off | Ideal final result |
| --- | --- | --- | --- |
| Licensed files kept out of Git and caches, versus offline install and recovery on any machine | Local binary cache on the backup disk; `system.extraDependencies`; palette-only fallback with a warning | One more private item to back up; larger closures; the fallback needs a check | Every licensed file reaches any machine with one stock Nix command, and collection or a reinstall cannot lose it |
| Themed boot menu versus Secure Boot | KH look moved into Plymouth and the greeter; hidden systemd-boot menu with lanzaboote; check Limine | Plain menu for a few seconds; an extra input and key enrolment | Every boot is both themed and verified |
| Copyrighted files kept out of tests versus testing the theme | Stand-in pack through the real asset build; a VM test through GRUB, LUKS and the greeter | The stand-in can drift; slower tests | A person checks only the artwork |
| Strict browser privacy versus kept progress and local fonts | Two browser profiles; progress export and import | Two profiles to style; a manual export | The web stays private and practice history is never lost |
| Light base system versus offline practice tools | Per-host offline-ready shells kept on disk | Disk space and rebuild time | Every practice tool works unplugged, with no global compiler |
| Familiar LazyVim versus no global compiler and offline use | Grammars and plugins from Nixpkgs; compiler only on Neovim's path | Plugin versions follow Nixpkgs; a list to maintain | LazyVim works on first launch, offline |
| x86_64 checks versus an Apple Silicon Mac | Rosetta-enabled Linux VM as a bridge; the installed T14 as the Omen's builder | No x86_64 VM tests; Rosetta's future after macOS 27 | Each host builds fully before its hardware is touched |
| Large practice scope versus finishing | Drills generated from named equations; one complete chapter first | Generated drills are shallow | Each new equation brings a checked question |

### Nits

1. The browser is named three ways (Firefox in the Wofi entry, `firefox-esr` in the audit, LibreWolf in D15). Use `xdg-open` and default-application settings. *Maintainability, Skeptical, Inventive.*
2. Nothing stops a licensed file from being committed. `linux-dotfiles/desktop/` holds `final-mix-logo.png` (a Square Enix wordmark) next to the text files bound for `theme/kingdom-hearts/`. Copy only text files, commit an asset checksum manifest, and have level 0 reject any tracked file that matches it and any image, audio or font file under `theme/`. This is cheap and guards a hard project rule on a public remote, so do it first. *Skeptical, Contrarian, Inventive.*
3. Carried-over reference notes still mention `nostromo-*` tools and FreeBSD paths. *Maintainability, UX.*
4. Mark `library/electronics/` as generated in `.gitattributes`. *Maintainability.*
5. A rule between profiles and dev shells: profiles carry privileges, services, groups and udev rules; shells carry user tools. *Maintainability.*
6. Hardware settings that serve one host belong in that host's file until a second host needs them. *Contrarian.*
7. One `effects.enable` instead of five switches, with `hyprctl keyword` for finer control at runtime. *Contrarian.*
8. Generate the 36-line Hyprland config as a file from the palette through `xdg.configFile`, which removes the Lua-versus-hyprlang question. *Contrarian.*
9. Mount filesystems by label rather than UUID, or document a regeneration step. *Migration.*
10. Document how to uninstall Nix from the Mac. *Migration.*
11. One decision, default off, for outbound data: Tailscale log upload, browser telemetry, fwupd reports. *Observability.*
12. Event sounds: the terminal bell maps to "Menu Denied" (`recollection.json:28`), so every failed Zsh completion plays it; sounds also play on each click and notification, with no separate mute or do-not-disturb. Make the bell off or visual, put event sounds on their own stream with a key, add do-not-disturb to Waybar, and check `canberra-gtk-play` with the KH sound theme. *UX, Observability.*
13. The decorative KH font is the global UI font, which affects KiCad, Thunar, KeePassXC and file names. Limit it to headings, menus and tabs, with a legible text font and a declared fallback chain. *UX.*
14. Contrast: terminal colour 0 `#202943` on `#10182b` is about 1.2:1, and the themed GRUB menu may cut off generation labels. Add measured contrast checks and a "read a full generation label" acceptance item. *UX.*
15. After each browser version change, check that the theme is still applied and the stylesheet preference is on; add a browser screenshot to the VM test. *Observability.*
16. Document `:checkhealth` and `:Lazy` for diagnosing Neovim. *Observability.*

### Kept as proposed

No lens challenged these: NixOS with Home Manager; two flake inputs with no
flake-parts, Snowfall or sops-nix until a secret exists; no custom installer,
document reader or helper-script layer; Tailscale with interactive login and
no stored key; vulnerable labs only in isolated VMs; the three-layer theme
(palette committed, assets optional, effects switchable); the library as a
plain package with no reader; library pages that work without their script.

## Goals vs. Non-Goals

* **In-Scope Goals:**
  - One flake on NixOS stable with Home Manager as a NixOS module, for the T14, the Omen 15 and a test VM.
  - The Kingdom Hearts design from linux-dotfiles across boot, login, desktop, terminal and browser, with no limits on the theme (A1, A4), built from a committed palette, owner-supplied assets and switchable effects.
  - A full browser styled to match, with a declared search engine (A6, D16).
  - Tailscale for the VPN (A5).
  - The freebsd-dotfiles offline library without its reader (A2), with quizzes, tests and exams (A3), and coverage of RF, signal integrity and the Smith chart to the extent the owner confirms (A7).
  - Per-project dev shells, and opt-in profiles for virtualisation, security research, embedded and electronics work.
  - Rollback, recovery, backups and tests the owner can run without AI help.
* **Out-of-Scope Non-Goals:**
  - A custom installer, package build pipeline, helper-script framework, impermanence, or a home-grown configuration language.
  - The `nostromo-docs` reader and the other `nostromo-*` helpers.
  - WireGuard.
  - Kingdom Hearts assets, personal-use documents or secrets in Git or in a public binary cache.
  - Activating, installing, partitioning or deploying on a physical machine without explicit authorisation.
  - Remote telemetry.
  - An aarch64 target (the aarch64 VM host is proposed for removal; see M20).

## Alternatives Weighed

Rejected by the author in the proposal (the Elephant's draft, not yet approved by the owner):

* **Conventional Linux plus Nix with standalone Home Manager:** the base OS drifts on its own update cycle, and boot and login theming is done by hand outside rollback.
* **Conventional Linux with Ansible or stow:** scripts describe steps rather than results, and it recreates the installer problem the audit found.
* **flake-parts, flake-utils, Snowfall:** an extra layer to learn for a two-host repository.
* **Stylix:** would fight the hand-tuned KH styling and adds an input. (Reopened by Contrarian YAGNI for routine targets only; see M17.)
* **nixvim or nixCats:** would replace the familiar LazyVim setup. (D7 still offers Nix-managed plugins.)
* **Unstable Nixpkgs as a whole:** selective use only, each case documented.
* **xfce4-panel (D1):** an X11-era panel whose package set is being reorganised in 26.11.

Rejected by the owner:

* **The `nostromo-docs` reader (A2):** "you dont need the nostromo-reader just the entire offline docs content".
* **WireGuard (A5):** replaced by Tailscale.
* **The minimal browsers of the earlier projects (A6):** replaced by a full browser.

Raised by reviewers, neither accepted nor rejected yet (see the owner decisions below):

* systemd-boot with lanzaboote and a hidden menu; Limine.
* Firefox ESR with `userChrome.css` only; two browser profiles.
* Static practice pages first with no stored progress; drills generated from equations.
* Open texts downloaded in place of some new chapters.
* A Rosetta-enabled Linux VM on the Mac as an x86_64 package builder.
* A local binary cache on the backup disk for licensed files.
* An early T14 install after a thin vertical slice.

## Key Decisions & Staging for Next Steps

### Already decided by the owner

A1 and A4 (the KH design from linux-dotfiles, without limits), A2 (library
content without the reader), A3 (practice layer with quizzes, tests and exams),
A5 (Tailscale), A6 (a full styled browser; product open), A7 (coverage concern
recorded; scope open). See [decisions.md](../decisions.md) entries 0002, 0003
and 0005 to 0007.

### Changes to carry into the proposal (need the owner's acceptance)

Several lenses agree on each of these, and no lens argued against any:

1. Garbage collection keeps generations by count, and the boot menu is rewritten afterwards; each generation's label shows the commit SHA and profiles (B2).
2. Owner-supplied files: a manifest, a fixed location, a GC root, inclusion in backups, a stand-in pack for tests, a palette-only first install and an emergency switch (B1).
3. An EFI partition of at least 1 GiB with `/boot` on it; D2 and D4 decided together (M1).
4. A theme-free boot path for each generation, the greeter on SDDM's own compositor, a TTY-readable recovery runbook, and VM tests through LUKS, the greeter and the lock screen (B4).
5. A capture step before each install, with D13 decided before the T14 install (B5).
6. A persistent x86_64 build host before any level 2 or 3 claim; the aarch64 VM host dropped (B6, M20).
7. The library and downloads built outside the system; a stable library path; the page security policy fixed before any script work (B3, M5).
8. Home Manager's `backupFileExtension` set; a nonzero activation exit counts as a failure (M4).
9. Desktop programs run as supervised systemd user units (M12).
10. systemd-resolved with split DNS (M14).
11. Treesitter grammars from Nixpkgs; the Mason-off settings kept (M18).
12. A level-0 guard against committing asset files (Nit 2).

### Decisions the owner needs to make

New or changed by this review, in the order they block work:

1. **Order of work (B7):** a thin slice and an early T14 install with the library off the OS critical path, or the roadmap as proposed.
2. **x86_64 build host (D5, B6):** which persistent machine, and authorisation to set it up.
3. **Backup target (D13):** now needed before the T14 install.
4. **Boot loader (D2, M2):** themed GRUB without Secure Boot, or systemd-boot with lanzaboote and the KH look carried by Plymouth and the greeter.
5. **Browser (D15, M8):** LibreWolf, Firefox ESR, or two profiles, decided against the listed daily costs.
6. **Practice layer (B3, M6):** static pages first or interactive from the start; whether progress is stored, and if so how it is exported.
7. **Chapters (D17, M6):** which one or two topics come first, and whether open texts replace some chapters.
8. **Secrets and login (D8, M9):** one Secret Service provider, fingerprint use, and how the vault reaches both laptops.
9. **Theme wiring (M17):** Stylix for routine targets, or fewer hand-wired targets.
10. **Omen (B5):** wipe or dual-boot.
11. **Remote diagnosis (M3):** Magic SysRq, SSH on `tailscale0` only, both or neither.
12. **Review and token budget (B7):** per milestone and per chapter.

D1, D6, D7, D9 to D11, D14 and D16 stay open as written in the proposal. D3
and D12 are affected by M23 and B7.

### Proposed staging (for discussion, not decided)

| Stage | Content | Gate |
| --- | --- | --- |
| S0 | The owner decides how to address this brief; the proposal is revised; Codex runs `codex-task-1` and `codex-task-2` against the revised commit after 2026-12-04 03:47 | Owner, Codex |
| S1 | Nix on the Mac; a persistent x86_64 builder | D5 authorisation |
| S2 | Thin slice: flake with `vm` and `t14`, palette-only Hyprland, boot-to-login VM tests, theme-free boot path, GC policy, revision labels, recovery runbook | Recorded build and VM-test results at a SHA |
| S3 (alongside S2) | T14 capture and read-only discovery | Owner at the machine; restore proved |
| S4 | T14 install, palette-only | Explicit authorisation |
| S5 | On the installed T14: asset pack with stand-in tests, browser, shell and editor, profiles | Review scaled to each change |
| S6 | Omen discovery, capture and install | Explicit authorisation |
| L1 (independent) | Library: security policy, id scheme and progress decision; landing page; one chapter complete | Owner decisions 6 and 7 |
| L2 (independent) | Chosen new topics, starting with the Smith chart if confirmed | D17 |
