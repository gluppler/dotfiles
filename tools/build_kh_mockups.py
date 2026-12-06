#!/usr/bin/env python3
"""Build offline, asset-free Kingdom Hearts mockups from theme/kingdom-hearts/palette.nix."""

from __future__ import annotations

import argparse
import html
import re
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
PALETTE_PATH = ROOT / "theme/kingdom-hearts/palette.nix"
OUT_DIR = ROOT / "docs/mockups"
WALLPAPERS = (
    "KH2FM Title Wallpaper.jpg",
    "Classic Style Wallpaper.jpg",
    "ReMix Style Wallpaper.jpg",
    "Dream Drop Style Wallpaper.jpg",
    "Sleep Style Wallpaper.jpg",
    "Tres Style Wallpaper.jpg",
    "Anniversary Style Wallpaper.jpg",
    "Melody Style Wallpaper.jpg",
    "Elaborate Style Wallpaper.jpg",
    "KH2FM Boxart Wallpaper.jpg",
)
DEFAULT_WALLPAPER = "KH2FM Title Wallpaper.jpg"
REPO_WALLPAPER_BASE = "../../kingdom-hearts/Kingdom%20Hearts%20ReCollection/Wallpapers/"
MOTION_CSS = """
@keyframes khGloveBob {
  0%, 100% { transform: translateX(0px); }
  50% { transform: translateX(4px); }
}
@keyframes khSparkPulse {
  0%, 100% { opacity: 0.72; }
  50% { opacity: 1; }
}
@keyframes khReactPulse {
  0%, 100% { opacity: 0.88; }
  50% { opacity: 1; }
}
.kh-glove { animation: khGloveBob 1.1s ease-in-out infinite; }
.kh-spark { animation: khSparkPulse 1.4s ease-in-out infinite; }
.kh-react { animation: khReactPulse 1.8s ease-in-out infinite; }
.kh-gauge { transition: stroke-dasharray 0.3s ease, stroke-dashoffset 0.3s ease, opacity 0.25s ease; }
@media (prefers-reduced-motion: reduce) {
  * { animation: none !important; transition: none !important; }
}
"""


def parse_palette(path: Path) -> dict[str, str]:
    tokens: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        m_str = re.match(r'^\s*([A-Za-z0-9_]+)\s*=\s*"([^"]+)";\s*$', line)
        if m_str:
            tokens[m_str.group(1)] = m_str.group(2)
            continue
        m_num = re.match(r"^\s*([A-Za-z0-9_]+)\s*=\s*([0-9]+);\s*$", line)
        if m_num:
            tokens[m_num.group(1)] = m_num.group(2)
    return tokens


def wallpaper_layer(
    base: str,
    name: str,
    w: int,
    h: int,
    scrim_color: str,
    scrim_opacity: float,
    blur: bool = False,
    uid: str = "",
) -> str:
    filt = f' filter="url(#wpBlur{uid})"' if blur else ""
    href = f"{base}{quote(name)}"
    return (
        f'<image class="kh-wallpaper" href="{href}" x="0" y="0" width="{w}" height="{h}" '
        f'preserveAspectRatio="xMidYMid slice"{filt}/>\n  '
        f'<rect width="{w}" height="{h}" fill="{scrim_color}" fill-opacity="{scrim_opacity}"/>'
    )


def wallpaper_picker_html(default_wp: str) -> str:
    opts = "".join(
        f'<option value="{html.escape(w)}"{" selected" if w == default_wp else ""}>{html.escape(w)}</option>'
        for w in WALLPAPERS
    )
    return (
        '<div class="controls" style="margin-bottom:10px;align-items:center">'
        '<label for="wp-select" style="color:var(--textHighlight)">Re:Collection Wallpaper:</label>'
        f'<select id="wp-select" class="kh-btn" onchange="setWallpaper(this.value)">{opts}</select>'
        '<span style="font-size:13px;color:var(--textMuted)">'
        'Wallpapers load from your local, git-ignored <code>kingdom-hearts/</code> folder in the primary worktree; '
        'a drawn stand-in shows if it is absent.'
        '</span></div>'
    )


def disney_glove(x: float, y: float, scale: float, p: dict[str, str]) -> str:
    ink = p["lightTextActive"]
    fill = p["lightCanvas"]
    shade = p["lightWatermark"]
    return (
        f'<g transform="translate({x},{y}) scale({scale})"><g class="kh-glove">'
        f'<g transform="translate(2,3)" opacity="0.32">'
        f'<path d="M 0,10 L 8,10 L 8,24 L 0,24 Z" fill="{ink}"/>'
        f'<path d="M 8,10 C 12,4 18,3 23,6 L 23,2 C 26,0 29,2 28,6 L 26,11 '
        f'L 42,11 C 46,11 46,16 42,16 L 28,16 C 31,17 31,21 27,21 '
        f'C 30,22 29,26 25,26 C 27,27 25,30 20,29 L 9,25 Z" fill="{ink}"/>'
        f'</g>'
        f'<rect x="0" y="10" width="8" height="14" rx="2" fill="{fill}" stroke="{ink}" stroke-width="2"/>'
        f'<line x1="4" y1="10" x2="4" y2="24" stroke="{ink}" stroke-width="1.4"/>'
        f'<path d="M 8,10 C 11,4 17,3 22,7 L 23,2 C 25,0 29,1 28,5 L 25,11 '
        f'L 42,11 C 46,11 46,16 42,16 L 27,16 C 31,16 31,21 26,21 '
        f'C 30,21 29,26 24,26 C 26,27 24,30 19,29 L 8,24 Z" '
        f'fill="{fill}" stroke="{ink}" stroke-width="2" stroke-linejoin="round"/>'
        f'<path d="M 11,22 L 19,26 C 22,27 24,25 23,23 L 12,19 Z" fill="{shade}" opacity="0.65"/>'
        f'<path d="M 22,16 L 28,16 M 21,21 L 26,21" stroke="{ink}" stroke-width="1.5" stroke-linecap="round"/>'
        f'<path d="M 13,12 Q 16,13 18,15 M 12,16 Q 15,17 17,19 M 11,20 Q 14,21 15,22" '
        f'fill="none" stroke="{ink}" stroke-width="1.4" stroke-linecap="round"/>'
        f'</g></g>'
    )


def kh_crown_emblem(cx: float, cy: float, p: dict[str, str], scale: float = 1.0) -> str:
    return (
        f'<g transform="translate({cx},{cy}) scale({scale})">'
        f'<path d="M 0,-36 C -26,-36 -44,-18 -44,4 C -44,32 0,58 0,58 '
        f'C 0,58 44,32 44,4 C 44,-18 26,-36 0,-36 Z" '
        f'fill="none" stroke="{p["lightSelectBarStart"]}" stroke-width="7"/>'
        f'<path d="M -18,-38 L -10,-22 L 0,-42 L 10,-22 L 18,-38 L 15,-18 L -15,-18 Z" '
        f'fill="{p["accentGold"]}" stroke="{p["lightTextActive"]}" stroke-width="2" stroke-linejoin="round"/>'
        f'</g>'
    )


