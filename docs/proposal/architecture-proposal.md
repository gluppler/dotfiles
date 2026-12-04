# Kingdom Hearts NixOS daily driver: architecture proposal

* **Author:** gluppler, drafted by Claude (Elephant)
* **Date:** 2026-12-04
* **Status:** Approved by owner (2026-12-04; Decisions `0013`–`0018`, including `D18 = Niri` and the Non-Negotiable 4-Pillar Gate). Ready for Phase 10 vertical-slice implementation.
* **Inputs:** [Constitution](../CONSTITUTION.md), [historical charter](../CHARTER.md) (A1–A15), [historical audit](../audit/historical-audit.md), [library coverage](library-coverage.md), [enforcement design](engineering-enforcement.md), and [Kingdom Hearts Visual Design](kingdom-hearts-visual-design.md).

Claims marked *(unverified)* must be checked against the pinned Nixpkgs and
Home Manager in the single shared HVF QEMU NixOS VM (`D0016`); live `nix flake check --no-build` and `.drvPath` evaluation for all 6 `nixosConfigurations` passed cleanly (`docs/engineering/qemu-eval-report.md`).

## 1. What this system is

One NixOS configuration, shared across machines, that boots into a complete
desktop designed around Kingdom Hearts interactions from the boot menu to
the terminal (A1, A4, A13). **Niri (`pkgs.niri`, Decision `0018`)** is the approved primary daily-driver compositor (with MangoWM retained strictly as an emergency fallback only if Niri fails a hard Non-Negotiable 4-Pillar Gate). It carries the offline engineering and hardware-hacking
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

**Release (`D3`, confirmed 2026-12-04).** Locked `nixos-unstable` (`flake.lock`) provides current `niri`, `mangowm`, `quickshell`, and `limine` support, with the option to evaluate a stable `nixos-26.11` base + pinned compositor inputs once `26.11` ships. `system.stateVersion` and `home.stateVersion` are set once per host at install time and never raised afterwards.

**Flake inputs:**

| Input | Purpose | Status |
| --- | --- | --- |
| `nixpkgs` (`nixos-unstable`, pinned in `flake.lock`) | Packages and NixOS modules | Required |
| `home-manager` (`inputs.nixpkgs.follows = "nixpkgs"`) | User configuration (`backupFileExtension` enabled per `M4`) | Required |
| `quickshell` (`inputs.nixpkgs.follows = "nixpkgs"`) | Unified Kingdom Hearts QML shell (`v0.3.2`) | Required |
| `mangowm` (`inputs.nixpkgs.follows = "nixpkgs"`) | Emergency fallback compositor only if Niri (`D18`) fails a hard gate | Fallback only (`Decision 0018`) |
| `nixos-hardware` | Only if hardware discovery uncovers a quirk needing it | Not added by default |
| `sops-nix` or `agenix` | Declared secrets | Not added: secrets stay outside Nix store |
| `disko` | Declared disk partitioning (optional) | Not added unless needed |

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

Hyprland is permanently excluded. **Niri (`pkgs.niri`, Decision `0018`)** + **Quickshell (`Qt6/QML`)** is the approved daily-driver desktop stack, verified against the **Non-Negotiable 4-Pillar Acceptance Gate** (exact Kingdom Hearts fidelity, full 12-mechanic keyboard interactivity, tear-free/lag-free presentation, and strict MiB-range idle & active RAM). MangoWM remains documented solely as an emergency fallback if Niri fails a hard gate. Monitor layouts remain host settings.

