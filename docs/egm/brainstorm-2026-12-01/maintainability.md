# Goldfish report: Maintainability Brainstormer

* Persona: `egm-structural` (`agents/structural.md`, EGM revision 4693375)
* Mode: BRAINSTORM. Target commit: 2166026
* Status: completed. Reviewer reported reading its persona and all five concept materials in full; no edits, no network.
* Isolation: reviewer reported its starting context held only the task prompt.

Raw findings as returned (condensed only where marked):

## Blockers

**B1. The copyrighted ZIP becomes a hard dependency of every real-machine system build, and GC deletes it.** Asset pack feeds GRUB, Plymouth (initrd), SDDM, cursor and fonts, so every real-host build needs it. Any Nixpkgs bump of Pillow/FFmpeg/grub-mkfont changes the pack's hash. `nix-store --add-fixed` paths are GC roots for nothing, so weekly `--delete-older-than 30d` removes the ZIP. The only configuration real machines run (assets on) has no automated test. The derivation depends on exact paths inside the ZIP (`linux-dotfiles/desktop/stage.py:19,34-41,73,80`, `recollection.json`). Requirement: assets can never block a system update or recovery; one per-host switch gives a bootable palette-only system; the ZIP store path is GC-rooted by a documented step; a committed synthetic fixture with the same layout lets CI build the assets-on path; ZIP hash and path manifest are one versioned unit.

**B2. Practice-layer progress identity is coupled to chapter ordinals, store paths and browser policy before any question exists.** Keys are `'done:' + page`, `'exam:' + page + ':' + exam.id` (`runtime.js:394-408,439`); pages are ordinal names (`dc.py:7`); figure ids are per-page counters (`draw.py:62-63`). P2 inserting chapters renumbers files or breaks ordering. `/nix/store/<hash>` `file://` URLs change each rebuild and may orphan localStorage. LibreWolf clears site data on close. Requirement before the first question: stable slug ids; a generation-stable path (for example `/run/current-system/sw/share/doc/...` or a profile path); progress export/import to a plain file; P1 starts only after the id scheme is specified.

## Majors

* **M1. Porting `stage.py` into a Nix build reintroduces the pipeline the audit forbids.** `stage.py:92-119` writes `/etc/default/grub`, `/etc/sddm.conf`, plymouthd.conf, mimeapps, portals, fontconfig, GTK, `/etc/skel`. Requirement: the asset derivation emits files only in a fixed layout; all configuration is NixOS/HM options reading those paths; Python limited to image/cursor conversion.
* **M2. Library and downloads are bound to the system closure and OS checks.** Guide edits create system generations and push known-good ones off a 10-entry boot menu; one dead URL among 58 blocks `nixos-rebuild`; `build.py --check` in OS level 0 lets an unfinished chapter fail the OS check; `sources.lock` is a second lock format. Requirement: library as a separate package via Home Manager or profile; downloads a separate on-demand package; convert `sources.lock` to a Nix attrset once; separate check target; P1/P2 on their own branches/worktrees.
* **M3. One palette does not model the source's two colour systems.** Light "menu surface" set in `Main.qml:6-129`, `grub-theme.txt:2,16-17`, `stage.py:76-77`, Plymouth floats; desktop extras `#384462`, `#302338`, `#ffacb1`. Requirement: semantic role names in `palette.nix`, format helpers (hex, bare hex, `rgb()`, 0-1 floats), prove replaceability by evaluating every host with a second minimal palette.
* **M4. Toggle matrix with one tested cell.** Effects on/off, assets on/off, 2 hosts, 4 profiles, x86_64 and aarch64 VMs. Requirement: per host evaluate defaults, all effects off, and assets on with the fixture; assert `config.warnings` is empty; scope or drop the aarch64 VM.
* **M5. LazyVim runtime downloads versus no global compilers.** Treesitter compiles parsers at runtime; native plugins download binaries; `lazy-lock.json` read-only from the store breaks `:Lazy update`, writable drifts. Requirement: Nix-provided treesitter grammars; name native plugins and their binary source; explicit owner step to sync the lock file.
* **M6. Dev shells in the dotfiles flake couple every project's toolchain to the OS pin.** Requirement: shells as flake templates (`nix flake init -t`) with their own lock; at most a few generic scratch shells; evaluate all in `nix flake check`.
* **M7. Boot theming, LUKS layout and ESP size are one decision.** GRUB theme plus 10 kernel/initrd pairs with splash art on the ESP; a full ESP fails activation; a later lanzaboote switch needs a larger ESP. Requirement: decide D2 and D4 together; ESP sized for systemd-boot with 10 generations (1 GiB or more); boot-asset size budget; generation limit documented against ESP size.
* **M8. Starting on a branch a month from end of support.** Requirement: start on 26.11 at M2 (release branch, or wait); state the six-monthly upgrade step; small module surface; fail CI on deprecation warnings.
* **M9. Hyprland ecosystem and browser churn exceed what a stable pin contains.** Stable Nixpkgs ships browser major versions within a release, so `userChrome.css` is not protected by the pin; LibreWolf's 4-week cycle multiplies it; the unsigned add-on is unverified. Requirement: Hyprland config isolated to one module group fed by palette roles and host monitors; `userChrome.css` limited to fail-safe cosmetic rules; D15 weighs release cadence explicitly.
* **M10. Standalone Home Manager promise untested; `dd.*` unbounded.** Requirement: either a standalone `homeConfigurations` eval in `nix flake check` or drop the promise; home modules never read `osConfig`; `dd.*` declared in one file, listed, and each addition logged.
* **M11. Seventeen documents plus dual-agent review per milestone recreate the old process weight.** freebsd-dotfiles reached 31 top-level docs (~5,080 lines). Requirement: consolidate; put what an option description can carry into `mkOption` descriptions; maintenance, recovery and onboarding guides need only `nix` and `nixos-rebuild`.

## Nits

* **N1.** Browser named three ways (Firefox in the Wofi entry and HM module, `firefox-esr` in the audit, LibreWolf in D15). Use `xdg-open` and default-application settings, never a product name.
* **N2.** No boundary between profiles and dev shells. Rule: profiles carry system privileges, services, groups, udev; dev shells carry user tools.
* **N3.** Generated HTML committed beside its generator. Mark `library/electronics/` as generated in `.gitattributes`; the derivation copies committed output.
* **N4.** Carried-over reference notes still point at `nostromo-*` tools and FreeBSD (`library/reference/assembly.md:59-62`, `rust.md:34-35`, `zephyr.md:38`). Add a cleanup item or mark them historical.