def page_shell(title: str, active: str, body: str, p: dict[str, str], script: str = "") -> str:
    nav_links = [
        ("index.html", "Overview &amp; Tokens"),
        ("system-a-title.html", "System A: Light Title-Screen"),
        ("system-b-desktop.html", "System B: Dark Midnight HUD"),
    ]
    nav_html = "".join(
        f'<a class="nav{" active" if href == active else ""}" href="{href}">{label}</a>'
        for href, label in nav_links
    )
    pad = int(p["spacing"]) * 2
    rad = int(p["radius"])
    bw = int(p["borderWidth"])
    mono_stack = f'"{p["fontMono"]}", "{p["fontMonoFallback"]}", monospace'
    css = f"""
:root {{
  --surface0: {p['surface0']};
  --surface1: {p['surface1']};
  --surface2: {p['surface2']};
  --surface3: {p['surface3']};
  --border: {p['border']};
  --textPrimary: {p['textPrimary']};
  --textHighlight: {p['textHighlight']};
  --textMuted: {p['textMuted']};
  --accentGold: {p['accentGold']};
  --accentMutedGold: {p['accentMutedGold']};
  --accentInfo: {p['accentInfo']};
  --hp: {p['gaugeHpEmerald']};
  --mp: {p['gaugeMpCobalt']};
  --drive: {p['gaugeDriveCyan']};
  --danger: {p['stateDanger']};
  --lightCanvas: {p['lightCanvas']};
  --lightWatermark: {p['lightWatermark']};
  --lightRule: {p['lightRule']};
  --lightTextActive: {p['lightTextActive']};
  --lightTextMuted: {p['lightTextMuted']};
  --lightSelectStart: {p['lightSelectBarStart']};
  --lightSelectMid: {p['lightSelectBarMid']};
  --lightCursorGlow: {p['lightCursorGlow']};
  --lightDescStrip: {p['lightDescStrip']};
}}
* {{ box-sizing: border-box; }}
::selection {{ background: var(--accentInfo); color: var(--surface0); }}
html {{ scrollbar-color: var(--border) var(--surface0); }}
body {{
  margin: 0;
  background: var(--surface0);
  color: var(--textPrimary);
  font-family: "{p['fontUi']}", system-ui, sans-serif;
  line-height: 1.5;
}}
header.topbar {{
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: {p['spacing']}px;
  padding: 12px {pad + 8}px;
  background-color: var(--surface0);
  background-image:
    linear-gradient(45deg, var(--surface1) 25%, transparent 25%),
    linear-gradient(-45deg, var(--surface1) 25%, transparent 25%),
    linear-gradient(45deg, transparent 75%, var(--surface1) 75%),
    linear-gradient(-45deg, transparent 75%, var(--surface1) 75%);
  background-size: 24px 24px;
  background-position: 0 0, 0 12px, 12px -12px, -12px 0;
  border-bottom: 1px solid var(--accentInfo);
}}
header.topbar .brand {{
  font-weight: 700;
  color: var(--accentGold);
  letter-spacing: 0.14em;
  text-transform: uppercase;
  margin-right: auto;
}}
header.topbar a.nav, button.kh-btn {{
  color: var(--textPrimary);
  background: var(--surface1);
  text-decoration: none;
  padding: 6px 14px;
  border-radius: {rad}px;
  border: 1px solid var(--border);
  cursor: pointer;
  font: inherit;
}}
header.topbar a.nav.active, header.topbar a.nav:hover, button.kh-btn.active, button.kh-btn:hover,
header.topbar a.nav:focus-visible, button.kh-btn:focus-visible {{
  background: var(--surface3);
  border-color: var(--accentGold);
  color: var(--textHighlight);
  outline: none;
}}
main {{ max-width: 1400px; margin: 0 auto; padding: {pad}px {pad + 8}px; }}
section.stage {{ margin-bottom: {pad * 2}px; }}
.stage-head {{
  display: flex;
  flex-wrap: wrap;
  align-items: baseline;
  justify-content: space-between;
  gap: {p['spacing']}px;
  margin-bottom: {p['spacing']}px;
  border-bottom: 1px solid var(--border);
  padding-bottom: 6px;
}}
.stage-head h2 {{ margin: 0; color: var(--textHighlight); font-size: 18px; letter-spacing: 0.04em; }}
.controls {{ display: flex; flex-wrap: wrap; gap: {p['spacing']}px; }}
.svg-frame {{
  width: 100%;
  overflow: hidden;
  border: 1px solid var(--border);
  background: var(--surface0);
}}
svg {{ display: block; width: 100%; height: auto; }}
table.tokens {{ width: 100%; border-collapse: collapse; font-size: 14px; }}
table.tokens th, table.tokens td {{
  text-align: left;
  padding: {p['spacing']}px {pad}px;
  border-bottom: 1px solid var(--border);
}}
.swatch {{
  display: inline-block;
  width: {pad}px;
  height: {pad}px;
  border-radius: {rad}px;
  vertical-align: middle;
  margin-right: {p['spacing']}px;
  border: 1px solid var(--textMuted);
}}
code {{
  font-family: {mono_stack};
  background: var(--surface2);
  padding: 2px {p['spacing']}px;
  border-radius: {rad}px;
  color: var(--textHighlight);
}}
.hidden {{ display: none; }}
{MOTION_CSS}
"""
    js_block = f"<script>{script}</script>\n" if script else ""
    return (
        "<!DOCTYPE html>\n"
        '<html lang="en">\n<head>\n<meta charset="utf-8"/>\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1"/>\n'
        f"<title>{html.escape(title)}</title>\n"
        f"<style>{css}</style>\n"
        "</head>\n<body>\n"
        f'<header class="topbar"><span class="brand">Kingdom Hearts NixOS + Niri</span>{nav_html}</header>\n'
        f"<main>\n{body}\n</main>\n{js_block}</body>\n</html>\n"
    )


def render_index(p: dict[str, str]) -> str:
    rows = []
    for k, v in p.items():
        if v.startswith("#"):
            cell = f'<span class="swatch" style="background:{v}"></span><code>{html.escape(v)}</code>'
        else:
            cell = f"<code>{html.escape(v)}</code>"
        rows.append(f"<tr><td><code>{html.escape(k)}</code></td><td>{cell}</td></tr>")
    body = f"""
<section class="stage">
  <div class="stage-head">
    <h2>Kingdom Hearts NixOS + Niri Environment Mockups</h2>
    <span>Driven strictly from <code>theme/kingdom-hearts/palette.nix</code></span>
  </div>
  <p>Asset-free, offline visual reference implementing both KH visual worlds with the iconic white Disney pointing glove cursor:
  <a href="system-a-title.html" style="color:var(--accentInfo)">System A: Light Title-Screen</a> (Limine, Plymouth, Wayland Greeter, LibreWolf Start Page)
  and <a href="system-b-desktop.html" style="color:var(--accentInfo)">System B: Dark Midnight Battle &amp; HUD</a> (Niri workspace, Command Menu, emerald &Delta; Reaction ribbon, continuous KH2 curved HP/MP/Drive HUD, and Pause Menu + Key Map).</p>
</section>
<section class="stage">
  <div class="stage-head"><h2>Canonical Palette &amp; Typography Tokens</h2></div>
  <table class="tokens">
    <thead><tr><th>Token</th><th>Value</th></tr></thead>
    <tbody>{''.join(rows)}</tbody>
  </table>
</section>
"""
    return page_shell("Kingdom Hearts Mockups — Overview", "index.html", body, p)