| Function | Component | Source | Note |
| --- | --- | --- | --- |
| Compositor, tiling, floating, workspaces, monitors, scaling, input | **Niri** (`pkgs.niri`, `D18`; MangoWM emergency fallback only; Hyprland superseded) | Constitution §3, Decision `0018` | Monitor layouts are per host |
| Custom desktop UI, bar, launcher, notifications, Command Menu | Quickshell + QML unified desktop shell (shared state, gauges, notifications) | Constitution Sections 2, 8 | Single runtime; no per-widget daemons |
| Login | SDDM on its own lightweight Wayland compositor with Light KH Title-Screen QML greeter (`B4`) and explicit error/power strip | A1, D0017 | Never runs inside Niri/MangoWM |
| Boot splash | Plymouth Light KH script theme with `Esc` plain-text fallback | A1, B4 | Disabled in recovery `specialisation` |
| Boot menu | Limine (`D2`, >= 1 GiB `/boot` ESP, countdown, commit-SHA labels, recovery `specialisation`); GRUB + ext4 documented fallback | Constitution §2, B2, B4, D2 | Theme-free recovery entry on every generation |
| Terminal & Fonts | `foot` + **OpenMono Nerd Font / Symbols Nerd Font Mono**; visual bell only | A1, D6, D0017 | WCAG-checked dark KH terminal palette |
| File manager | Yazi (primary keyboard-driven) | Constitution §2 | |
| Browser | LibreWolf (`D15`) with local `file://` persistence & local KH font overrides + unsigned KH theme add-on + minimal `userChrome.css`; DuckDuckGo/Startpage (`D16`) | A1, A6, M8 | No wrapper script |
| Networking & VPN | `systemd-networkd` + `systemd-resolved` (split DNS) + `iwd`; mutually-exclusive on-demand `networking.vpnAlternatives` (`wireguard` primary, `tailscale` fallback, `openvpn` fallback via `vpn-switch`) | Constitution §2, D0014 | All VPN daemons stopped at idle (`D0015`) |
| Idle, lock, polkit, supervisor | Supervised `systemd --user` units (`M12`): `quickshell`, `swayidle`, `swaylock`, `polkit` agent; writable runtime override include (`M11`) | Constitution §3, M10–M12 | Pause Menu (`Super+Escape`) for Lock/Logout/Suspend/Reboot/Poweroff |
| Secret storage | **KeePassXC** (`.kdbx`, sole Secret Service provider — no duplicate `gnome-keyring`), max 2 boot prompts (LUKS -> SDDM), optional fingerprint for sudo/lock only | D8, M9 | Vault synced via NAS/WireGuard or encrypted `restic` |
| Screenshots | grim and slurp, bound to keys | New | |
| Clipboard | wl-clipboard; cliphist history optional | New | |
| Bluetooth controls | BlueZ (`bluetoothctl` / Quickshell integration) | Constitution Section 2 | |
| Audio | PipeWire, WirePlumber, `wpctl` keys, pavucontrol | A1 | |
| Screen sharing | xdg-desktop-portal-wlr / xdg-desktop-portal-gnome (per compositor capability) and -gtk | Constitution Section 3 | Hyprland portal superseded |
| Brightness, battery | brightnessctl; UPower through Quickshell | New | Laptops only |
| X11 programs | XWayland (or xwayland-satellite where required by Niri) | Constitution Section 3 | |
| Event sounds | libcanberra with the Kingdom Hearts sound theme | A1 | |

Daily applications, one per job: zathura (PDF), file-roller (archives), mpv
(media), imv (images), btop (monitoring), KeePassXC (D8), restic
(encrypted backup to NAS/SSD, D13). No bundled chat/communication bloat by default (D11).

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

Exercise the complete keyboard trace on **Niri** (`$NIRI_SOCKET` + Quickshell) — and on MangoWM only if the emergency fallback is triggered. Include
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

Built in three layers so it can go everywhere (A4) while staying strictly within **MiB-range** idle and active RAM budgets (`D0017`). The complete visual specification — covering **System A (Light Title-Screen)** for boot/login/start-page and **System B (Dark Midnight Battle & HUD)** for desktop/terminal/editor, exact verified Televo Re:Collection asset filenames, OpenMono Nerd Font/Symbols terminal typography, and `Nit 12`–`14` fixes — lives in **[kingdom-hearts-visual-design.md](kingdom-hearts-visual-design.md)**.

