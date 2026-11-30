# Historical configuration audit

* **Date:** 2026-12-01
* **Author:** gluppler, prepared by Claude (Elephant)
* **Status:** First pass. Codex has not reviewed this audit yet (no Codex usage available until 2026-12-04).

## Method and limits

The audit was read-only. Nothing in the older projects was changed, moved or
deleted. Inputs, all under `/Users/gluppler/Downloads/dotfiles-project/`:

| Project | State when read | Platform and stack |
| --- | --- | --- |
| `linux-dotfiles` | HEAD `2a38a67`; tracked files modified; `desktop/` and `commands.sh` untracked | Linux From Scratch (LFS/BLFS/SLFS) installer; Hyprland desktop with a Kingdom Hearts theme |
| `freebsd-dotfiles` | HEAD `564b83f`; 15 docs and several installer scripts modified; two generator files untracked | FreeBSD 15.1; dwl, foot, qutebrowser, oksh, vis, abduco/dvtm |
| `openbsd-dotfiles` | HEAD `aac8eab`; `PLANS.md`, `assets/`, `build.sh` untracked | OpenBSD 8.0; dwm, dmenu, st, surf, oksh, vis |
| `archived/freebsd-dotfiles` | Older FreeBSD X11 project | dwm, st, Zsh, tmux, Neovim with LazyVim |
| `space_dots` | Third-party competition rice ("Golden Era"); its README says it recreates the look, not real dotfiles | Hyprland, Waybar, anyrun, kitty |

Skipped: build output (`.build/`, 4.7 GB in freebsd-dotfiles), the cached LFS
books (`.guides/`), the Kingdom Hearts image, sound and font files (read only
for licensing), shell history and anything credential-like. Shell files were
printed with credential-like lines masked; none were found.

## The main finding: why the earlier projects stalled

None of the earlier projects became a working daily driver. Each one spent its
effort building an installer and package pipeline instead of a desktop:

| Project | Evidence | Outcome |
| --- | --- | --- |
| freebsd-dotfiles | 14,709 lines of installer scripts and tests (46 scripts); 3,114 lines of desktop helper scripts (`bin/nostromo-*`); a 6,758-line Bluetooth LE keyboard daemon written in C (`blehid/`); locally built package variants with a custom approval policy | "First reboot, login and hardware acceptance are still pending" (`README.md`). `docs/PLANS.md` records a chain of stops in package stages (Python, libxslt, ffmpeg, fcitx5) |
| openbsd-dotfiles | 2,771 lines of install and build scripts; a GNU-avoidance policy with patched sources | Superseded by the FreeBSD project before acceptance (`freebsd-dotfiles/docs/PLANS.md` line 3) |
| linux-dotfiles | Builds the whole OS from the LFS books; `WORK.md` shows two of ten items done | No compiled system or boot yet (`WORK.md`) |

The lesson for this project: package building, dependency resolution,
rollback and install ordering are exactly what Nix and NixOS already provide.
This project must not grow its own installer, package policy, build pipeline
or helper-script layer. Where a helper script is tempting, the first question
is which NixOS or Home Manager option already does it.

## What worked and is worth keeping

* **Kingdom Hearts desktop design** (`linux-dotfiles/desktop/`). The owner chose it (charter amendment A1). It is small: one palette used in seven files, about 60 lines of Hyprland config, and asset mappings in `recollection.json`.
* **Offline reference library** (freebsd-dotfiles). Already imported into `library/` (amendment A2). The electronics guide's `build.py --check` passes after the move. Its quizzes, tests and exams were never finished; see the next section.
* **The review loop** in `linux-dotfiles/AGENTS.md`: one item per iteration, an acceptance check written down first, a fresh Goldfish trying to disprove it, and a record of evidence. It matches EGM and this charter.
* **Evidence discipline** in freebsd-dotfiles `docs/VALIDATION.md`: exact commands, results and the host they ran on. The volume of its tests was the problem, not the habit.
* **Shell, tmux and Neovim workflows** from the archived FreeBSD project: XDG paths, Zsh history settings, fzf and zoxide, tmux pane keys, and LazyVim with a few extras.
* **Hardware notes for the T14** (`openbsd-dotfiles/docs/HARDWARE.md`, `FIRMWARE.md`): i5-1135G7, 2 TB WD SN850X NVMe, BIOS settings. They also record an unresolved conflict between 16 GB and 24 GB of RAM.
* **Conservative SSH client defaults** (`openbsd-dotfiles/system/ssh_config`): no agent or X11 forwarding, keys only, `IdentitiesOnly yes`.