def _sys_a_defs(p: dict[str, str], uid: str) -> str:
    return f"""
  <defs>
    <style>.hidden {{ display: none; }}{MOTION_CSS}</style>
    <linearGradient id="wpFadeA{uid}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{p['lightCanvas']}" stop-opacity="0.94"/>
      <stop offset="58%" stop-color="{p['lightCanvas']}" stop-opacity="0.94"/>
      <stop offset="79%" stop-color="{p['lightCanvas']}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="kh3bar{uid}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{p['lightSelectBarStart']}"/>
      <stop offset="68%" stop-color="{p['lightSelectBarStart']}"/>
      <stop offset="88%" stop-color="{p['lightSelectBarMid']}"/>
      <stop offset="100%" stop-color="{p['lightCanvas']}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="ruleFade{uid}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{p['lightTextActive']}" stop-opacity="0.7"/>
      <stop offset="75%" stop-color="{p['lightRule']}" stop-opacity="0.6"/>
      <stop offset="100%" stop-color="{p['lightCanvas']}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="stripFade{uid}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{p['lightDescStrip']}" stop-opacity="0"/>
      <stop offset="16%" stop-color="{p['lightTextMuted']}" stop-opacity="0.72"/>
      <stop offset="50%" stop-color="{p['lightSelectBarStart']}" stop-opacity="0.52"/>
      <stop offset="84%" stop-color="{p['lightTextMuted']}" stop-opacity="0.72"/>
      <stop offset="100%" stop-color="{p['lightDescStrip']}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="topBadge{uid}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{p['surface0']}" stop-opacity="0"/>
      <stop offset="40%" stop-color="{p['surface1']}" stop-opacity="0.88"/>
      <stop offset="100%" stop-color="{p['surface0']}" stop-opacity="0.96"/>
    </linearGradient>
    <radialGradient id="amberSpark{uid}" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{p['lightCanvas']}"/>
      <stop offset="38%" stop-color="{p['lightCursorGlow']}"/>
      <stop offset="100%" stop-color="{p['lightCursorGlow']}" stop-opacity="0"/>
    </radialGradient>
  </defs>"""


def _sys_a_watermarks(p: dict[str, str]) -> str:
    wm = p["lightWatermark"]
    return f"""
  <g fill="none" stroke="{wm}" stroke-width="5" opacity="0.85">
    <path d="M 38,52 L 52,82 L 74,56 L 70,104 L 18,104 L 14,56 L 36,82 Z" transform="rotate(-14 44 78)"/>
    <path d="M 48,148 C 28,148 16,162 16,178 C 16,202 48,224 48,224 C 48,224 80,202 80,178 C 80,162 68,148 48,148 Z" transform="rotate(-18 48 186)"/>
    <circle cx="52" cy="316" r="24"/>
    <path d="M 40,336 L 34,376 L 70,376 L 64,336"/>
    <path d="M 28,452 L 42,482 L 64,456 L 60,504 L 8,504 L 4,456 L 26,482 Z" transform="rotate(12 34 478)"/>
  </g>"""


def _sys_a_top_right(p: dict[str, str], uid: str, label: str) -> str:
    f_ui = f'{p["fontUi"]}, sans-serif'
    est_w = int(len(label) * 6.8) + 20
    icon_cx = 940 - est_w
    return (
        f'<rect x="580" y="18" width="380" height="24" fill="url(#topBadge{uid})"/>'
        f'<circle cx="{icon_cx}" cy="30" r="8" fill="{p["surface0"]}" stroke="{p["gaugeHpEmerald"]}" stroke-width="1.5"/>'
        f'<polygon points="{icon_cx},25 {icon_cx + 5},34 {icon_cx - 5},34" fill="none" stroke="{p["gaugeHpEmerald"]}" stroke-width="1.5"/>'
        f'<text x="940" y="34" text-anchor="end" font-family="{f_ui}" font-size="11" fill="{p["lightCanvas"]}">{label}</text>'
    )