1. **Palette and type (always on, committed).** `theme/kingdom-hearts/palette.nix` holds the canonical semantic tokens for both Dark HUD (`#10182b`, `#18233c`, `#202d4a`, `#263553`, `#334b78`, `#f3f1e8`, `#fff5cd`, `#f4cf70`, `#c5a659`, `#76b5ed`, plus HP Emerald `#46d66d`, MP Cobalt `#3b82f6`, Drive Cyan `#38bdf8`, Danger `#ef4444`) and Light Title-Screen surfaces. Terminal typography uses **OpenMono Nerd Font / Symbols Nerd Font Mono**; dense UI uses `Inter`.
2. **Asset pack lifecycle (`B1`, on for real machines, never committed).** `theme/kingdom-hearts/recollection.json` commits exact hashes/sizes without copyrighted bytes. Real hosts stage `Kingdom-Hearts-ReCollection.zip` and Square Enix screenshots in a fixed local path pinned by `system.extraDependencies` (surviving Nix GC); automated VM/CI runs use a deterministic generated **stand-in pack** (silent WAVs, free placeholder fonts, solid-color PNGs) plus an emergency `khAssets.enable = false` palette-only switch. Wallpapers are pre-scaled to panel resolution at build time.
3. **Effects & runtime overrides (`M11`).** Visual profiles (`Lightweight` default for MiB target, `Balanced`, `Cinematic`) toggle non-essential animations/effects while preserving identical keyboard semantics; active wallpaper, monitor layout, and profile live in a writable user include applied without `nixos-rebuild`.

## 7. Offline library and practice (`B3`, `M5`, `M6`, `D17`)

* **Decoupled from OS generations (`B3`, `M5`):** `library/` (and optional opt-in fetched `sources.lock` documents) builds as a separate flake package / user profile installed at a stable path (`/run/current-system/sw/share/doc/kh-library` or user profile symlink) so library edits never churn NixOS boot generations or block OS rebuilds.
* **Layout:** Jon's Arm clean technical reference layout is preserved across all top-level `library/<topic>-reference/` directories and `library/electronics/`, while the unified library portal / browser start page uses Kingdom Hearts System A styling.
* **Practice layer (`A3`, `B3`, `M6`):** Ships static worked-answer `<details>` exercises first (zero-JS baseline), then layers hash-pinned (`A12`) interactive quiz/exam JS with versioned schema and JSON progress export/import (`build.py --check` enforces CSP & ID stability).
* **New chapters (`A7`, `D17`):** Prioritize **Transmission Lines** and an interactive **Smith Chart** first, followed by RF, high-speed signal integrity, and hardware-hacking topics.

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

* **Zsh** through Home Manager: XDG paths, 10k shared history, emacs keys, completion cache, fzf, zoxide, autosuggestions and syntax highlighting with no plugin manager; prompt in KH colours; visual bell only. Startup time measured with `hyperfine 'zsh -i -c exit'`.
* **tmux** with KH colours, **OpenMono Nerd Font / Symbols Nerd Font Mono**, and `wl-copy` for copying.
* **Neovim (`D7`, `M18`, confirmed):** Offline-ready **Nixpkgs-managed Neovim plugins and Treesitter grammars** (`mini.base16` KH palette, zero runtime `git clone`, Mason disabled) so Neovim launches cleanly offline within strict MiB RAM budgets. Language servers enter from each project's dev shell via `direnv` + `nix-direnv`.
* **Dev shells (`M19`)** in `devshells/` for C/C++, Rust, Go, Python, ARM assembly and bare metal, WebAssembly, kernel work, and reverse engineering. Projects own their own lockfiles (`nix flake init -t`); a small per-host list of scratch shells is pinned via `system.extraDependencies` for offline readiness.
* **Prebuilt binaries (`M15`):** `programs.nix-ld.enable = true` with a bounded core library set plus documented `udev` rule steps for unknown USB probes.
* **Profiles** (opt-in per host): `virtualisation` (libvirt, QEMU, rootless Podman), `security-research` (Wireshark capture group; Ghidra/radare2/pwndbg in dev shells; isolated VM labs), `embedded` (named debug probe `udev` rules, `dialout` group), `electronics` (KiCad opt-in per `D11`).

## 10. Security, storage, boot (`B2`, `B4`, `B5`, `M1`, `M3`, `M4`)

