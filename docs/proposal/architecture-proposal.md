# Kingdom Hearts NixOS daily driver: architecture proposal

* **Author:** gluppler, drafted by Claude (Elephant)
* **Date:** 2026-12-04
* **Status:** Working draft for the EGM design checkpoint. Owner approval is pending for this proposal. The earlier brainstorm remains recorded in [concepts_brief.md](../egm/concepts_brief.md) for commit `2166026`.
* **Inputs:** [Constitution](../CONSTITUTION.md), [historical charter](../CHARTER.md) (A1–A15), [historical audit](../audit/historical-audit.md), [library coverage](library-coverage.md) and [enforcement design](engineering-enforcement.md).

Claims marked *(unverified)* must be checked against the pinned Nixpkgs and
Home Manager before implementation. Nix is not installed on the development
Mac, so nothing in this document has been evaluated or built yet.

## 1. What this system is

One NixOS configuration, shared across machines, that boots into a complete
desktop designed around Kingdom Hearts interactions from the boot menu to
the terminal (A1, A4, A13). The compositor selection is between MangoWM (also known as MangoWC) and Niri. It carries the offline engineering and hardware-hacking
library (A2, A3), uses per-project development shells instead of global
toolchains, and keeps security research tools in opt-in profiles.

**Not in scope:** a custom installer, a package build pipeline, helper-script
frameworks, impermanence, home-grown configuration languages. The audit shows
these are what stalled the three earlier projects.

## 2. Operating system approach

| | NixOS + Home Manager | Conventional Linux + Nix + standalone Home Manager | Conventional Linux + traditional config management (Ansible, stow) |
| --- | --- | --- | --- |
| Whole-system reproducibility | Kernel, boot loader, services and user files from one locked flake | User files only; the base OS drifts on its own update cycle | Scripts describe steps, not results; drift is likely |
| Rollback | Boot menu lists earlier generations; one command switches back | User generations only | None built in |
| Boot and login theming (bootloader, Plymouth, SDDM) | Declared as options | Done by hand on the host OS | Scripted, outside any rollback |
| Hardware support | Mainline kernel and firmware; NVIDIA and PRIME through options | Distribution's own tools | Same as left |
| Compatibility | Prebuilt Linux binaries expect `/lib` and `/usr` and fail to run; needs `nix-ld`, FHS environments or Flatpak | Few problems | Few problems |
| Learning cost | Highest: the Nix language and module system | Medium | Lowest |
| Fit with the audit's lesson (no custom installer) | Strong | Partial | Weak: recreates the installer problem |

**Recommendation: NixOS with Home Manager as a NixOS module.** No material
blocker was found. The real costs are the Nix learning curve and binaries that
expect a normal filesystem layout; both are documented and solvable.
Home Manager modules are written so `home/` can also be used standalone on a
conventional Linux machine (charter section 3). Standalone use is tested only
if the owner asks for it.

## 3. Release and inputs