def render_system_a_svgs(p: dict[str, str], wp_base: str = REPO_WALLPAPER_BASE) -> dict[str, str]:
    f_title = f'{p["fontTitle"]}, {p["fontUi"]}, sans-serif'
    f_menu = f'{p["fontMenu"]}, {p["fontUi"]}, sans-serif'
    f_ui = f'{p["fontUi"]}, sans-serif'
    f_mono = f'{p["fontMono"]}, {p["fontMonoFallback"]}, monospace'
    bw = p["borderWidth"]
    r = p["radius"]

    limine = f"""<svg viewBox="0 0 960 540" xmlns="http://www.w3.org/2000/svg">
  {_sys_a_defs(p, "L")}
  <rect width="960" height="540" fill="{p['lightCanvas']}"/>
  {wallpaper_layer(wp_base, "Classic Style Wallpaper.jpg", 960, 540, "url(#wpFadeAL)", 1.0)}
  {_sys_a_watermarks(p)}
  {_sys_a_top_right(p, "L", "UEFI · RECOVERY AVAILABLE")}
  {kh_crown_emblem(262, 92, p, 0.78)}
  <text x="262" y="184" text-anchor="middle" font-family="{f_title}" font-size="34" font-weight="700" fill="{p['lightTextActive']}" letter-spacing="4">NIXOS · NIRI</text>
  <text x="86" y="226" font-family="{f_menu}" font-size="11" fill="{p['lightTextActive']}" letter-spacing="4">DEVELOPED ON THINKPAD T14 GEN 2</text>
  <rect x="0" y="234" width="520" height="2" fill="url(#ruleFadeL)"/>
  <rect x="192" y="268" width="500" height="32" fill="url(#kh3barL)"/>
  <circle class="kh-spark" cx="195" cy="284" r="11" fill="url(#amberSparkL)"/>
  <text x="212" y="290" font-family="{f_menu}" font-size="17" font-weight="700" fill="{p['lightCanvas']}" letter-spacing="2">CONTINUE · NIXOS 26.05</text>
  <line x1="206" y1="302" x2="540" y2="302" stroke="{p['lightRule']}" stroke-width="1"/>
  <text x="212" y="328" font-family="{f_menu}" font-size="16" font-weight="700" fill="{p['lightTextActive']}" letter-spacing="2">PREVIOUS GENERATION (e9d44f5)</text>
  <line x1="206" y1="338" x2="540" y2="338" stroke="{p['lightRule']}" stroke-width="1"/>
  <text x="212" y="364" font-family="{f_menu}" font-size="16" font-weight="700" fill="{p['lightTextActive']}" letter-spacing="2">RECOVERY (THEME-FREE TTY)</text>
  <line x1="206" y1="374" x2="540" y2="374" stroke="{p['lightRule']}" stroke-width="1"/>
  <text x="212" y="400" font-family="{f_menu}" font-size="16" fill="{p['lightTextMuted']}" letter-spacing="2">UEFI FIRMWARE SETUP</text>
  {disney_glove(136, 269, 1.0, p)}
  <rect x="60" y="476" width="840" height="34" fill="url(#stripFadeL)"/>
  <text x="480" y="498" text-anchor="middle" font-family="{f_ui}" font-size="13" font-weight="700" fill="{p['lightCanvas']}">Boot Linux 7.3.6 · Btrfs zstd · Niri Wayland Session · Auto-boot in 4s</text>
</svg>"""

    plymouth = f"""<svg viewBox="0 0 960 540" xmlns="http://www.w3.org/2000/svg">
  {_sys_a_defs(p, "P")}
  <rect width="960" height="540" fill="{p['lightCanvas']}"/>
  {_sys_a_watermarks(p)}
  <g id="plymouth-splash">
    {kh_crown_emblem(480, 178, p)}
    <text x="480" y="282" text-anchor="middle" font-family="{f_title}" font-size="24" font-weight="700" fill="{p['lightTextActive']}" letter-spacing="4">UNLOCK ROOT VOLUME</text>
    <rect x="290" y="302" width="380" height="2" fill="url(#ruleFadeP)"/>
    <rect x="300" y="324" width="360" height="34" fill="url(#kh3barP)"/>
    {disney_glove(242, 326, 0.95, p)}
    <text x="480" y="347" text-anchor="middle" font-family="{f_mono}" font-size="17" fill="{p['lightCanvas']}">••••••••••••</text>
    <rect x="60" y="476" width="840" height="34" fill="url(#stripFadeP)"/>
    <text x="480" y="498" text-anchor="middle" font-family="{f_ui}" font-size="13" font-weight="700" fill="{p['lightCanvas']}">Plymouth Splash · Press Esc for plain-text LUKS diagnostics</text>
  </g>
  <g id="plymouth-diag" class="hidden">
    <rect x="36" y="36" width="888" height="468" rx="{r}" fill="{p['surface0']}" stroke="{p['border']}" stroke-width="{bw}"/>
    <text x="64" y="84" font-family="{f_mono}" font-size="14" fill="{p['gaugeHpEmerald']}">[  OK  ] Started Plymouth Boot Screen (Diagnostic TTY View)</text>
    <text x="64" y="114" font-family="{f_mono}" font-size="14" fill="{p['textPrimary']}">[  OK  ] Found device /dev/disk/by-label/root (Btrfs zstd)</text>
    <text x="64" y="144" font-family="{f_mono}" font-size="14" fill="{p['accentGold']}">[ INFO ] Passphrase prompt bypassed when LUKS2 deferred</text>
    <text x="64" y="174" font-family="{f_mono}" font-size="14" fill="{p['accentInfo']}">[  OK  ] Reached target Multi-User System / Graphical Session</text>
  </g>
</svg>"""

    greeter = f"""<svg viewBox="0 0 960 540" xmlns="http://www.w3.org/2000/svg">
  {_sys_a_defs(p, "G")}
  <rect width="960" height="540" fill="{p['lightCanvas']}"/>
  {wallpaper_layer(wp_base, DEFAULT_WALLPAPER, 960, 540, "url(#wpFadeAG)", 1.0)}
  {_sys_a_watermarks(p)}
  {_sys_a_top_right(p, "G", "SESSION: NIRI · USER: GLUPPLER")}
  {kh_crown_emblem(262, 90, p, 0.78)}
  <text x="262" y="180" text-anchor="middle" font-family="{f_title}" font-size="30" font-weight="700" fill="{p['lightTextActive']}" letter-spacing="3">WAYLAND GREETER</text>
  <text x="86" y="218" font-family="{f_menu}" font-size="11" fill="{p['lightTextActive']}" letter-spacing="4">DEVELOPED FOR NIRI WAYLAND</text>
  <rect x="0" y="226" width="520" height="2" fill="url(#ruleFadeG)"/>
  <rect x="206" y="248" width="320" height="32" fill="{p['lightCanvas']}" stroke="{p['lightSelectBarStart']}" stroke-width="1.5"/>
  <text x="220" y="270" font-family="{f_mono}" font-size="16" fill="{p['lightTextActive']}">••••••••••••</text>
  <rect x="192" y="298" width="460" height="32" fill="url(#kh3barG)"/>
  <circle class="kh-spark" cx="195" cy="314" r="11" fill="url(#amberSparkG)"/>
  <text x="212" y="320" font-family="{f_menu}" font-size="17" font-weight="700" fill="{p['lightCanvas']}" letter-spacing="2">CONTINUE TO NIRI</text>
  <line x1="206" y1="332" x2="520" y2="332" stroke="{p['lightRule']}" stroke-width="1"/>
  <text x="212" y="358" font-family="{f_menu}" font-size="16" font-weight="700" fill="{p['lightTextActive']}" letter-spacing="2">SWITCH SESSION (NIRI / TTY)</text>
  <line x1="206" y1="368" x2="520" y2="368" stroke="{p['lightRule']}" stroke-width="1"/>
  <text x="212" y="394" font-family="{f_menu}" font-size="16" fill="{p['lightTextMuted']}" letter-spacing="2">SUSPEND · REBOOT · POWER OFF</text>
  {disney_glove(136, 299, 1.0, p)}
  <rect x="60" y="476" width="840" height="34" fill="url(#stripFadeG)"/>
  <text x="480" y="498" text-anchor="middle" font-family="{f_ui}" font-size="13" font-weight="700" fill="{p['lightCanvas']}">Enter passphrase and press Return · Tab cycles actions cleanly</text>
</svg>"""

    librewolf = f"""<svg viewBox="0 0 960 540" xmlns="http://www.w3.org/2000/svg">
  {_sys_a_defs(p, "W")}
  <rect width="960" height="540" fill="{p['lightCanvas']}"/>
  {wallpaper_layer(wp_base, DEFAULT_WALLPAPER, 960, 540, "url(#wpFadeAW)", 1.0)}
  {_sys_a_watermarks(p)}
  <rect x="0" y="0" width="960" height="38" fill="{p['surface0']}"/>
  <rect x="16" y="6" width="186" height="32" fill="{p['surface1']}" stroke="{p['accentInfo']}" stroke-width="1"/>
  <text x="32" y="26" font-family="{f_menu}" font-size="12" fill="{p['textHighlight']}">New Tab · Start Page</text>
  {kh_crown_emblem(262, 100, p, 0.76)}
  <text x="262" y="184" text-anchor="middle" font-family="{f_title}" font-size="28" font-weight="700" fill="{p['lightTextActive']}" letter-spacing="3">OFFLINE PORTAL</text>
  <rect x="192" y="230" width="600" height="32" fill="url(#kh3barW)"/>
  <circle class="kh-spark" cx="195" cy="246" r="11" fill="url(#amberSparkW)"/>
  <text x="212" y="252" font-family="{f_menu}" font-size="16" font-weight="700" fill="{p['lightCanvas']}" letter-spacing="2">OPEN OFFLINE LIBRARY (84 NOTES · 27 ELECTRONICS)</text>
  <line x1="206" y1="264" x2="620" y2="264" stroke="{p['lightRule']}" stroke-width="1"/>
  <text x="212" y="292" font-family="{f_menu}" font-size="16" font-weight="700" fill="{p['lightTextActive']}" letter-spacing="2">ARM, C, C++, GO &amp; RUST REFERENCE SHELVES</text>
  <line x1="206" y1="302" x2="620" y2="302" stroke="{p['lightRule']}" stroke-width="1"/>
  <text x="212" y="330" font-family="{f_menu}" font-size="16" font-weight="700" fill="{p['lightTextActive']}" letter-spacing="2">RUSTLINGS, GOLINGS &amp; VERILOG PRACTICE</text>
  <line x1="206" y1="340" x2="620" y2="340" stroke="{p['lightRule']}" stroke-width="1"/>
  <text x="212" y="368" font-family="{f_menu}" font-size="16" fill="{p['lightTextMuted']}" letter-spacing="2">SEARCH DUCKDUCKGO / LOCAL INDEX</text>
  {disney_glove(136, 231, 1.0, p)}
  <rect x="60" y="476" width="840" height="34" fill="url(#stripFadeW)"/>
  <text x="480" y="498" text-anchor="middle" font-family="{f_ui}" font-size="13" font-weight="700" fill="{p['lightCanvas']}">Offline Portal · /library/index.html · Zero network required</text>
</svg>"""
    return {
        "limine": limine,
        "plymouth": plymouth,
        "greeter": greeter,
        "librewolf": librewolf,
    }