* **Firewall & remote diagnosis (`M3`):** Firewall on with no inbound ports. SSH server off by default (opt-in listening on WireGuard/Tailscale interfaces only, keys only). Safe Magic SysRq subset (`sync`, `remount-ro`, `reboot`) enabled for frozen-session diagnostics alongside persistent `journald` (capped at `32M` runtime / `128M` disk in `modules/system/memory.nix`).
* **Multi-VPN alternatives (`D0014`):** `networking.vpnAlternatives` provides `wg-quick` (WireGuard primary), `tailscaled` (Tailscale secondary fallback, `autostart = false`), and `openvpn` + `update-systemd-resolved` (tertiary fallback), switched mutually-exclusively via `vpn-switch`. All VPN daemons remain stopped at idle (`D0015`/`D0017`). `systemd-resolved` handles split DNS cleanly.
* **Storage, LUKS2 & ESP (`D2`, `D4`, `M1`):** Full-disk encryption with LUKS2 + Btrfs (`compress=zstd`, `noatime`, `@` subvolume; ext4 documented fallback) and a **`>= 1 GiB` FAT32 `/boot` ESP** (`hosts/t14/default.nix`). Filesystems mount by label (`cryptroot`, `ESP`, `nixos`).
* **Count-based GC & traceability (`B2`):** Retain the last **5–8 generations** by count (never age-based `--delete-older-than` deletion that wipes rollback targets), rewrite the Limine/GRUB boot menu after GC, verify every listed generation path exists, and label entries with `system.configurationRevision` short commit SHA. Every generation includes a **theme-free recovery `specialisation`** (`B4`) and an on-system TTY recovery runbook.
* **Pre-install capture (`B5`, `D13`):** Before touching any physical disk on T14, complete hardware discovery, migrate `tpass` -> KeePassXC, image the existing disk to external SSD, verify restore on another host, and record owner sign-off. Primary backups use encrypted **`restic`** to the NAS over WireGuard plus periodic external SSD snapshots (excluding Nix store and caches). Omen 15 wipe vs dual-boot is decided during Omen discovery.
* **Home Manager safety (`M4`):** Set `home-manager.backupFileExtension`; any nonzero activation exit fails fast and checks `systemctl --failed` and `systemctl --user --failed`.
* **Secrets & unfree (`D9`):** Unfree allow-list restricted to NVIDIA drivers on Omen 15; secrets stay out of Git and `/nix/store`.

## 11. Testing & Verification Route (`B6`, `D0016`, `D0017`)

Each level proves only what it says (emulated vs native hardware claims are never conflated):

| Level | Check | Proves | Where it runs |
| --- | --- | --- | --- |
| 0 | `tools/check_size.py`, `tools/check_policy.py`, `tests/`, `build.py --check` | Size/policy gates (`<= 65,536 B`), unit tests, offline library sync | Mac host |
| 1 | `nix flake check --no-build --no-write-lock-file` | Locked flake & all 6 `nixosConfigurations` evaluate | Single shared HVF QEMU NixOS VM (`D0016`) |
| 2–3 | Single-VM boot, Limine + recovery `specialisation`, stand-in assets, Niri idle + active MiB RAM & 4-pillar gate (`D0017`–`D0018`), `vpn-switch` | Full 4-pillar acceptance, exact KH Quickshell UI, MiB budgets on `aarch64` | Single shared HVF QEMU NixOS VM (`/tmp/dotfiles-nixos-vm/`, cleaned up after every session) |
| 4 | Native `x86_64-linux` closure build & live USB test (`t14-niri`) | Real `x86_64` closure & drivers before wiping disk | ThinkPad T14 live USB + external SSD store (`B6`) |
| 5 | Physical acceptance: iGPU, Wi-Fi, sleep, battery, T14 MiB idle/active RAM | Real hardware acceptance | ThinkPad T14, then HP Omen 15 (authorized) |

## 12. Maintenance

1. On a branch: `nix flake update`, `nix flake check`, and single-VM verification (`D0016` cleanup after every session).
2. Inspect closure diffs with `nix store diff-closures` / `nvd` and fail on deprecation warnings (`M23`).
3. On physical hosts (authorized only): `nixos-rebuild test`, then `nixos-rebuild boot` / `switch`.
4. Roll back via `nixos-rebuild switch --rollback` or Limine/GRUB boot menu generation entry (or theme-free recovery `specialisation`).
5. Run count-based GC (`+5` to `+8` generations) + `nix-store --optimise` and verify boot menu entries afterward.

## 13. Roadmap (`B7`, Design-Before-Build Gate)