## The electronics guide's quizzes, tests and exams: not finished

The owner asked for quizzes, tests and exams in the offline guide (charter
amendment A3). The work stopped partway:

| Part | State | Evidence |
| --- | --- | --- |
| Page script: answer checking with tolerances, hints, timed exams that keep hints and solutions shut until the attempt ends, scores, live calculators, progress saved in the browser, a progress summary on the contents page, a reset | Written, never committed, never loaded by any page | `library/electronics-src/runtime.js` (547 lines; the source checkout listed it as untracked) |
| Shared arithmetic so the equation shown, the value computed in Python and the calculator in the page agree | Written, never committed, not imported by any chapter | `library/electronics-src/expr.py` (467 lines); `grep` finds no `import expr` |
| Page builder support (emitting quiz forms, exam sections, calculators, the script tag) | Not started | `page.py` and `build.py` contain no `script`, `quiz`, `exam` or `answer` |
| Questions, worked answers, hints and exams for the 13 chapters | Not written | The generated HTML has no question forms; the one "Exam" match is the word "Example" in a table |
| Earlier acceptance rule "running no scripts and loading nothing" | Conflicts with the script | `freebsd-dotfiles/docs/VALIDATION.md` line 349. `runtime.js` itself says a page must still work without it, which is the rule to keep |

Class: **Retain** and finish, as its own work item. It is independent of the
NixOS work and can proceed in parallel once approved.

## Component classification