def render_system_a(p: dict[str, str]) -> str:
    svgs = render_system_a_svgs(p)
    wp_base = REPO_WALLPAPER_BASE
    script = f"""
var wpBase = '{wp_base}';
function setWallpaper(name) {{
  var imgs = document.querySelectorAll('image.kh-wallpaper');
  for (var i = 0; i < imgs.length; i++) {{
    imgs[i].setAttribute('href', wpBase + encodeURIComponent(name));
  }}
}}
function setPlymouth(diag) {{
  var s = document.getElementById('plymouth-splash');
  var d = document.getElementById('plymouth-diag');
  var b1 = document.getElementById('btn-ply-splash');
  var b2 = document.getElementById('btn-ply-diag');
  if (!s || !d) return;
  s.classList.toggle('hidden', diag);
  d.classList.toggle('hidden', !diag);
  b1.classList.toggle('active', !diag);
  b2.classList.toggle('active', diag);
}}
"""
    picker = wallpaper_picker_html(DEFAULT_WALLPAPER)
    body = f"""
{picker}
<section class="stage">
  <div class="stage-head">
    <h2>1. Limine Bootloader &amp; Recovery Entry</h2>
    <span>Light canvas <code>{p['lightCanvas']}</code> · KH3 sky bar <code>{p['lightSelectBarStart']}</code> · Disney glove cursor</span>
  </div>
  <div class="svg-frame">{svgs['limine']}</div>
</section>
<section class="stage">
  <div class="stage-head">
    <h2>2. Plymouth Boot &amp; LUKS Prompt</h2>
    <div class="controls">
      <button id="btn-ply-splash" class="kh-btn active" onclick="setPlymouth(false)">Graphical Splash</button>
      <button id="btn-ply-diag" class="kh-btn" onclick="setPlymouth(true)">Esc: Diagnostic TTY</button>
    </div>
  </div>
  <div class="svg-frame">{svgs['plymouth']}</div>
</section>
<section class="stage">
  <div class="stage-head"><h2>3. Wayland Kingdom Hearts Greeter</h2></div>
  <div class="svg-frame">{svgs['greeter']}</div>
</section>
<section class="stage">
  <div class="stage-head"><h2>4. LibreWolf Offline Portal Start Page</h2></div>
  <div class="svg-frame">{svgs['librewolf']}</div>
</section>
"""
    return page_shell("System A — Light Title-Screen Mockup", "system-a-title.html", body, p, script)


