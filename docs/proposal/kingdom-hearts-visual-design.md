# Kingdom Hearts Exact Visual Design Specification

- **Status:** Approved by owner (2026-12-04; Decisions `0017`–`0018`, `D18 = Niri`, Non-Negotiable 4-Pillar Acceptance Gate).
- **Authority:** [Constitution](../CONSTITUTION.md) §§ 2, 6, 13, 41; [Decision 0017](../decisions.md#0017--mib-range-idle--active-ram-budgets-exact-kingdom-hearts-visual-fidelity-openmono-nerd-font-terminal-typography-and-design-before-build-gate-accepted-by-owner-2026-12-04); [Decision 0018](../decisions.md#0018--compositor-selection-d18--niri-non-negotiable-4-pillar-acceptance-gate-and-design-before-build-gate-approval-accepted-by-owner-2026-12-04); [Resource Budgets](../engineering/resources.md).
- **Inspected Local References (`<primary_worktree>/kingdom-hearts/`):**
  - `Opening_Menu_KH.png` (Kingdom Hearts 1 title/menu layout)
  - `Opening_Menu_KHFM.png` (Kingdom Hearts Final Mix title/menu layout)
  - `kh-menu-reference.jpg` (Kingdom Hearts III title/menu layout, sky-blue gradient bar, watermark motifs, and lower description strip)
  - `Kingdom Hearts ReCollection/` (`Preview.png`, `Fonts/Font Info.txt`, `Fonts/`, `Detailed/`, `Minimal/`, `Sound Effects/Menu/`, `Wallpapers/`, `Read Me.txt`)

> [!IMPORTANT]
> Generic dark rectangles using fallback `Inter` typography do **not** satisfy this specification. Every boot, login, desktop, terminal, browser, and shell surface must match the exact reference geometry, dual Light/Dark color systems, cursor treatments, gauges, typography, and audio cues below while remaining strictly within the **MiB-range** idle (`<= 384 MiB` target, `< 512 MiB` ceiling) and core-active (`<= 640 MiB` target, `< 900 MiB` ceiling) RAM budgets.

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

#### Layout Rules (System A)
- **Asymmetric Title Composition:** Left-column upper title crest (`KHTitle.otf` or clean vector crown/heart fallback when `kingdom-hearts/` assets are off), thin horizontal rule (`lightRule`) with small tracked uppercase caption (`KHMenu.otf`), vertical left-aligned menu stack, and right-anchored character/keyblade illustration (pre-scaled to panel resolution when asset pack is enabled; minimalist geometric crest when asset-free).
- **Active Row & Cursor:** Compact glowing amber-gold square/orb marker (`lightCursorGlow` inside `lightCursorBevel`) on the left edge + horizontal sky-blue-to-transparent gradient highlight bar (`lightSelectBarStart -> lightSelectBarEnd`). Text on the active KH3-style bar renders in crisp `#ffffff` (`textShadow` subtle) or `#181923` depending on bar opacity so contrast always exceeds `>= 4.5:1`.
- **Lower Description Strip:** Centered bottom frosted slate-blue strip (`lightDescStrip`) displaying the selected generation commit SHA, boot mode, or login status/error message.
- **Diagnostics & Recovery (`B4`):**
  - Limine/GRUB always displays a visible countdown and full generation labels (`<short-sha> <host> <compositor> <date>`), plus a reachable **Recovery (Theme-Free)** `specialisation` entry with Plymouth off and stock TTY/greeter.
  - Plymouth switches to plain-text LUKS diagnostics immediately on `Esc`.
  - SDDM runs on its own lightweight Wayland compositor (never Niri or MangoWM), shows explicit session/login errors in the lower description strip, and exposes power/reboot/shutdown controls.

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
| `accentGold` | `#f4cf70` | Active window focus ring, glowing selection border, Keyblade/Crown accent |
| `accentMutedGold` | `#c5a659` | Secondary gold rules, keycap badges, borders |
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

### Typography Stack
| Surface Role | Primary Font (Assets On) | Fallback Font (Assets Off) | Notes |
| --- | --- | --- | --- |
| **Command Menu, Tabs, Headers, Browser `userChrome` Tabs** | `KHMenu.otf` (`KHMenuBold.otf`, `KHMenuItalic.otf`, `KHMenuBoldItalic.otf`) | `Inter` | Metric spacing per `Font Info.txt` |
| **HUD Numerals, Gauges, Timers, Counters** | `KHGummi.otf` | `OpenMono Nerd Font` | Tabular alignment |
| **Bootloader / SDDM / Start Page Display Titles** | `KHTitle.otf` | `Inter` Bold | Display headings only |
| **Diagnostic / Target Lock / Debug Badges** | `KHData.otf` | `OpenMono Nerd Font` | Datascape telemetry look |
| **Optional Decorative Crests / Dividers** | `KHScala.otf` / `KHScalaScript.otf` | Vector SVG | Never used for body text |
| **Terminal (`foot`), `tmux`, `Neovim`, `Yazi`, Code, Logs** | **OpenMono Nerd Font + Symbols Nerd Font Mono** | `Symbols Nerd Font Mono` | **Mandatory owner requirement (`D0017`)** |
| **Dense UI Body, Forms, KiCad, Settings, Offline Library** | `Inter` | `DejaVu Sans` | Preserves legibility (`Nit 13`) |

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
- Supported Re:Collection wallpapers include `KH2FM Title Wallpaper.jpg`, `Classic Style Wallpaper.jpg`, `ReMix Style Wallpaper.jpg`, `Dream Drop Style Wallpaper.jpg`, `Sleep Style Wallpaper.jpg`, `Tres Style Wallpaper.jpg`, and `Anniversary Style Wallpaper.jpg` (plus `* Rando Wallpaper.jpg` variants).
- **Pre-scaled to display panel resolution** during Nix asset-pack derivation build (avoiding decoding oversized multi-MiB textures into compositor/Quickshell RAM at idle).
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
| **SDDM Greeter** | System A (Light) | `KHTitle` + `KHMenu` | Standalone lightweight compositor; zero background animations |
| **Niri** (MangoWM fallback only) | System B (Dark) | Borders from `palette.nix` (`accentGold` / `border`) | Approved primary compositor (`D18`), tear-free spring animations + gradient rings within MiB ceiling |
| **Quickshell UI** | System B (Dark) | `KHMenu`, `KHGummi`, `KHData`, `Inter` | Single QML process; `Loader { active: false }` when overlays closed; zero polling |
| **Lock Screen (`swaylock`)** | System B (Dark) | `KHTitle` + `KHGummi` | Static pre-scaled wallpaper + crisp vector ring; exits cleanly on unlock |
| **Terminal (`foot` + `tmux` + `Zsh`)** | System B (Dark) | **OpenMono Nerd Font + Symbols Nerd Font Mono** | `foot` single-instance/lightweight client; visual bell; fast Zsh prompt (`hyperfine`) |
| **Neovim + Yazi** | System B (Dark) | **OpenMono Nerd Font + Symbols Nerd Font Mono** | Nixpkgs-managed plugins/grammars (no Mason/background updaters); mini.base16 KH palette |
| **LibreWolf** | System B chrome + System A Start Page | `KHMenu` tabs + `Inter` web body | Unsigned local KH theme add-on + minimal `userChrome.css`; local `file://` overrides |
| **Offline Library (`library/`)** | Jon's Arm clean layout + KH portal | `Inter` + monospace | Decoupled from OS generations; KH portal links all top-level `*-reference/` shelves |
