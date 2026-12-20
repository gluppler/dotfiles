# Kingdom Hearts Exact Visual Design Specification

- **Status:** Approved by owner (2026-12-04; Decisions `0017`–`0018`, `D18 = Niri`, Non-Negotiable 4-Pillar Acceptance Gate).
- **Authority:** [Constitution](../CONSTITUTION.md) §§ 2, 6, 13, 41; [Decision 0017](../decisions.md#0017--mib-range-idle--active-ram-budgets-exact-kingdom-hearts-visual-fidelity-openmono-nerd-font-terminal-typography-and-design-before-build-gate-accepted-by-owner-2026-12-04); [Decision 0018](../decisions.md#0018--compositor-selection-d18--niri-non-negotiable-4-pillar-acceptance-gate-and-design-before-build-gate-approval-accepted-by-owner-2026-12-04); [Resource Budgets](../engineering/resources.md).
- **Inspected Local References (`<primary_worktree>/kingdom-hearts/`):**
  - `Opening_Menu_KH.png` (Kingdom Hearts 1 title/menu layout)
  - `Opening_Menu_KHFM.png` (Kingdom Hearts Final Mix title/menu layout)
  - `kh-menu-reference.jpg` (Kingdom Hearts III title/menu layout, sky-blue gradient bar, watermark motifs, and lower description strip)
  - `Kingdom Hearts ReCollection/` (`Preview.png`, `Fonts/Font Info.txt`, `Fonts/`, `Detailed/`, `Minimal/`, `Sound Effects/Menu/`, `Wallpapers/`, `Read Me.txt`)

> [!IMPORTANT]
> Use the references below to carry a consistent visual system through boot, login, the active desktop, terminal and browser. Preserve readable controls and keyboard focus in every graphical profile. Compare idle and active resource use with equivalent functionality, following [Decision 0019](../decisions.md#0019--rejection-of-500-mib--384640-mib-ram-floors-and-mandate-for-kib-level-footprint-overhaul-owner-directive-2026-12-07).

## 1440p layout and scaling

The owner set 2560 × 1440 as the workstation's reference output. Use relative
CSS lengths for authored sizes, spacing, typography, borders, and breakpoints.
Use viewport or container units for the composition and `rem` or `em` for
controls and type that follow user font scaling. Use relative layouts and
font metrics for native surfaces. Pixel dimensions describe render targets,
captured images, and coordinates read from a renderer.

Review a complete 2560 × 1440 render at 1× and narrower logical viewports for
fractional display scaling. Verify focus, label legibility, smooth curve
edges and even translucent fills. Check that keyboard interaction survives
changes in logical viewport size.

The stock `niri` and `nixos` profiles target `x86_64-linux`. Use an installed
x86-64 session for live comparisons with the approved workspace image.
Use the Intel ThinkPad for final performance tuning. Record emulated x86-64
captures as functional evidence and report ThinkPad measurements separately.

Finish the workstation before returning to unrelated work. Make Tailscale
the default on-demand VPN, apply the shared theme to LibreWolf and Neovim,
and use a local Kingdom Hearts icon in Fastfetch. Validate those features
before the final size and runtime optimization passes. Compare equivalent
workloads and preserve the required behavior.

## Desktop look and feel references

Hyper Aero, ProjectNier and `space_dots` are the three base references for
Claude Code, Codex and Antigravity. Hyper Aero guides workspace composition.
ProjectNier guides shell navigation. The Golden Era theme in `space_dots`
guides terminals and application windows. The local Kingdom Hearts material
guides the Command Menu, HUD, typography, selection feedback and motion.
Use Niri and Quickshell for the desktop implementation.

**Dashboard.** Pack visible cards from the top in full dashboard order.
Hidden cards leave no empty slots. Reserve the same width for every
nonempty selection. Hiding the last card returns that space to Niri.
The Quickshell window stays transparent. The five metric cards
and the player have separate rounded edges. Use an 86% blue tint for
each card when all sections are visible and 73% for smaller selections.
Let the wallpaper show through every gap. Outline the status title to
keep it legible. Check the corners and gaps against
both the KH2FM Title and Tres Style wallpapers in the Re:Collection set.

**Media only.** Use one large square frame for every local cover.
Center and crop the artwork to fill it at the original aspect ratio.
Place the title, artist, 16 live frequency bands and controls to its
right. Use the Re:Collection Atlantica note
when the player supplies no local cover. Leave the space behind the art
transparent. Pause returns to the short card. With any other section
visible, keep the compact controls. Reduced motion retains static artwork.

**Hyper Aero.** Its desktop capture shows a navy and cyan workspace with
illuminated edges, segmented workspace and status controls, a right-side
telemetry column and clear space for windows. Use these cues for the
resting desktop. Keep persistent controls compact, place detailed status
in an on-demand panel and carry the same surface treatment through menus
and notifications. [Pinned Hyper Aero desktop capture](https://github.com/jotaperom/hyper-aero/blob/7a446d33397ba4d66351eae5315b8564efd60e62/assets/screenshots/desktop.png) ·
[Feature tour](https://github.com/jotaperom/hyper-aero/blob/7a446d33397ba4d66351eae5315b8564efd60e62/docs/en/FEATURES.md).

**ProjectNier.** Its showcase groups functions into top-level tabs with
a left-side action list, a short description and a work area where an
action has a real result. Use that hierarchy for more involved Kingdom
Hearts surfaces such as the Pause Menu, Journal and system controls.
Keep selection apparent as focus moves between areas and return focus to
the prior window on dismissal. [Pinned ProjectNier showcase](https://github.com/minthiex/NierProjectLinux/blob/2dac734bf125c6ac751a3c3cb50678b443f5dbbc/docs/showcase/poster.png) ·
[Shell overview](https://github.com/minthiex/NierProjectLinux/tree/2dac734bf125c6ac751a3c3cb50678b443f5dbbc#projectnier).

**`space_dots` (Golden Era).** Use the screenshot's distinction between
crisp terminal text and a translucent backdrop. Wallpaper
detail carries through the terminal background, and a thin edge marks the
window. Leave the reference's grain filter off throughout the desktop.
The local reference checkout is the `space_dots/`
sibling of the canonical worktree. The full-display shader bends the
screen image. The window theme and terminal config account for the
translucency. Treat those as separate design controls.
[Desktop screenshot](https://github.com/vdawg-git/space_dots/blob/c7775088bdb07824aeaaf41f25308c71b1f98996/golden%20era%20screenshot.png) ·
[Terminal configuration](https://github.com/vdawg-git/space_dots/blob/c7775088bdb07824aeaaf41f25308c71b1f98996/kitty/kitty.conf#L1-L12) ·
[Compositor theme](https://github.com/vdawg-git/space_dots/blob/c7775088bdb07824aeaaf41f25308c71b1f98996/hypr/theme.conf#L1-L39) ·
[Display shader](https://github.com/vdawg-git/space_dots/blob/c7775088bdb07824aeaaf41f25308c71b1f98996/.other/orig.frag).

| Base reference | Design principle | Application in this desktop |
| --- | --- | --- |
| Hyper Aero | Group persistent controls at the edges. Leave an open center. Use light and color to show the active surface. | Keep the workspace strip, sound deck, and telemetry in fixed regions. Give running applications the central workspace and a clear focus edge. |
| ProjectNier | Route from a top-level section through a left action list to a result. Keep the current action and exit controls visible. | Put tab, action, explanation, and result in stable positions. Show real controls in the work area and use the footer for keyboard hints and return. |
| `space_dots` | Make the whole display feel curved. Use restrained window borders, transparent terminal fills and compact Japanese labels. | Bend the wallpaper, text, window edges, and menus together. Use Japanese with kanji for primary labels. Keep commands, application names, and key names literal. |

Verify the display curvature, pointer alignment, and capture behavior
in the live Niri design. The terminal uses a 0.72 background opacity.
Keep blur and noise off. Review transparency in focused and
inactive terminal windows over both bright and dark wallpaper. Preserve
crisp text and keyboard focus when effects are reduced.

Treat the three repositories as visual references. Use the local
Re:Collection assets and shared palette for the desktop identity.

Every surface must also meet the [design quality gate](../engineering/design-quality-gate.md): purposeful motion on each state change with a reduced-motion path, 3D only where it carries information, and one composition in which every element has a job.

For mockup review, show the resting desktop, a working layout with
applications open, and an expanded shell surface with a visible keyboard
selection. Use shared edge, fill and highlight tokens and reserve the
Kingdom Hearts gold, emerald and cobalt accents for actionable states.
Check legibility over light and dark backgrounds, keyboard focus return and
layout on small displays. Use local gradients and translucent fills in the
lightweight profile. Gate richer effects behind profile selection and suspend
their work when hidden. Measure idle and active behavior with the same
keyboard functionality in each profile.

---

## 1. Dual Visual Systems

### Visual System A — Light Title-Screen System
Used for **Limine/GRUB boot menu**, **Plymouth LUKS prompt**, **SDDM login greeter**, and **LibreWolf Kingdom Hearts Start Page** (faithful to `Opening_Menu_KH.png`, `Opening_Menu_KHFM.png`, and `kh-menu-reference.jpg`):

| Token Role | Exact Value | Reference Cue |
| --- | --- | --- |
| `lightCanvas` | `#f8f9fb` | Crisp off-white title-screen canvas |
| `lightWatermark` | `#e4e9f2` (5–8% opacity) | Subtle KH crown, heart, and keyhole corner/margin motifs (`kh-menu-reference.jpg`) |
| `lightRule` | `#d2dce2` | Thin horizontal divider rule below `DEVELOPED BY` / host header |
| `lightTextActive` | `#181923` | High-contrast charcoal label for unselected/active text |
| `lightTextMuted` | `#9aa3b2` | Muted silver label for unavailable or disabled entries (`LOAD` in `Opening_Menu_KH.png`) |
| `lightSelectBarStart` | `#6ab0f3` | Left edge of KH3 luminous sky-blue horizontal highlight bar (`kh-menu-reference.jpg`) |
| `lightSelectBarMid` | `#bfe6ff` | Mid-fade of selection bar |
| `lightSelectBarEnd` | `transparent` | Right fade-out of selection bar |
| `lightCursorBevel` | `#181923` | Compact dark square/orb frame (`Opening_Menu_KH.png`) |
| `lightCursorGlow` | `#ffaa33` / `#f4cf70` | Glowing amber-gold core marker inside cursor frame |
| `lightDescStrip` | `#8ca6c8` @ 30% over `#d7e2ef` @ 88% | Centered frosted slate-blue lower description strip (`kh-menu-reference.jpg`) |

#### Boot and sign-in layout

Keep the crest left of the illustration on a pale background. At sign-in,
the amber marker and sky-blue band follow the field or action that receives
the next key. The lower strip reports login errors. Keep generation counters,
hardware names and compositor labels off the artwork.

Plymouth follows the owner's [first opening at 00:06](https://youtu.be/IM-r2hxtO8g?t=6),
[second opening at 00:23](https://youtu.be/PWPWMv3Oyrc?t=23) and
[title compilation](https://youtu.be/nr6xIF-G6ps). The sequence starts on
white. Each of the first three screens fades out before the next appears.
The two drawings move in different directions. The full composition
settles in layers. Use these landmarks for the 15-second boot window.

| Elapsed | Stock screen |
| --- | --- |
| 0–2.9 s | Center the NixOS badge and then the Re:Collection wordmark in place of the publisher cards. |
| 2.9–5 s | Show the project and art credits between two thin rules. |
| 5–9.8 s | Pan over the feet and then the faces in two separate pencil close-ups. |
| 9.8–12.4 s | Bring up the silver heart, crown and line art, then the lettering and colour. |
| After 12.4 s | Hold the title until Plymouth quits. Leave the space below the credit clear. Only real input prompts should interrupt the artwork. |

The refresh callback advances even if progress reaches 100% early. Elapsed
boot time can skip past missed frames. A shorter `workstation.khBoot.splashSeconds`
can end the sequence early. Setting `workstation.khBoot.enableIllustrationReveal = false;`
opens directly on a still title. The [launch check](../engineering/acceptance.md#plymouth-launch)
exercises both choices.

The following stills guide the title layout and optional portraits.

| Reference | What to carry over |
| --- | --- |
| [Kingdom Hearts on PS2, 00:22–00:32](https://www.youtube.com/watch?v=K8tYwfzOzNA&t=22s) | White ground, a crest on the left and a full-length figure on the right. Compare `kingdom-hearts/Opening_Menu_KH.png`. |
| [Final Mix on PS2, 01:56–02:04](https://www.youtube.com/watch?v=TJnl5iGP9zA&t=116s) | The hooded portrait stays still as selection moves. Compare `kingdom-hearts/Opening_Menu_KHFM.png`. |
| [Kingdom Hearts II, 00:35–00:46](https://www.youtube.com/watch?v=PWPWMv3Oyrc&t=35s) and [II Final Mix, 00:15–00:25](https://www.youtube.com/watch?v=Bd61A8egZX4&t=15s) | A close line drawing gives way to the full illustration in colour. |
| [HD collection selector, 00:23–00:33](https://www.youtube.com/watch?v=dvKjpvFN0eA&t=23s) | A group composition occupies the illustration side of the screen. |

The [Birth by Sleep title screen](https://images.igdb.com/igdb/image/upload/t_720p/sc8e6s.webp)
guides the blue lettering, silver heart, open sky and illustration on
the right. The Limine menu shares its crest with the optional gallery. Use the
Re:Collection assets under `kingdom-hearts/Kingdom Hearts ReCollection/`
to compare `KH Birth by Sleep Logo.png`, `Gold Crown.png` and
`Aqua's Wayfinder.png` with the pinned inputs. Keep the center clear for
the actual boot entries. Limine reverses the selected row in cobalt.

Compare the stock pair and ensemble with the KH2FM Title and Boxart
illustrations in `Wallpapers/`, and the crest with
`Detailed/Logos/Kingdom Hearts II Logo.png` in the owner's Re:Collection
checkout at `579980371785c1d382e7d38098f86667dc3a0cba`. The build uses
[Televo's pinned public art](https://github.com/Televo/kingdom-hearts-recollection/tree/3a712e83ecbb95e871109a52396d3fda8e7cc67a).
Each launch selects one composition. The earlier rotating gallery remains
available with `workstation.khBoot.splashStyle = "gallery";`. It adds
Dive to the Heart and Twilight Town KH2 from `Detailed/Worlds/No Logo Versions/`,
the progress strip and moving Wayfinder. Only the gallery rotates on progress
updates after 12 seconds.
The local-only `workstation.khBoot.usePrivateOpeningArt` option adds both
opening portraits from the owner's reference folder. Keep those originals
and any resulting initrd out of published artifacts. The [artwork limits](../engineering/sizecoding.md#boot-artwork)
apply to both sets.

A question or password prompt hides the artwork. Mask password input.
Resume the opening at the settled title. Verify prompts, Escape diagnostics, and the transition
to SDDM at boot. SDDM uses Weston for sign-in and offers restart
and power-off. The Limine recovery entry starts the multi-user target with
Plymouth and SDDM disabled.

---

### Visual System B — Dark Midnight Battle & HUD System
Used for **Quickshell Desktop Shell** (HUD Gauges, Command Menu, Shortcut Deck, Situation Command, Lock-On, Shotlock, Pause Menu, World Map), **Lock Screen (`swaylock`)**, **Terminal (`foot` + `tmux` + `Zsh`)**, **Editor (`Neovim`)**, **File Manager (`Yazi`)**, **LibreWolf Chrome**, and **GTK/Qt** (faithful to `Kingdom Hearts ReCollection/Preview.png` and `palette.nix`):

| Token Role | Hex | Usage |
| --- | --- | --- |
| `surface0` | `#10182b` | Primary deep midnight canvas / terminal background |
| `surface1` | `#18233c` | Command Menu, Pause Menu, and HUD backing panels |
| `surface2` | `#202d4a` | Inactive slots, gauge tracks, subtle checkerboard accent |
| `surface3` | `#263553` | Hovered/focused field and active tab surface |
| `border` | `#334b78` | Inactive panel border and hairline dividers |
| `textPrimary` | `#f3f1e8` | Warm cream primary text |
| `textHighlight` | `#fff5cd` | Active/focused item text |
| `textMuted` | `#8f9bb8` | Disabled / unavailable command slot text |
| `accentGold` | `#f4cf70` | Selection glow, Keyblade and crown accents |
| `accentMutedGold` | `#c5a659` | World pill outline, focused window ring, gold rules and keycap badges |
| `accentInfo` | `#76b5ed` | Selection bar, info highlights, Situation Command accent |
| `gaugeHpEmerald` | `#46d66d` | **HP Gauge** (Battery / System health) |
| `gaugeMpCobalt` | `#3b82f6` | **MP Gauge** (Available MiB RAM vs `D0017` budget) |
| `gaugeDriveCyan` | `#38bdf8` | **Drive / Focus Gauge** (CPU load / active Drive Form) |
| `stateDanger` | `#ef4444` | Critical battery / failed systemd unit / Shotlock danger |

#### Terminal 16-Color ANSI Contrast Guarantee (`Nit 14`)
The dark terminal palette on `#10182b` (`surface0`) ensures readable contrast for ANSI color 0 (`#2b395c` or `#334b78` for bright-black `#6d7ea8` rather than low-contrast `#202943` on `#10182b`), pairing cream `#f3f1e8` foreground with gold `#f4cf70`, sky `#76b5ed`, emerald `#46d66d`, and crimson `#ef4444` semantic accents.

#### Desktop HUD & Menu Anatomy (System B)
1. **Command Menu (Bottom-Left 4-Slot Vertical Stack):**
   - Anchored bottom-left matching KH1/KH2/KH3 spatial placement.
   - 4 primary slots (`Launch / Attack`, `Windows / Magic`, `Workspaces / Items`, `System / Drive`) rendered in `KHMenu.otf` with compact `Minimal/` or `Detailed/` category icon, glowing amber-gold cursor marker on the active row, horizontal sky-blue gradient bar (`#334b78 -> #76b5ed` translucent) across the focused slot, dimmed unavailable entries (`textMuted`), and a lower description strip explaining the exact action and keybind.
   - Unloaded (`Loader { active: false }`) when closed so idle Quickshell RAM stays minimal.
2. **Battle HUD Gauges (Compact Corner Unit):**
   - **HP Bar (`gaugeHpEmerald` `#46d66d`):** Battery percentage & AC/charging status (or `systemd --failed` health indicator on AC) with `KHGummi.otf` numerals.
   - **MP Bar (`gaugeMpCobalt` `#3b82f6`):** Real-time **Available MiB RAM** relative to the `D0017` MiB budget, turning amber/gold when approaching ceiling.
   - **Drive / Focus Bar (`gaugeDriveCyan` `#38bdf8` / `accentGold` `#f4cf70`):** Active Drive Form (`Engineering`, `Research`, `Focus/Minimal`, `Presentation`) + active workspace (`WS 1..9`) + `LOCKED: <window>` badge when Target Lock-On is active.
3. **Situation Command (`Δ`) Strip:**
   - Single compact strip positioned directly above the Command Menu anchor (`Super+R` to execute, `Super+Shift+R` to dismiss) showing active notification/OTP/USB/VPN/build-failure prompt with remaining TTL seconds.
4. **Pause Menu & Session Power Controls (`M10`):**
   - Triggered via `Super+Escape`: clean KH1/KH2 pause overlay offering `Lock`, `Log Out`, `Suspend`, `Reboot`, `Power Off`, and `Key Map` with explicit confirmation on destructive actions (`Log Out`, `Reboot`, `Power Off`).

---

## 2. Exact Typography & Televo Re:Collection Asset Map

The mouse pointer shows the back of a closed glove with its index finger
extended. The default pose points up-left. Links use an upright pose. Both
place the click point at the fingertip. The Quickshell selection marker
uses Televo's sideways Menu Glove. [Pointer artwork](../../theme/kingdom-hearts/pointer-glove.svg)

The desktop and greeter use a nominal cursor size of 32 logical pixels.
The pointing and grab poses ship at 32, 40, 48, and 64 pixels for 100%, 125%,
150%, and 200% scale. [Cursor package](../../theme/kingdom-hearts/menu-glove-cursor.nix)

In LibreWolf, use the open glove for movable YouTube Music playlist
and queue rows. Close it on press and drag. Preserve precision cursors
elsewhere. [Playlist check](../engineering/acceptance.md#playlist-gloves)

### Typography Stack
| Surface Role | Primary Font (Assets On) | Fallback Font (Assets Off) | Notes |
| --- | --- | --- | --- |
| **Command Menu, Tabs, Headers, Browser `userChrome` Tabs** | `KHMenu.otf` (`KHMenuBold.otf`, `KHMenuItalic.otf`, `KHMenuBoldItalic.otf`) | `Inter` | Metric spacing per `Font Info.txt` |
| **HUD Numerals, Gauges, Timers, Counters** | `KHGummi.otf` | `OpenMono Nerd Font` | Tabular alignment |
| **Bootloader / SDDM / Start Page Display Titles** | `KHTitle.otf` | `Inter` Bold | Display headings only |
| **Diagnostic / Target Lock / Debug Badges** | `KHData.otf` | `OpenMono Nerd Font` | Datascape telemetry look |
| **Optional Decorative Crests / Dividers** | `KHScala.otf` / `KHScalaScript.otf` | Vector SVG | Never used for body text |
| **Terminal (`foot`), `tmux`, `Neovim`, `Yazi`, Code, Logs** | **OpenMono Nerd + Symbols Nerd Font Mono** | Inconsolata for text and Symbols Nerd Font Mono for icons | **Mandatory owner requirement (`D0017`)** |
| **Dense UI Body, Forms, KiCad, Settings, Offline Library** | `Inter` | `DejaVu Sans` | Preserves legibility (`Nit 13`) |

Home Manager installs the four OpenMono Nerd 1.001 desktop styles from the
hash-pinned [upstream release](https://github.com/anomalyco/openmono/releases/tag/v1.001).
The OpenMono font uses SIL OFL 1.1. The notice credits Renzhi Li (2015–2026),
Ahmed Hatem (2025), and Anomaly (2026), with no Reserved Font Name for
OpenMono. The release archive also lists 16 icon sets in `NERD-FONTS.md`
under OFL-1.1, Apache-2.0, Bitstream Vera, CC-BY-4.0, MIT, and Unlicense.
Its Pomicons notice reserves the name Pomicons. The package installs
`OFL.txt`, `NERD-FONTS.md`, and all 16 notices under
`share/doc/openmono-nerd/`. [OpenMono licence](https://github.com/anomalyco/openmono/blob/v1.001/OFL.txt)

The installed package has a 13 MiB cap. Fontconfig prefers OpenMono Nerd for
monospace text, followed by Inconsolata and Noto Sans Mono CJK JP for
[Japanese forms](../engineering/acceptance.md#japanese-forms-in-the-terminal).
Foot lists Symbols Nerd Font Mono separately for glyphs absent from its text font.

The nine local Re:Collection OTFs have proportional ASCII advances.
`KHData.otf` covers all 95 printable ASCII characters across 25 advance
widths and lacks the 19 tested box-drawing, block and arrow glyphs.
Before replacing the terminal font, verify one-cell ASCII and symbol
alignment, two-cell Japanese alignment, and the existing Re:Collection
Yazi icons in the installed `foot`, `tmux`, Neovim and Yazi session.
[Televo Re:Collection fonts](https://github.com/Televo/kingdom-hearts-recollection/tree/3a712e83ecbb95e871109a52396d3fda8e7cc67a/Fonts)

A local ASCII prototype centers the original `KHData.otf` outlines in a
fixed 868-unit cell on a 1000-unit em. All 95 printable ASCII glyphs fit.
Fontconfig reports monospace spacing, and the contour comparison confirms
that each point moved only with its glyph's horizontal translation and
normal coordinate rounding. The ASCII-only OTF was 10,764 bytes. Its
fixed cell is wider than many original glyphs. The local report is
`daily-driver-state/validation/khdata-terminal-cell-metrics.json` under the
shared Git directory.

On the ThinkPad at 1440p and 100% scale, an 868-unit KHData trial reduced
the terminal from 282 columns to 195. Local 600-unit trials of KHData
and KHMenu preserved the grid by narrowing wide glyphs. KHData used small
capitals for lowercase text. In KHMenu, `I` and `l` looked alike, as did
`0` and `O`. Both trials relied on the existing symbol and language
fallbacks. Keep the stock fonts until code, filenames and terminal
symbols remain distinguishable at all supported scales.

### Icon Families (`Kingdom Hearts ReCollection/`)
- **Lightweight Profile (Default for MiB-Strict Target):** `Minimal/` (`Chess Pieces`, `Config`, `Forms`, `Key Items`, `Magic`, `Summons`, `Worlds`) — smaller PNG/SVG textures, lower GPU/VRAM footprint.
- **Balanced & Cinematic Profiles:** `Detailed/` (`Config`, `Forms`, `Key Items`, `Logos`, `Magic`, `Summons`, `Worlds`).
- **Asset-Free Profile (VM / CI Tests):** Crisp inline QML vector shapes (crown, heart, diamond cursor, target reticle) using `palette.nix` colors so automated tests require zero copyrighted assets.

### Event Audio Map (`Sound Effects/Menu/`)
All desktop UI sounds play on a **dedicated PipeWire/libcanberra stream** with a single mute/Do-Not-Disturb keybind (`Super+N` / HUD toggle). **Terminal bell is strictly visual-only** (`Nit 12`: Zsh tab-completion must never trigger `Menu Denied.wav`).

| Desktop Event | Exact Re:Collection File |
| --- | --- |
| Session login / unlock | `Sound Effects/Menu/Title Screen Start.wav` |
| Command / Pause Menu open | `Sound Effects/Menu/Menu Open.wav` |
| Command / Pause Menu close / cancel | `Sound Effects/Menu/Menu Close.wav` |
| Cursor / focus row move | `Sound Effects/Menu/Menu Move.wav` (or `Title Screen Move.wav` on SDDM) |
| Confirm / launch / select | `Sound Effects/Menu/Menu Select.wav` |
| Unavailable action / failed dispatch | `Sound Effects/Menu/Menu Denied.wav` |
| Snapshot / backup / checkpoint saved | `Sound Effects/Menu/Save Point.wav` |
| Notification / Situation Command arrival | `Sound Effects/Menu/Information.wav` |
| VPN / service toggle (`vpn-switch`) | `Sound Effects/Menu/Computer On.wav` / `Computer Off.wav` |

### Wallpapers (`Wallpapers/`) & Runtime Overrides (`M11`)
- Match the 18 images in `kingdom-hearts/Kingdom Hearts ReCollection/Wallpapers/`. Keep KH2FM Title as the default, Boxart second, then Style and Rando variants of Classic, ReMix, Dream Drop, Sleep, Tres, Anniversary, Elaborate and Melody.
- Preserve the 4000 × 2400 originals. Decode to the physical output size with the same aspect crop and tint in preview and on the desktop.
- Enter through Pause → Display → Wallpaper. Start on Desktop. Use `T` or either target button to switch between Desktop and Lock screen. Preview one image over Pause, restore the same row on cancel and close Pause on confirmation.
- The owner approved independent lock wallpaper selection on 17 December 2026. Keep one known key per target. A personal image belongs only to the desktop. Keep the localized lock crest, input hints, clock, unlock flow, sign-in and boot choices unchanged.
- Active wallpaper, monitor arrangement, and `Lightweight` / `Balanced` / `Cinematic` visual profile live in a **writable user override include** so changes apply immediately without `nixos-rebuild`.

### Asset Lifecycle & Stand-In Pack (`B1`)
1. Commit `theme/kingdom-hearts/recollection.json` (hashes, sizes, source paths — zero copyrighted bytes in Git).
2. On real hosts (`t14`, `omen15`), stage `Kingdom-Hearts-ReCollection.zip` and Square Enix screenshots in a fixed local path and pin their Nix store outputs with `system.extraDependencies` so garbage collection never deletes them.
3. For automated VM/CI checks, generate a deterministic **stand-in pack** (free placeholder fonts, silent WAV stubs, solid-color PNGs matching `recollection.json`) so the assets-on Nix derivation path is tested on every CI/VM run without copyrighted files.
4. Provide an emergency `khAssets.enable = false` per-host switch that builds a complete palette-only system.

---

## 3. Cohesive Surface Matrix & MiB-Strict Engineering Rules

| Surface | Visual System | Typography | MiB Memory Rule |
| --- | --- | --- | --- |
| **Limine / GRUB** | System A (Light) | `KHMenu` / `KHTitle` | Static pre-scaled bitmap; theme-free recovery entry included |
| **Plymouth (LUKS)** | System A (Light) | `KHMenu` | Minimal framebuffer script; `Esc` falls back to text |
| **SDDM Greeter** | System A (Light) | `KHTitle` heading, `KHData` controls with `Datascape JP` fallback | Standalone lightweight compositor; zero background animations |
| **Niri** | System B (Dark) | `accentMutedGold` for focus and `border` for inactive windows | The focused frame uses the World pill colour on all four edges. True fullscreen has no frame. |
| **Quickshell UI** | System B (Dark) | `KHMenu`, `KHGummi`, `KHData`, `Inter` | Single QML process; `Loader { active: false }` when overlays closed; zero polling |
| **Lock Screen (`swaylock-effects`)** | System B (Dark) | `KHTitle` + `KHData` + `Datascape JP` | Pre-rendered Re:Collection backdrop + live clock medallion (`ext-session-lock-v1`); exits cleanly on unlock |
| **Terminal (`foot` + `tmux` + `Zsh`)** | System B (Dark) | **OpenMono Nerd Font + Symbols Nerd Font Mono** | `foot` single-instance/lightweight client; visual bell; fast Zsh prompt (`hyperfine`) |
| **Neovim + Yazi** | System B (Dark) | **OpenMono Nerd Font + Symbols Nerd Font Mono** | Nixpkgs-managed plugins/grammars (no Mason/background updaters); mini.base16 KH palette |
| **LibreWolf** | System B chrome + System A Start Page | `KHMenu` tabs + `Inter` web body | Unsigned local KH theme add-on + minimal `userChrome.css`; local `file://` overrides |
| **Offline Library (`library/`)** | Jon's Arm clean layout + KH portal | `Inter` + monospace | Decoupled from OS generations; KH portal links all top-level `*-reference/` shelves |