def render_system_b_svgs(p: dict[str, str], wp_base: str = REPO_WALLPAPER_BASE) -> dict[str, str]:
    f_menu = f'{p["fontMenu"]}, {p["fontUi"]}, sans-serif'
    f_ui = f'{p["fontUi"]}, sans-serif'
    f_mono = f'{p["fontMono"]}, {p["fontMonoFallback"]}, monospace'
    f_data = f'{p["fontData"]}, {p["fontMono"]}, monospace'

    checker_pat = f"""
    <pattern id="khChecker" width="24" height="24" patternUnits="userSpaceOnUse">
      <rect width="24" height="24" fill="{p['surface0']}"/>
      <rect width="12" height="12" fill="{p['surface1']}" opacity="0.65"/>
      <rect x="12" y="12" width="12" height="12" fill="{p['surface1']}" opacity="0.65"/>
    </pattern>
    <linearGradient id="bgSky" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{p['surface0']}"/>
      <stop offset="55%" stop-color="{p['surface1']}"/>
      <stop offset="100%" stop-color="{p['surface0']}"/>
    </linearGradient>
    <linearGradient id="metalBevel" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{p['lightCanvas']}"/>
      <stop offset="50%" stop-color="{p['lightTextMuted']}"/>
      <stop offset="100%" stop-color="{p['border']}"/>
    </linearGradient>
    <linearGradient id="cmdHeader" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{p['gaugeMpCobalt']}"/>
      <stop offset="100%" stop-color="{p['surface2']}"/>
    </linearGradient>
    <linearGradient id="cmdActive" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{p['gaugeMpCobalt']}"/>
      <stop offset="55%" stop-color="{p['lightSelectBarStart']}"/>
      <stop offset="100%" stop-color="{p['gaugeMpCobalt']}" stop-opacity="0.88"/>
    </linearGradient>
    <linearGradient id="reactEm" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{p['surface1']}"/>
      <stop offset="50%" stop-color="{p['gaugeHpEmerald']}" stop-opacity="0.35"/>
      <stop offset="100%" stop-color="{p['surface0']}" stop-opacity="0.9"/>
    </linearGradient>
    <linearGradient id="hpGloss" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{p['textHighlight']}"/>
      <stop offset="35%" stop-color="{p['gaugeHpEmerald']}"/>
      <stop offset="100%" stop-color="{p['surface0']}" stop-opacity="0.4"/>
    </linearGradient>"""

    desktop = f"""<svg viewBox="0 0 1120 630" xmlns="http://www.w3.org/2000/svg">
  <defs><style>.hidden {{ display: none; }}{MOTION_CSS}</style>{checker_pat}</defs>
  <rect width="1120" height="630" fill="url(#bgSky)"/>
  {wallpaper_layer(wp_base, DEFAULT_WALLPAPER, 1120, 630, p["surface0"], 0.42)}

  <g transform="translate(26,20)">
    <rect width="654" height="330" fill="{p['surface0']}" fill-opacity="0.88" stroke="url(#metalBevel)" stroke-width="1.5"/>
    <path d="M 0,10 L 0,0 L 10,0 M 644,0 L 654,0 L 654,10 M 0,320 L 0,330 L 10,330 M 644,330 L 654,330 L 654,320" fill="none" stroke="{p['accentGold']}" stroke-width="2"/>
    <rect x="0" y="0" width="654" height="24" fill="{p['surface1']}"/>
    <text x="14" y="16" font-family="{f_mono}" font-size="11" fill="{p['accentGold']}">foot · tmux [0:nvim*] · {p['fontMono']}</text>
    <text x="18" y="54" font-family="{f_mono}" font-size="13" fill="{p['accentInfo']}">fn control_loop(&amp;mut self, dt: f32) -&gt; Torque {{</text>
    <text x="34" y="78" font-family="{f_mono}" font-size="13" fill="{p['textPrimary']}">let err = self.q_ref - self.q_meas;</text>
    <text x="34" y="102" font-family="{f_mono}" font-size="13" fill="{p['textPrimary']}">let tau = self.kp * err - self.kd * self.dq;</text>
    <text x="34" y="126" font-family="{f_mono}" font-size="13" fill="{p['gaugeHpEmerald']}">tau.clamp(-self.max_tau, self.max_tau)</text>
    <text x="18" y="150" font-family="{f_mono}" font-size="13" fill="{p['accentInfo']}">}}</text>
    <rect x="0" y="306" width="654" height="24" fill="{p['surface1']}"/>
    <text x="14" y="322" font-family="{f_mono}" font-size="11" fill="{p['textHighlight']}">NORMAL  src/foc_loop.rs  utf-8  ln 42  WS 1 [ENGINEER]</text>
  </g>

  <g transform="translate(698,20)">
    <rect width="396" height="240" fill="{p['surface0']}" fill-opacity="0.88" stroke="url(#metalBevel)" stroke-width="1.5"/>
    <rect x="0" y="0" width="396" height="24" fill="{p['surface1']}"/>
    <text x="14" y="16" font-family="{f_mono}" font-size="11" fill="{p['textPrimary']}">yazi · ~/dotfiles</text>
    <text x="16" y="54" font-family="{f_mono}" font-size="12" fill="{p['accentGold']}">&gt; library/electronics/</text>
    <text x="16" y="78" font-family="{f_mono}" font-size="12" fill="{p['textPrimary']}">  modules/home/quickshell/</text>
    <text x="16" y="102" font-family="{f_mono}" font-size="12" fill="{p['textPrimary']}">  tools/mem_kib_audit.py</text>
    <text x="16" y="126" font-family="{f_mono}" font-size="12" fill="{p['textMuted']}">  docs/mockups/</text>
  </g>

  <g transform="translate(724,274)">
    <polygon points="16,0 370,0 356,42 2,42" fill="url(#khChecker)" stroke="url(#metalBevel)" stroke-width="1.5"/>
    <text x="24" y="18" font-family="{f_menu}" font-size="11" font-weight="700" fill="{p['accentGold']}" letter-spacing="1">NIXOS-EVAL COMPLETE</text>
    <text x="24" y="34" font-family="{f_ui}" font-size="11" fill="{p['textPrimary']}">All gates passed · DND Off · Mod+Shift+N</text>
  </g>

  <g class="kh-react" transform="translate(26,374)">
    <polygon points="0,0 264,0 246,34 0,34" fill="url(#reactEm)" stroke="{p['gaugeHpEmerald']}" stroke-width="2"/>
    <circle cx="22" cy="17" r="11" fill="{p['surface0']}" stroke="{p['gaugeHpEmerald']}" stroke-width="1.5"/>
    <polygon points="22,10 29,22 15,22" fill="none" stroke="{p['gaugeHpEmerald']}" stroke-width="2"/>
    <text x="44" y="22" font-family="{f_menu}" font-size="13" font-weight="700" font-style="italic" fill="{p['textHighlight']}" letter-spacing="1">REBUILD / VERIFY (Mod+R)</text>
  </g>

  <g transform="translate(26,416)">
    <polygon points="0,0 250,0 236,184 0,184" fill="url(#khChecker)" stroke="url(#metalBevel)" stroke-width="2.5"/>
    <polygon points="4,4 220,4 214,28 4,28" fill="url(#cmdHeader)" stroke="{p['accentInfo']}" stroke-width="1"/>
    <text x="16" y="21" font-family="{f_menu}" font-size="13" font-weight="700" font-style="italic" fill="{p['lightCanvas']}" letter-spacing="3">COMMAND</text>
    <polygon points="4,34 242,34 234,66 4,66" fill="url(#cmdActive)" stroke="{p['lightCanvas']}" stroke-width="1.5"/>
    <text x="36" y="55" font-family="{f_menu}" font-size="15" font-weight="700" fill="{p['lightCanvas']}" letter-spacing="1">ATTACK · FOOT</text>
    <polygon points="4,72 234,72 228,102 4,102" fill="{p['surface1']}" fill-opacity="0.88" stroke="{p['border']}" stroke-width="1"/>
    <text x="36" y="92" font-family="{f_menu}" font-size="14" fill="{p['textPrimary']}" letter-spacing="1">MAGIC · YAZI</text>
    <polygon points="4,108 230,108 224,138 4,138" fill="{p['surface1']}" fill-opacity="0.88" stroke="{p['border']}" stroke-width="1"/>
    <text x="36" y="128" font-family="{f_menu}" font-size="14" fill="{p['textPrimary']}" letter-spacing="1">ITEMS · LIBREWOLF</text>
    <polygon points="4,144 226,144 220,174 4,174" fill="{p['surface1']}" fill-opacity="0.88" stroke="{p['border']}" stroke-width="1"/>
    <text x="36" y="164" font-family="{f_menu}" font-size="14" fill="{p['accentInfo']}" letter-spacing="1">DRIVE · TMUX</text>
    {disney_glove(-14, 34, 0.96, p)}
  </g>

  <g transform="translate(650,398)">
    <path d="M 46,164 L 306,164 A 62,62 0 1 0 306,40" fill="none" stroke="{p['surface0']}" stroke-width="26" stroke-linecap="round"/>
    <path d="M 46,164 L 306,164 A 62,62 0 1 0 306,40" fill="none" stroke="url(#metalBevel)" stroke-width="22" stroke-linecap="round"/>
    <path d="M 48,164 L 306,164 A 62,62 0 1 0 306,40" fill="none" stroke="{p['surface2']}" stroke-width="15" stroke-linecap="round"/>
    <path id="hud-hp-arc" class="kh-gauge" d="M 64,164 L 306,164 A 62,62 0 1 0 306,40" fill="none" stroke="{p['gaugeHpEmerald']}" stroke-width="14" stroke-linecap="round" stroke-dasharray="450" stroke-dashoffset="0"/>
    <path d="M 68,161 L 306,161 A 59,59 0 1 0 306,43" fill="none" stroke="{p['lightCanvas']}" stroke-width="3" opacity="0.55" stroke-linecap="round"/>
    <text x="16" y="169" font-family="{f_data}" font-size="13" font-weight="700" font-style="italic" fill="{p['gaugeHpEmerald']}">HP</text>

    <path d="M 52,188 L 288,188" fill="none" stroke="{p['surface0']}" stroke-width="18" stroke-linecap="round"/>
    <path d="M 52,188 L 288,188" fill="none" stroke="url(#metalBevel)" stroke-width="15" stroke-linecap="round"/>
    <path d="M 54,188 L 288,188" fill="none" stroke="{p['surface2']}" stroke-width="11" stroke-linecap="round"/>
    <path id="hud-mp-bar" class="kh-gauge" d="M 74,188 L 286,188" fill="none" stroke="{p['gaugeMpCobalt']}" stroke-width="10" stroke-linecap="round" stroke-dasharray="220" stroke-dashoffset="0"/>
    <text x="16" y="193" font-family="{f_data}" font-size="13" font-weight="700" font-style="italic" fill="{p['accentInfo']}">MP</text>

    <path d="M 272,28 A 78,78 0 0 1 398,74" fill="none" stroke="url(#metalBevel)" stroke-width="12" stroke-linecap="round"/>
    <path id="hud-drive-arc" class="kh-gauge" d="M 276,29 A 78,78 0 0 1 384,60" fill="none" stroke="{p['gaugeDriveCyan']}" stroke-width="7" stroke-linecap="round" stroke-dasharray="120" stroke-dashoffset="0"/>

    <circle cx="342" cy="102" r="46" fill="url(#khChecker)" stroke="url(#metalBevel)" stroke-width="4"/>
    <circle cx="342" cy="102" r="40" fill="none" stroke="{p['accentGold']}" stroke-width="1.5"/>
    <text x="342" y="90" text-anchor="middle" font-family="{f_data}" font-size="9" fill="{p['accentGold']}" letter-spacing="1">DRIVE FORM</text>
    <text id="hud-drive-label" x="342" y="110" text-anchor="middle" font-family="{f_menu}" font-size="14" font-weight="700" fill="{p['lightCanvas']}">ENGINEER</text>
    <text x="342" y="128" text-anchor="middle" font-family="{f_data}" font-size="10" fill="{p['accentInfo']}">WS 1</text>
  </g>
</svg>"""

    pause = f"""<svg viewBox="0 0 960 540" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <style>.hidden {{ display: none; }}{MOTION_CSS}</style>
    <filter id="wpBlurPause"><feGaussianBlur stdDeviation="6"/></filter>
    {checker_pat}
  </defs>
  <rect width="960" height="540" fill="{p['surface0']}"/>
  {wallpaper_layer(wp_base, DEFAULT_WALLPAPER, 960, 540, p["surface0"], 0.62, blur=True, uid="Pause")}
  <rect x="160" y="54" width="640" height="432" fill="url(#khChecker)" stroke="url(#metalBevel)" stroke-width="2"/>
  <path d="M 160,72 L 160,54 L 178,54 M 782,54 L 800,54 L 800,72 M 160,468 L 160,486 L 178,486 M 782,486 L 800,486 L 800,468" fill="none" stroke="{p['accentGold']}" stroke-width="2.5"/>
  <text x="480" y="98" text-anchor="middle" font-family="{f_menu}" font-size="22" font-weight="700" fill="{p['accentGold']}" letter-spacing="4">PAUSE MENU (Mod+Escape)</text>
  <line x1="200" y1="114" x2="760" y2="114" stroke="{p['accentInfo']}" stroke-width="1"/>
  <g id="pause-main">
    <rect x="236" y="148" width="488" height="38" fill="url(#cmdActive)" stroke="{p['lightCanvas']}" stroke-width="1.5"/>
    {disney_glove(182, 151, 1.0, p)}
    <text x="256" y="173" font-family="{f_menu}" font-size="16" font-weight="700" fill="{p['lightCanvas']}">KEY MAP · NIRI &amp; QUICKSHELL</text>
    <text x="256" y="220" font-family="{f_menu}" font-size="16" fill="{p['textPrimary']}">LOCK SESSION (swaylock)</text>
    <text x="256" y="264" font-family="{f_menu}" font-size="16" fill="{p['textPrimary']}">SUSPEND (confirm lock first)</text>
    <text x="256" y="308" font-family="{f_menu}" font-size="16" fill="{p['textMuted']}">LOG OUT · REBOOT · POWER OFF</text>
    <rect x="200" y="408" width="560" height="42" fill="{p['surface1']}" stroke="{p['border']}" stroke-width="1"/>
    <text x="480" y="434" text-anchor="middle" font-family="{f_ui}" font-size="13" fill="{p['accentInfo']}">Enter opens Key Map · Destructive power actions require confirmation</text>
  </g>
  <g id="pause-keymap" class="hidden">
    <text x="220" y="164" font-family="{f_mono}" font-size="14" fill="{p['accentGold']}">Mod+Return</text><text x="404" y="164" font-family="{f_ui}" font-size="14" fill="{p['textPrimary']}">Open foot terminal</text>
    <text x="220" y="198" font-family="{f_mono}" font-size="14" fill="{p['accentGold']}">Mod+Space</text><text x="404" y="198" font-family="{f_ui}" font-size="14" fill="{p['textPrimary']}">Toggle Command Menu</text>
    <text x="220" y="232" font-family="{f_mono}" font-size="14" fill="{p['accentGold']}">Mod+R / Shift+R</text><text x="404" y="232" font-family="{f_ui}" font-size="14" fill="{p['textPrimary']}">Execute / Dismiss Δ Reaction Command</text>
    <text x="220" y="266" font-family="{f_mono}" font-size="14" fill="{p['accentGold']}">Mod+Shift+F</text><text x="404" y="266" font-family="{f_ui}" font-size="14" fill="{p['textPrimary']}">Cycle Drive Form (Workspace + DND)</text>
    <text x="220" y="300" font-family="{f_mono}" font-size="14" fill="{p['accentGold']}">Mod+Shift+N</text><text x="404" y="300" font-family="{f_ui}" font-size="14" fill="{p['textPrimary']}">Toggle Notifications DND</text>
    <text x="220" y="334" font-family="{f_mono}" font-size="14" fill="{p['accentGold']}">Mod+Escape</text><text x="404" y="334" font-family="{f_ui}" font-size="14" fill="{p['textPrimary']}">Pause Menu / Close Key Map</text>
  </g>
</svg>"""
    return {"desktop": desktop, "pause": pause}