Classes: **Retain**, **Simplify**, **Replace**, **Optional**, **Remove**,
**Clarify** (requires the owner's decision). "Remove" means it is not carried
into this repository; the original stays where it is.

### Desktop and theme (source: linux-dotfiles `desktop/`, amendment A1)

| Component | Evidence | Class | NixOS destination and notes |
| --- | --- | --- | --- |
| Palette (navy `#10182b`/`#18233c`, cream `#f3f1e8`, gold `#f4cf70`, blue `#76b5ed`, ...) | Repeated in `foot.ini`, `gtk.css`, `wofi.css`, `dunstrc`, `userChrome.css`, `hyprland.lua` | Retain, Simplify | One theme file; every program reads its colours from it. Today the same hex values are copied into seven files |
| Hyprland settings and binds | `hyprland.lua` (Lua format, Hyprland 0.55 or later) | Retain | Home Manager Hyprland module. Whether it writes Lua or the older format at the pinned release must be checked |
| foot terminal and colours | `foot.ini` | Retain | `programs.foot` in Home Manager |
| Wofi launcher | `wofi.css`, Super+Space | Retain | `programs.wofi`. Wofi gets little upstream development; fine to keep, noted as a risk |
| dunst notifications and sound hook | `dunstrc`, `kingdom-notification` | Retain | `services.dunst` |
| xfce4-panel as the status bar | `hyprland.lua` start hook | Clarify | An X11-era panel on Hyprland: no Hyprland workspace display, and the Xfce package set is being reorganised in NixOS 26.11. Waybar is the usual Hyprland bar and takes the same CSS colours |
| Thunar file manager | Super+E | Retain | Top-level `thunar` package (the `xfce.*` scope is being removed in 26.11) |
| Firefox ESR with `userChrome.css`, launched by a wrapper that copies files into a profile | `kingdom-firefox`, `userChrome.css` | Simplify | `programs.firefox` profile with `userChrome` set declaratively; no wrapper script |
| GTK colours | `gtk.css` | Retain | Home Manager `gtk` settings with CSS from the theme |
| Qt appearance | Not configured in the source | Clarify | Needs a choice so Qt apps match (the SDDM greeter is themed separately) |
| SDDM greeter (QML) with menu sounds | `Main.qml`, `MenuSounds.qml`, `check-greeter.py` | Retain | `services.displayManager.sddm` with a theme package built from the QML |
| Plymouth boot splash | `kingdom-hearts.plymouth`, `.script` | Retain | `boot.plymouth` with a theme package |
| GRUB boot menu theme | `grub-theme.txt`, `grub-menu.cfg` | Clarify | Needs GRUB. Lanzaboote (Secure Boot on NixOS) needs systemd-boot, which cannot be themed. Pick one |
| Glove cursor, icon mapping, event sounds | `artwork.py`, `recollection.json`, `index.sound-theme` | Retain | Built by a Nix derivation from the owner's own Re:Collection ZIP. Never committed (see licensing) |
| Asset staging and checks | `stage.py`, `check-theme.py`, `check-greeter.py` | Simplify | The same Python work runs inside a Nix build; the checks become Nix tests |
| Lock, idle, wallpaper, screenshots, clipboard, polkit agent, network/Bluetooth/battery controls | Absent from the source design | Clarify | Must be added for a complete session (charter section 12). The proposal suggests the smallest set |
| LFS/BLFS/SLFS installer, book cache, ABI probe | `install.sh`, `guides.sh`, `books.lock`, `.guides/` | Remove | Replaced by NixOS. Kept in the old repository as history |

### Shell, terminal and editor

| Component | Evidence | Class | NixOS destination and notes |
| --- | --- | --- | --- |
| Zsh: XDG paths, history (10k, shared, ignore dups/space), emacs keys, completion cache in XDG cache | `archived/freebsd-dotfiles/home/.zshenv`, `.zshrc` | Retain | `programs.zsh` in Home Manager |
| fzf and zoxide shell hooks | `.zshrc` | Retain | `programs.fzf`, `programs.zoxide` |
| zsh-autosuggestions and syntax highlighting | `.zshrc` (sourced from FreeBSD paths) | Retain | Home Manager options; no plugin manager |
| Hard-coded FreeBSD paths and tools: `/usr/local/llvm21/bin`, `ls -G`, `xclip`, `BROWSER=librewolf`, `TERMINAL=st` | `.zshenv`, `.zshrc`, `.tmux.conf` | Replace | Nix-managed PATH; `wl-copy`; `firefox-esr`; `foot` |
| Desktop autostart from `.zprofile` on `ttyv0` | `.zprofile` | Replace | SDDM starts the session |
| Prompt | `.zshrc` (red Nostromo colours) | Replace | Same layout, KH colours from the theme |
| tmux: vi copy mode, `|`/`-` splits in the current directory, `hjkl` panes, popups for lazygit and project picker | `.tmux.conf` | Retain | `programs.tmux`; colours from the theme; copy through `wl-copy` |
| `tmux-project` picker | Referenced, script not audited | Clarify | Keep only if the owner still uses it |
| Neovim with LazyVim (+ harpoon2, mini-surround, DAP) | `archived/.../nvim/lua/config/lazy.lua` | Retain | LazyVim downloads plugins at runtime, so it is not fully reproducible. See the proposal for the trade-off |
| Nostromo Neovim colour scheme and orb dashboard | `nvim/colors/nostromo.lua`, `lua/config/orb.lua` | Replace | KH colours from the theme |
| FreeBSD-specific Neovim plugin file | `lua/plugins/freebsd.lua` | Remove | |
| Alacritty | Listed in the charter; no Alacritty config exists in any audited project | Clarify | The A1 design uses foot. Keeping two terminals goes against charter section 21 |
| Fastfetch | `openbsd-dotfiles/home/.config/fastfetch/config.jsonc`, `space_dots/fastfetch` | Retain | `programs.fastfetch`; KH colours |
| Git, lazygit | lazygit config in archived project; no Git config found | Retain | `programs.git`, `programs.lazygit`; identity supplied per user, not committed |
| SSH client defaults | `openbsd-dotfiles/system/ssh_config` | Retain | `programs.ssh` matchBlocks `*`; keys stay outside the repository |
| oksh, vis, abduco/dvtm, vis-lspc | freebsd and openbsd projects | Remove | Superseded by Zsh, Neovim and tmux |

### Applications and services from the FreeBSD project

| Component | Evidence | Class | Notes |
| --- | --- | --- | --- |
| dwl, dwlb, fuzzel, gtklock, qutebrowser, zathura menus | freebsd-dotfiles program folders | Remove | Superseded by the A1 design |
| `nostromo-*` helpers (wifi, bluetooth, audio, display, power, lock, screenshot, clipboard, vpn, wallpaper, ...) | `bin/` (3,114 lines) | Replace | Standard components: NetworkManager, BlueZ, PipeWire with `wpctl`, hypridle and hyprlock, grim and slurp, wl-clipboard |
| `blehid` Bluetooth LE keyboard daemon | `blehid/` (6,758 lines of C) | Remove | It filled a FreeBSD gap. Linux BlueZ handles Bluetooth LE keyboards natively |
| `mdo` privilege model and ACPI helpers | `docs/AUTHENTICATION.md` | Replace | sudo for the admin user, polkit for desktop actions |
| tpass password store wrapper | `tpass/`, `bin/pass` | Clarify | Password manager choice is open |
| WireGuard | `bin/nostromo-vpn`, `docs/WIREGUARD.md` | Optional | NetworkManager or `networking.wg-quick` profile; keys never in the store |
| Zephyr and bare-metal toolchain wrappers | `embedded/`, `bin/nostromo-zephyr` | Optional | A project dev shell, not global packages |
| Rust, Go, LLVM, uv wrappers | `bin/cargo`, `bin/go`, `rustup/` | Replace | Per-project Nix dev shells |
| Fonts: Michroma, Azeret Mono | `fonts/` | Remove | Superseded by A1 typography (KH Menu fonts plus a monospace font) |
| Package policy, ports pins, variant builds | `.install/packages*`, `ports.lock` | Remove | Nix and `flake.lock` replace them |
| Offline library | `docs/electronics`, `docs/reference`, `docs/secret-knowledge`, `doc-*` pins | Retain | Done: `library/` |
| `nostromo-docs` reader | `bin/nostromo-docs` (710 lines), man page | Remove | Owner: "you dont need the nostromo-reader" |
| T14 firmware and hardware notes | `openbsd-dotfiles/docs/FIRMWARE.md`, `HARDWARE.md` | Retain | Input to the T14 hardware discovery checklist |

### Hardware assumptions found

| Assumption | Where | Class |
| --- | --- | --- |
| Single target: ThinkPad T14 Gen 2 Intel, Iris Xe, 16 GB | All three projects | Replace: per-host modules; T14 is one host of several |
| RAM 16 GB vs 24 GB | `openbsd-dotfiles/README.md` | Clarify on the machine (`dmidecode`, `free`) |
| `-j2` compile jobs tuned for 16 GB | `linux-dotfiles/README.md` | Remove: Nix sets `max-jobs` and `cores` per host |
| Hostname `nostromo`, user `gluppler` | openbsd and freebsd READMEs | Replace: host and user are parameters of each host file, never in shared modules |

## Licensing findings that affect the design

* **Re:Collection** (`linux-dotfiles/kingdom-hearts/.../Read Me.txt`): free fan archive by Televo. It has no formal license. Credit is requested but not required. Many icons are derived from Square Enix games.
* **Sound effects** (78 WAV files): very likely taken from the games (Square Enix copyright).
* **Final Mix wordmark and KH2 title art**: Square Enix artwork.
* **Consequence:** the remote is `github.com/gluppler/dotfiles`. None of these files may be committed. They must reach the Nix store from a local file the owner supplies, and must not be pushed to a public binary cache.
* **Offline library pins**: several documents are for personal use only (POSIX HTML, Feedback Systems, Murray-Li-Sastry). Same rule: fetch locally, never commit, never publish a cache containing them.

## Duplicates and conflicts to resolve

* Terminals: foot (A1) and Alacritty (charter section 14). Keep one.
* Launchers: Wofi (A1); fuzzel and dmenu (older projects). Keep Wofi.
* Bars: xfce4-panel (A1) or Waybar. Keep one.
* Editors: Neovim with LazyVim (archived project) and vis (later projects). Keep Neovim.
* Shells: Zsh (archived) and oksh (later). Keep Zsh.
* Boot styling: GRUB theme (A1) or Secure Boot through lanzaboote. Both cannot hold.

## Requires clarification (collected)

1. Status bar: keep xfce4-panel or replace with Waybar.
2. Boot: GRUB with the KH theme, or systemd-boot with Secure Boot (lanzaboote).
3. Terminal: foot only, or also Alacritty.
4. LazyVim: accept runtime plugin downloads, or pin plugins through Nix.
5. Password manager.
6. Whether `tmux-project` is still used.
7. T14 RAM size (measured on the machine during hardware discovery).