| Phase | Gate / Deliverable | Needs |
| --- | --- | --- |
| **Design Gate (2026-12-04)** | Complete Architecture (`B1`–`B7`/`M1`–`M24`), Exact KH Visual Design (`kingdom-hearts-visual-design.md`), Lowest-Possible MiB Idle/Active Budgets (`D0017`), `D18 = Niri` + Non-Negotiable 4-Pillar Gate (`D0018`), Cross-Agent Rules (`D0016`–`D0018`) | **Approved by owner (2026-12-04)** |
| **Vertical Slice (Phase 10)** | Exact KH Light/Dark theme + Quickshell + Niri (`D18`) + `foot` (`OpenMono Nerd Font`) + single-VM MiB idle/active & 4-pillar verification | Design Gate approved; single VM (`D0016`) |
| **Boot/Login/Assets** | `recollection.json` manifest + stand-in pack (`B1`), Limine + Plymouth + SDDM Light KH theme + recovery `specialisation` (`B4`) | Owner ZIP/art on real hosts |
| **T14 Capture & Discovery** | Live USB hardware discovery (`hosts/t14/hardware.nix`), `x86_64` native closure build (`B6`), full disk image + verified restore (`B5`) | Owner at T14 |
| **T14 Physical Install** | Authorized encrypted LUKS2 + Btrfs install & physical MiB acceptance | Explicit owner authorization |
| **Omen 15 & Profiles** | Omen discovery (wipe vs dual-boot), NVIDIA PRIME, opt-in profiles | Explicit owner authorization |
| **Library Track (Parallel)** | Decoupled user package, static -> interactive practice (`B3`), Transmission Lines + Smith Chart (`D17`) | Independent of OS critical path |

## 14. Decisions Status (`D1`–`D18` Confirmed)

| # | Decision | Status / Selection | Authority |
| --- | --- | --- | --- |
| D1 | Desktop shell / bar | **Confirmed:** Quickshell + QML unified Kingdom Hearts runtime | Constitution §2 |
| D2 | Bootloader | **Confirmed:** Limine + theme-free recovery `specialisation` (`>= 1 GiB` ESP); GRUB fallback | Decision 0013 / 0017 |
| D3 | Release channel | **Confirmed:** Locked `nixos-unstable` (evaluate `26.11` base option when released) | Decision 0017 |
| D4 | Storage & encryption | **Confirmed:** LUKS2 + Btrfs (`compress=zstd`); ext4 fallback | Decision 0013 / 0017 |
| D5 | Mac QEMU evaluation route | **Confirmed:** Single shared HVF QEMU NixOS VM (`/tmp/dotfiles-nixos-vm/`, cleanup after every session) + T14 live USB for `x86_64` | Decision 0013 / 0016 / 0017 |
| D6 | Terminal & font | **Confirmed:** `foot` only + **OpenMono Nerd Font / Symbols Nerd Font Mono** | Decision 0017 |
| D7 | Neovim plugins | **Confirmed:** Offline Nixpkgs-managed plugins + Treesitter grammars (`mini.base16` KH palette) | Decision 0017 |
| D8 | Secrets & login | **Confirmed:** KeePassXC (`.kdbx`, sole Secret Service provider), max 2 boot prompts, optional sudo/lock fingerprint | Decision 0017 |
| D9 | Unfree allow-list | **Confirmed:** NVIDIA driver on Omen 15 only | Decision 0017 |
| D10 | Install order | **Confirmed:** ThinkPad T14 Gen 2 first, then HP Omen 15 | Decision 0017 |
| D11 | Profiles & apps | **Confirmed:** KiCad opt-in profile; no bundled chat/communication bloat | Decision 0017 |
| D12 | Practice layer priority | **Confirmed:** Decoupled parallel track (static worked answers first, then hash-pinned JS + JSON export) | Decision 0017 |
| D13 | Backup target | **Confirmed:** Encrypted `restic` to NAS over WireGuard + periodic external SSD snapshot | Decision 0017 |
| D14 | KH asset staging | **Confirmed:** Local fixed path + `system.extraDependencies` GC root + `recollection.json` stand-in pack for VM/CI | Decision 0017 |
| D15 | Browser | **Confirmed:** LibreWolf with local `file://` persistence & KH font overrides + unsigned KH theme add-on | Decision 0013 / 0017 |
| D16 | Default search engine | **Confirmed:** DuckDuckGo / Startpage | Decision 0013 / 0017 |
| D17 | Library new chapters | **Confirmed:** Transmission Lines + interactive Smith Chart first | Decision 0017 |
| D18 | Compositor (`MangoWM` vs `Niri`) | **Confirmed:** **Niri** (`pkgs.niri`) + Quickshell (`Qt6/QML`); MangoWM emergency fallback only; **Non-Negotiable 4-Pillar Gate** (zero compromises) | Decision `0018` |