def render_system_b(p: dict[str, str]) -> str:
    svgs = render_system_b_svgs(p)
    wp_base = REPO_WALLPAPER_BASE
    script = f"""
var wpBase = '{wp_base}';
function setWallpaper(name) {{
  var imgs = document.querySelectorAll('image.kh-wallpaper');
  for (var i = 0; i < imgs.length; i++) {{
    imgs[i].setAttribute('href', wpBase + encodeURIComponent(name));
  }}
}}
var forms = ['ENGINEER', 'RESEARCH', 'FOCUS', 'PRESENT'];
var formIdx = 0;
function cycleDrive() {{
  formIdx = (formIdx + 1) % forms.length;
  var el = document.getElementById('hud-drive-label');
  if (el) el.textContent = forms[formIdx];
}}
var hpLow = false, mpLow = false, drMax = false;
function toggleHpDemo() {{
  hpLow = !hpLow;
  var el = document.getElementById('hud-hp-arc');
  if (el) el.setAttribute('stroke-dashoffset', hpLow ? '190' : '0');
}}
function toggleMpDemo() {{
  mpLow = !mpLow;
  var el = document.getElementById('hud-mp-bar');
  if (el) el.setAttribute('stroke-dashoffset', mpLow ? '140' : '0');
}}
function toggleDriveDemo() {{
  drMax = !drMax;
  var el = document.getElementById('hud-drive-arc');
  if (el) el.setAttribute('opacity', drMax ? '0.65' : '1');
}}
function setPauseView(keymap) {{
  var m = document.getElementById('pause-main');
  var k = document.getElementById('pause-keymap');
  var b1 = document.getElementById('btn-pause-main');
  var b2 = document.getElementById('btn-pause-keymap');
  if (!m || !k) return;
  m.classList.toggle('hidden', keymap);
  k.classList.toggle('hidden', !keymap);
  b1.classList.toggle('active', !keymap);
  b2.classList.toggle('active', keymap);
}}
"""
    picker = wallpaper_picker_html(DEFAULT_WALLPAPER)
    body = f"""
{picker}
<section class="stage">
  <div class="stage-head">
    <h2>1. Niri Workspace, Command Menu, &Delta; Reaction Ribbon &amp; KH2 Curved Battle HUD</h2>
    <div class="controls">
      <button class="kh-btn active" onclick="cycleDrive()">Mod+Shift+F: Cycle Drive Form</button>
      <button class="kh-btn" onclick="toggleHpDemo()">Pulse HP</button>
      <button class="kh-btn" onclick="toggleMpDemo()">Pulse MP</button>
      <button class="kh-btn" onclick="toggleDriveDemo()">Pulse Drive</button>
    </div>
  </div>
  <div class="svg-frame">{svgs['desktop']}</div>
</section>
<section class="stage">
  <div class="stage-head">
    <h2>2. PauseMenu &amp; Key Map Overlay</h2>
    <div class="controls">
      <button id="btn-pause-main" class="kh-btn active" onclick="setPauseView(false)">Pause Menu</button>
      <button id="btn-pause-keymap" class="kh-btn" onclick="setPauseView(true)">Key Map View</button>
    </div>
  </div>
  <div class="svg-frame">{svgs['pause']}</div>
</section>
"""
    return page_shell("System B — Dark Midnight HUD Mockup", "system-b-desktop.html", body, p, script)