**Release.** NixOS 26.05 "Yarara" is the current stable release and is
supported until **2026-12-31**. NixOS 26.11 "Zokor" has not been released as of
2026-12-01. ([26.05 announcement](https://nixos.org/blog/announcements/2026/nixos-2605/),
[26.11 cycle](https://discourse.nixos.org/t/let-s-have-a-great-26-11-release-cycle/80323))

Proposal: start design-time evaluation on `nixos-26.05` with the matching
`release-26.05` Home Manager. Move to 26.11 as the first maintenance task once
it is released, and before any physical install, so no machine is installed on
a release that is a month from end of support. `system.stateVersion` and
`home.stateVersion` are set once, at each machine's install, to that release,
and never raised afterwards.

**Flake inputs (default: two).**

| Input | Purpose | Status |
| --- | --- | --- |
| `nixpkgs` (`nixos-26.05`, later `nixos-26.11`) | Packages and NixOS modules | Required |
| `home-manager` (matching release, `inputs.nixpkgs.follows = "nixpkgs"`) | User configuration | Required |
| `nixos-hardware` | Only if a machine has a documented problem one of its modules fixes | Not added by default |
| `lanzaboote` | Secure Boot; needs systemd-boot | Only if decision D2 chooses Secure Boot |
| `sops-nix` or `agenix` | Declared secrets | Not added: no secret needs to be declared yet |
| `disko` | Declared disk partitioning | Only if decision D4 chooses it |

Rejected: `flake-parts`, `flake-utils`, Snowfall and similar frameworks (an
extra layer to learn for a two-host repository); Stylix (a theming framework
that would fight hand-tuned Kingdom Hearts styling and adds an input);
`nixvim` or `nixCats` (see section 9); unstable Nixpkgs as a whole (selective
use only, each case documented).

## 4. Repository layout

```text
flake.nix            inputs, one nixosConfiguration per host, checks, dev shells
flake.lock
hosts/
  t14/               default.nix (hostname, user, which profiles), hardware.nix (generated on the machine)
  omen15/            same shape
  vm/                QEMU test machine used by tests; x86_64 and aarch64
modules/
  system/            base, boot, nix settings, networking, audio, desktop session, security, users
  home/              zsh, foot, tmux, neovim, git, ssh, yazi, compositor (mangowm or niri), quickshell-ui, lock and idle, browser, library
  hardware/          intel-graphics, nvidia-prime, laptop-power
profiles/            opt-in: virtualisation, security-research, embedded, electronics (KiCad)
theme/
  kingdom-hearts/    palette.nix, fonts.nix, assets.nix, and folders for bootloader (limine/grub), plymouth, sddm, browser
library/             offline library (already present)
devshells/           per-workload shells: c-cpp, rust, go, python, embedded-arm, wasm, kernel, reverse-engineering
tests/               NixOS VM tests
docs/                charter, audit, proposal, decisions, guides, progress
```

Rules: each file does one job; hosts import modules and profiles explicitly;
shared modules never name a user, host, disk, interface, monitor or GPU. A
handful of options under one prefix (for example `dd.user`, `dd.theme.assets`)
pass the few values both system and user modules need. No other abstraction.

## 5. Desktop session

The owner ruled out Hyprland because of its resource use and growth. Evaluate
MangoWM and Niri using equivalent, resource-conscious prototypes. Pin candidate inputs,
verify supported IPC and desktop integration in those versions, and record
feature parity, layout differences and resource measurements before choosing.
Monitor layouts remain host settings.

| Function | Component | Source | Note |
| --- | --- | --- | --- |
| Compositor, tiling, floating, workspaces, monitors, scaling, input | MangoWM or Niri (TBD via equivalent trial, D18; Hyprland superseded) | Constitution Section 3, D18 | Monitor layouts are per host |
| Custom desktop UI, bar, launcher, notifications, Command Menu | Quickshell + QML unified desktop shell (shared state, gauges, notifications) | Constitution Sections 2, 8 | Single runtime; no per-widget daemons |
| Login | SDDM with the Kingdom Hearts QML greeter and menu sounds | A1 | |
| Boot splash | Plymouth Kingdom Hearts script theme | A1 | |
| Boot menu | Limine (under evaluation) or GRUB with Kingdom Hearts theme | Constitution Section 2, D2 | Evaluate Limine compatibility |
| Terminal | foot | A1, Constitution Section 2 | See D6 |
| File manager | Yazi (primary keyboard-driven); optional GUI file manager TBD | Constitution Section 2 | |
| Browser | LibreWolf or Firefox ESR (D15), themed; see "Browser" below | A1, A6 | No wrapper script |
| Networking | systemd-networkd + systemd-resolved + iwd (subject to verified compatibility); Tailscale VPN (A5) | Constitution Section 2, A5 | See section 10 |
| Wallpaper, lock screen, idle, authentication prompts | Compositor-neutral Wayland components (`swaylock`/`quickshell` lock evaluation, `swayidle` or equivalent, `polkit` agent) | Constitution Section 3 | Lock before suspend; Hyprland-specific daemons superseded |
| Secret storage | gnome-keyring Secret Service, unlocked at login | New | Or the password manager's own; see D8 |
| Screenshots | grim and slurp, bound to keys | New | |
| Clipboard | wl-clipboard; cliphist history optional | New | |
| Bluetooth controls | BlueZ (`bluetoothctl` / Quickshell integration) | Constitution Section 2 | |
| Audio | PipeWire, WirePlumber, `wpctl` keys, pavucontrol | A1 | |
| Screen sharing | xdg-desktop-portal-wlr / xdg-desktop-portal-gnome (per compositor capability) and -gtk | Constitution Section 3 | Hyprland portal superseded |
| Brightness, battery | brightnessctl; UPower through Quickshell | New | Laptops only |
| X11 programs | XWayland (or xwayland-satellite where required by Niri) | Constitution Section 3 | |
| Event sounds | libcanberra with the Kingdom Hearts sound theme | A1 | |

Daily applications, one per job: zathura (PDF), file-roller (archives), mpv
(media), imv (images), btop (monitoring), a password manager (D8), restic
(backup, D13). Communication apps: D11.

### Shared Kingdom Hearts interactions (A13)

Use one Quickshell runtime where practical, with common QML services and
state models. A shared, keyboard-driven command registry resolves
context-sensitive actions. Reuse menu navigation and selection state for
target locking, multi-target selection, workspace navigation, workflow
modes and shortcut decks. Expose resource gauges and notifications through
shared state. Share animation scheduling, theme tokens and asset
management. Map compositor IPC into the same workspace and window model
through small event-driven adapters. Keep visual profiles lightweight,
balanced and cinematic while preserving command semantics and reduced-motion
behavior. No mechanic needs its own daemon by default.

Exercise the same keyboard trace on both candidate compositors. Include
menu open and cancel, directional navigation, target lock and invalidation
on window close, multi-select and command confirmation, workspace switching,
workflow mode and shortcut deck actions, notifications, and focus recovery
after compositor IPC reconnect. Compare the behavior with effects disabled,
then repeat under the three visual profiles. Use the
[resource protocol](../engineering/resources.md) on the T14 and
[size gates](../engineering/sizecoding.md) for all shared code and adapters. The
[compositor prototype evidence](compositor-prototype.md) records source revisions,
IPC differences and the equivalent trial.

### Browser (A6)

One full browser, declared in Home Manager (`programs.librewolf` or
`programs.firefox`; both modules' availability at the pinned release is
*(unverified)*), with no launcher wrapper. The Kingdom Hearts styling has four
parts, all generated from the theme palette:

1. A local **browser theme add-on** built by Nix: colours for the frame, toolbars, tabs, address bar and pop-ups. The theme interface changes little between releases, so most colour work survives updates.
2. A small **`userChrome.css`** for what the theme interface cannot set: KH Menu font on tabs, the gold selected-tab bar, borders and corner radius. This is the part that can break on a browser update, so it stays small.
3. **`userContent.css`** for built-in pages (new tab, settings, reader view) where practical.
4. A local **Kingdom Hearts start page**, used as home and new tab, with a search box and links into the offline library.

Search: a real web search engine as the default (D16), set declaratively with
`search.force` so the browser cannot replace it.

| | LibreWolf | Firefox ESR |
| --- | --- | --- |
| Updates | Follows Firefox releases, about every 4 weeks | One major version a year |
| Local unsigned theme add-on | Built to allow unsigned add-ons ([Nixpkgs packaging note](https://code.ornl.gov/nix/nixpkgs/-/commit/c423e3dda75c4256081ffa04ab293f32ce2a7df9)) *(verify on the pinned build)* | Mozilla's pages disagree on whether ESR still allows it ([signing help](https://support.mozilla.org/kb/add-on-signing-in-firefox)); without it, colours move into `userChrome.css` |
| Privacy | Strict by default: fingerprinting resistance, uBlock Origin, no telemetry | Same settings possible through policies, set by us |
| Defaults that conflict with this design | Clears cookies and site data on close (logins and practice-layer progress are lost); fingerprinting resistance limits the fonts web pages may use (may affect the KH start page). Both must be overridden for the start page and the library | None known |
| Previous use | The archived FreeBSD project set `BROWSER=librewolf` | linux-dotfiles chose Firefox ESR |

Recommendation: **LibreWolf**, with two overrides (keep site data for the start
page and the library; let local pages use the KH fonts). The unsigned theme
add-on keeps the theme in the stable interface and the `userChrome.css` small,
which offsets LibreWolf's faster updates. If the add-on does not load on the
pinned build, Firefox ESR becomes the better choice.

## 6. Kingdom Hearts theme, without limits

Built in three layers so it can go everywhere (A4) and still follow charter
section 13.
Use the owner-supplied [local design references](compositor-prototype.md#owner-provided-design-references)
when comparing menu states and theme treatments.

1. **Palette and type (always on, committed).** `theme/kingdom-hearts/palette.nix` holds the colours from linux-dotfiles once: navy `#10182b`, panel `#18233c`, field `#202d4a`/`#263553`, selection `#334b78`, cream text `#f3f1e8`, warm white `#fff5cd`, gold `#f4cf70`, dark gold `#c5a659`, sky `#76b5ed`, plus the 16 terminal colours. Every module reads from it: compositor borders, Quickshell QML shell, lock/idle surfaces, foot, tmux, the Zsh prompt, Neovim, Yazi, fzf, btop, fastfetch, GTK, Qt, browser, SDDM, Plymouth and bootloader.
2. **Asset pack (on for real machines, never committed).** The owner's own `Kingdom-Hearts-ReCollection.zip` is added to the Nix store once per machine (`nix-store --add-fixed sha256 <zip>`); a fixed-hash derivation (`requireFile`) refers to it by checksum. A Nix build extracts fonts, cursors, icon mappings, sounds, and boot/greeter art *(exact `recollection.json`, `stage.py`, and `artwork.py` layout unverified against the inspected 402 MB Televo archive)*. If the ZIP is missing, the build stops with a message saying how to add it. Test machines turn this layer off and fall back to free fonts and the palette, so tests never need copyrighted files.
3. **Effects (on by default, each switchable).** Animations, rounding, gradient borders, blur, sounds. Turning any of them off changes looks only.

Wallpapers stay the owner's choice (linux-dotfiles rule). Square Enix artwork
for the greeter and boot screens comes from files the owner supplies the same
way as the ZIP. Not decided yet: Qt styling (proposal: follow GTK), and the
base icon theme under the KH icon mappings *(choose during implementation, shown to the owner)*.

## 7. Offline library and practice

* `library/` is packaged as a Nix derivation and installed under `share/doc`. A Quickshell Command Menu entry opens the electronics guide contents in the configured browser. There is no reader program (A2).
* The 58 pinned downloads in `library/sources.lock` become an opt-in module that fetches each file by its SHA256 at build time. They stay out of Git and out of any public binary cache.
* Language and system manuals come from Nix: `man-pages`, `man-pages-posix`, `documentation.dev.enable`, and per-toolchain documentation inside each dev shell. Which reference archives (cppreference, stdman, Python HTML) exist in the pinned Nixpkgs is *(unverified)*.
* **Practice layer (A3).** Finishing the quizzes, tests and exams is its own work track, separate from the OS: wire `runtime.js` and `expr.py` into the page builder, write questions with worked answers and hints per chapter, add timed exams, keep every page working without the script, and extend `build.py --check`. One open question: whether the browser keeps `localStorage` progress for `file://` pages across restarts *(unverified)*; LibreWolf's clear-on-close default would erase it unless overridden.
* **Coverage (A7).** The guide has no Smith chart, transmission-line theory, RF, high-speed signal integrity, signals-and-systems mathematics, measurement or hardware-hacking chapters. [library-coverage.md](library-coverage.md) lists the gaps and ten proposed chapters, starting with transmission lines and an interactive Smith chart (D17).

## 8. Machines

| Machine | Role | Known | Must discover on the machine before a host config is deployable |
| --- | --- | --- | --- |
| ThinkPad T14 Gen 2 Intel | First install target | i5-1135G7, Iris Xe, 2 TB WD SN850X (older notes) | 24 GB RAM (owner target). Verify installed memory, Wi-Fi chip, fingerprint reader ID, sleep state (`/sys/power/mem_sleep`), firmware versions, disk layout, display |
| HP Omen 15 | Second target | GTX 1650 | CPU and integrated GPU vendor (both Intel and AMD variants exist), PCI bus IDs for PRIME offload, Wi-Fi chip, panel |
| MacBook M2 | Development and orchestration only | Apple M2, 16 GB, macOS 27.0.1 | Not a NixOS target |
| `vm` | Automated tests | | |

Discovery is a read-only session from a NixOS live USB:
`nixos-generate-config --show-hardware-config`, `lspci -nnk`, `lsusb`,
`dmidecode -t memory`, `fwupdmgr get-devices`, `lsblk -f`, `ip link`, and
`cat /sys/power/mem_sleep`. It needs the owner at the machine and does not
write to disk.

Hardware modules: `intel-graphics` (Iris Xe media driver, thermald),
`nvidia-prime` (proprietary or open kernel module per Turing support, PRIME
offload, bus IDs from the host file; the only unfree packages by default),
`laptop-power` (power-profiles-daemon, UPower, lid and suspend). `fwupd` on all
hosts.

## 9. Shell, editor and development

* **Zsh** through Home Manager: the archived settings (XDG paths, 10k shared history, emacs keys, completion cache), fzf, zoxide, autosuggestions and syntax highlighting with no plugin manager; prompt in KH colours. Startup time is measured with `hyperfine 'zsh -i -c exit'`.
* **tmux** with the archived keys, KH colours, and `wl-copy` for copying.
* **Neovim with LazyVim.** LazyVim downloads its plugins at runtime. Proposal: keep it, commit `lazy-lock.json` so plugin versions are pinned, and turn off Mason, whose downloaded binaries do not run on NixOS. Language servers come from each project's dev shell through direnv and nix-direnv. Alternative: Nix-managed plugins (D7).
* **Dev shells** in `devshells/` for C/C++, Rust, Go, Python, ARM assembly and bare metal, WebAssembly, kernel work, and reverse engineering. Nothing language-specific is installed globally beyond Git, Neovim and manuals.
* **Profiles** (opt-in per host): `virtualisation` (libvirt, virt-manager, QEMU; Podman rootless with Docker compatibility, no Docker daemon), `security-research` (Wireshark capture group; tools such as Ghidra, radare2, GDB with pwndbg, binwalk live in the dev shell; vulnerable labs run only in VMs on an isolated libvirt network), `embedded` (udev rules for named debug probes and USB serial adapters only, `dialout` group), `electronics` (KiCad; see D11).

## 10. Security, storage, boot

* Firewall on with no inbound ports. SSH server off by default; per host, keys only, when needed.
* **Tailscale (A5):** `services.tailscale.enable` on every host that needs it. Each machine logs in once with `tailscale up` in a browser, so no auth key is ever stored in the repository or the Nix store. The firewall opens only Tailscale's UDP port; `tailscale0` is not marked as a trusted interface, so services still need explicit rules. Tailscale SSH, exit-node use and subnet routing stay off unless a host needs them. MagicDNS must work alongside `systemd-networkd` + `systemd-resolved` *(verify in the VM)*. Tailscale's coordination service is run by Tailscale Inc.; self-hosted Headscale is an alternative only if the owner wants it.
* Admin user in `wheel` with a password for sudo. Users are mutable; the password is set with `passwd` at install, never in the store.
* Full-disk encryption with LUKS2. Evaluate Btrfs vs ext4 and swap/hibernation requirements under D4.
* Boot menu keeps 10 generations.
* Default kernel of the release, no hardened kernel, no blanket sysctl hardening; any addition is tested against debugging (ptrace for GDB), virtualisation and hardware.
* Unfree packages through an explicit allow-list (NVIDIA driver on the Omen; others only by decision).
* Secrets: none are declared yet. SSH and GPG keys, browser profiles and VPN keys are personal data, kept out of Git and covered by backups (D13).
* Backup and restore guide: restic, with caches and the Nix store excluded. NixOS generations are not a backup.

## 11. Testing

Each level proves only what it says:

| Level | Check | Proves | Where it can run |
| --- | --- | --- | --- |
| 0 | `tools/check_size.py`, `tools/check_policy.py`, `tests/`, `build.py --check`, `nixfmt` check (when Nix is available) | Size/policy gates, unit tests, guide in sync, formatting | Mac (Python checks without Nix; Nix checks when Nix is installed) |
| 1 | `nix flake check --no-build` for evaluation and built flake checks in CI | Option types and, after builds, the declared source and deployment size gates | Nix host and builders for applicable systems |
| 2 | Build each host's system and home closure | Packages build for x86_64-linux | Linux builder |
| 3 | NixOS VM tests: boot, SDDM, login, equivalent MangoWM and Niri session tests, foot, PipeWire, `systemd-networkd` / `systemd-resolved`, firewall, dev shell entry, rollback to the previous generation | Those behaviours in a VM | Linux builder with KVM, or the aarch64 VM on the Mac |
| 4 | Manual QEMU session with the asset pack | Visual acceptance of the theme | Mac |
| 5 | Physical acceptance per machine: GPU acceleration, Wi-Fi, suspend and resume, battery, fingerprint, external displays and desktop resource budgets | Real hardware | Each machine, with authorization |

The Mac has QEMU (`/opt/homebrew/bin/qemu-system-aarch64` with `-accel hvf`, `/opt/homebrew/bin/qemu-system-x86_64`, `/opt/homebrew/bin/qemu-img`, and EDK2 firmware `/opt/homebrew/share/qemu/edk2-aarch64-code.fd`, `edk2-x86_64-code.fd`) but no host Nix install. Running NixOS inside a local QEMU VM evaluates and tests Nix flakes without installing Nix on macOS (D5). Project-local size checks and mocked quota tests also run independently on macOS; see [engineering acceptance](../engineering/acceptance.md). An aarch64-linux NixOS VM runs at native speed under HVF on the M2 and covers flake evaluation and session tests; x86_64 builds run under TCG emulation on the Mac or on an x86_64 Linux builder (a NixOS live session on the T14).

## 12. Maintenance

1. On a branch: `nix flake update`, then `nix flake check`, builds and VM tests.
2. Review the change with `nix store diff-closures` (or `nvd`) and the release notes for removed or renamed options.
3. On the machine: `nixos-rebuild test`, then `nixos-rebuild switch` (or `boot`), only with authorization.
4. Roll back with `nixos-rebuild switch --rollback` or by choosing an older generation in the bootloader (Limine or GRUB).
5. Garbage collection by hand, or weekly with `--delete-older-than 30d` if approved; never removes the kept boot generations. Store optimisation on.
6. No automatic upgrades. Release upgrades follow the same steps; `stateVersion` is never changed.

## 13. Roadmap

| Milestone | Acceptance | Needs |
| --- | --- | --- |
| M0 | This design approved after fresh EGM review and independent engineering review | Owner |
| M1 | NixOS QEMU evaluation VM on the M2 Mac (or host Nix if authorized) | D5 / M0 authorization |
| M2 | Flake with the `vm` host evaluates, builds and boots to a console in a VM test | |
| M3 | Complete equivalent MangoWM and Niri interaction prototypes in the VM | |
| M4 | Asset pack derivation; bootloader (Limine/GRUB), Plymouth, SDDM, cursor, icons, sounds themed; visual check in QEMU | Owner's ZIP and artwork |
| M5 | Shell, tmux, Neovim, dev shells; startup times measured | |
| M6 | Library packaged; pinned downloads opt-in | |
| P1 | Practice layer: quizzes, tests, exams (parallel track) | |
| P2 | New guide chapters, starting with transmission lines and the Smith chart (parallel track) | D17 |
| M7 | Profiles: virtualisation, security research, embedded, electronics | |
| M8 | T14 hardware discovery from a live USB; `hosts/t14` | Owner at the machine |
| M9 | T14 install and physical acceptance; baseline measurements | Explicit authorization |
| M10 | Omen 15 discovery, host config, install | Explicit authorization |

Record exact candidate commits for independent peer review in an isolated
worktree. Use the [task ledger](../PROGRESS.md) and
[model-routing policy](../engineering/model-routing.md) for claims, transfers,
quota gating and temporary integration ownership.

## 14. Decisions for the owner

| # | Decision | Recommendation | Why |
| --- | --- | --- | --- |
| D1 | Desktop shell / bar | Quickshell + QML (confirmed in Constitution Section 2) | Unified custom Kingdom Hearts UI, Command Menu, gauges, and notifications in one runtime; Waybar/xfce4-panel superseded |
| D2 | Boot: Limine (under evaluation) or GRUB with KH theme, or systemd-boot with Secure Boot (lanzaboote) | Evaluate Limine compatibility vs GRUB KH theme | Constitution Section 2 requires evaluating Limine; systemd-boot cannot be themed |
| D3 | Release | Evaluate on 26.05, move to 26.11 before any install | 26.05 support ends 2026-12-31 |
| D4 | Storage: LUKS2 + Btrfs (under evaluation) or LUKS2 + ext4; disko or manual partitioning; hibernation | Evaluate Btrfs vs ext4 and LUKS2/hibernation requirements | Constitution Section 2 requires evaluating Btrfs and swap/hibernation |
| D5 | Nix evaluation & build route on the M2 Mac | Run NixOS inside local QEMU (`qemu-system-aarch64 -accel hvf` + `edk2-aarch64-code.fd`) without installing Nix on macOS; x86_64 builds via QEMU TCG or T14 live USB | Evaluates and tests NixOS flakes cleanly without modifying macOS (`/nix` volume) |
| D6 | Terminal: foot only, or also Alacritty | foot only | A1 uses foot; no Alacritty config exists to keep |
| D7 | Neovim: LazyVim with a lock file, or Nix-managed plugins | LazyVim with `lazy-lock.json` | Keeps the familiar setup; adds no input |
| D8 | Password manager and secret storage | KeePassXC (offline file, Secret Service) | Works offline; replaces tpass |
| D9 | Unfree allow-list | NVIDIA driver only | Charter section 21 |
| D10 | Install order | T14 first, then Omen 15 | Most hardware notes exist for the T14 |
| D11 | KiCad profile and communication apps | KiCad as an opt-in profile; communication: owner to name the apps | The FreeBSD project dropped KiCad; the charter lists it |
| D12 | Practice layer priority | Parallel track starting at M2 | Independent of the OS |
| D13 | Backup target | Owner to choose (external disk, home server, or a cloud bucket) | |
| D14 | How KH assets reach each machine | Add the ZIP and artwork to the Nix store by checksum | Nothing copyrighted in Git; builds stay reproducible |
| D15 | Browser: LibreWolf or Firefox ESR | LibreWolf, with overrides for site data and fonts on local pages | Allows a local unsigned KH theme add-on; privacy by default; see "Browser" in section 5 |
| D16 | Default web search engine | Owner to choose (for example DuckDuckGo, Startpage, Kagi, Google) | Set once, declaratively |
| D17 | Guide chapters to add, and their order | The ten in [library-coverage.md](library-coverage.md), transmission lines and the Smith chart first | Confirms what "the full electrical engineering content" means |
| D18 | Select one daily-driver compositor, MangoWM or Niri | Open. Niri is a suggestion for the first trial. | [Peer debate list](compositor-prototype.md#open-compositor-decision), equivalent trials and owner approval. |