def build_pages(p: dict[str, str]) -> dict[str, str]:
    return {
        "index.html": render_index(p),
        "system-a-title.html": render_system_a(p),
        "system-b-desktop.html": render_system_b(p),
    }


def resolve_kh_dir(explicit: Path | None) -> Path | None:
    if explicit is not None:
        return explicit
    try:
        proc = subprocess.run(
            ["git", "worktree", "list", "--porcelain"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=True,
        )
        for line in proc.stdout.splitlines():
            if line.startswith("worktree "):
                return Path(line.split(" ", 1)[1].strip()) / "kingdom-hearts"
    except Exception:
        return ROOT / "kingdom-hearts"
    return None


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Build or check offline Kingdom Hearts mockups.")
    parser.add_argument("--check", action="store_true", help="Exit nonzero if docs/mockups differs or has stale HTML")
    parser.add_argument("--export-svg", type=Path, help="Export standalone SVG files to directory")
    parser.add_argument("--kh-dir", type=Path, help="Override local kingdom-hearts/ assets folder for SVG export")
    args = parser.parse_args(argv)

    palette = parse_palette(PALETTE_PATH)
    if args.export_svg:
        args.export_svg.mkdir(parents=True, exist_ok=True)
        wp_out = args.export_svg / "wallpapers"
        wp_out.mkdir(parents=True, exist_ok=True)
        kh_dir = resolve_kh_dir(args.kh_dir)
        wp_src = kh_dir / "Kingdom Hearts ReCollection" / "Wallpapers" if kh_dir else None
        if not wp_src or not wp_src.is_dir():
            print(f"Warning: Re:Collection wallpapers not found at {wp_src}", file=sys.stderr)
        else:
            for name in WALLPAPERS:
                src = wp_src / name
                if src.is_file():
                    shutil.copy2(src, wp_out / name)
        svgs = {
            **render_system_a_svgs(palette, wp_base="wallpapers/"),
            **render_system_b_svgs(palette, wp_base="wallpapers/"),
        }
        for name, svg in svgs.items():
            (args.export_svg / f"{name}.svg").write_text(svg, encoding="utf-8")
        return 0

    pages = build_pages(palette)
    existing = {f.name for f in OUT_DIR.glob("*.html")} if OUT_DIR.is_dir() else set()
    stale = sorted(existing - set(pages))
    differ = []
    for name, content in sorted(pages.items()):
        dest = OUT_DIR / name
        current = dest.read_text(encoding="utf-8") if dest.is_file() else None
        if current != content:
            differ.append(name)
            if not args.check:
                OUT_DIR.mkdir(parents=True, exist_ok=True)
                dest.write_text(content, encoding="utf-8")
    if args.check:
        for name in differ:
            print(f"Out of date: {name}", file=sys.stderr)
        for name in stale:
            print(f"Stale: {name}", file=sys.stderr)
        return 1 if (differ or stale) else 0
    for name in stale:
        (OUT_DIR / name).unlink()
    print(f"{len(pages)} mockups; {len(differ)} written; {len(stale)} stale removed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
