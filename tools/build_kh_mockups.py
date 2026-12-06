#!/usr/bin/env python3
"""Build offline, asset-free Kingdom Hearts desktop mockups from theme/kingdom-hearts/palette.nix."""

from __future__ import annotations

import argparse
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PALETTE_PATH = ROOT / "theme/kingdom-hearts/palette.nix"
OUT_DIR = ROOT / "docs/mockups"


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
  padding: {pad}px {pad + 8}px;
  background: var(--surface1);
  border-bottom: {bw}px solid var(--border);
}}
header.topbar .brand {{
  font-weight: 700;
  color: var(--accentGold);
  letter-spacing: 0.08em;
  text-transform: uppercase;
  margin-right: auto;
}}
header.topbar a.nav, button.kh-btn {{
  color: var(--textPrimary);
  background: var(--surface2);
  text-decoration: none;
  padding: {p['spacing']}px {pad}px;
  border-radius: {rad}px;
  border: {bw}px solid var(--border);
  cursor: pointer;
  font: inherit;
}}
header.topbar a.nav.active, header.topbar a.nav:hover, button.kh-btn.active, button.kh-btn:hover {{
  background: var(--surface3);
  border-color: var(--accentGold);
  color: var(--textHighlight);
}}
main {{ max-width: 1220px; margin: 0 auto; padding: {pad + 8}px; }}
h1, h2, h3 {{ color: var(--textHighlight); margin-top: 0; }}
.card {{
  background: var(--surface1);
  border: {bw}px solid var(--border);
  border-radius: {rad}px;
  padding: {pad}px;
  margin-bottom: {pad + 4}px;
}}
.controls {{ display: flex; flex-wrap: wrap; gap: {p['spacing']}px; margin-bottom: {pad}px; }}
.svg-frame {{
  width: 100%;
  overflow: hidden;
  border-radius: {rad}px;
  border: {bw}px solid var(--border);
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
"""
    js_block = f"<script>{script}</script>\n" if script else ""
    return (
        "<!DOCTYPE html>\n"
        '<html lang="en">\n<head>\n<meta charset="utf-8"/>\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1"/>\n'
        f"<title>{html.escape(title)}</title>\n"
        f"<style>{css}</style>\n"
        "</head>\n<body>\n"
        f'<header class="topbar"><span class="brand">Kingdom Hearts NixOS + Niri Mockups</span>{nav_html}</header>\n'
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
<section class="card">
  <h1>Kingdom Hearts NixOS + Niri Environment Mockups</h1>
  <p>Asset-free, offline visual reference generated strictly from <code>theme/kingdom-hearts/palette.nix</code>.
  Designed to resolve the Phase 15 visual critique: System A uses airy KH1/KHFM/KH3 title-screen geometry
  (Limine, Plymouth, Wayland Greeter, LibreWolf Start Page), while System B replaces flat bordered status cards
  with sculpted curved battle gauges, metallic-beveled command bars, Situation Ribbon, and PauseMenu + Key Map.</p>
  <p><strong>Views:</strong> <a href="system-a-title.html" style="color:var(--accentInfo)">System A: Light Title-Screen</a>
  &middot; <a href="system-b-desktop.html" style="color:var(--accentInfo)">System B: Dark Midnight Battle &amp; HUD</a></p>
</section>
<section class="card">
  <h2>Canonical Palette &amp; Typography Tokens (<code>theme/kingdom-hearts/palette.nix</code>)</h2>
  <table class="tokens">
    <thead><tr><th>Token</th><th>Value</th></tr></thead>
    <tbody>{''.join(rows)}</tbody>
  </table>
</section>
"""
    return page_shell("Kingdom Hearts Mockups — Overview", "index.html", body, p)


def render_system_a(p: dict[str, str]) -> str:
    r = p["radius"]
    bw = p["borderWidth"]
    f_title = f'{p["fontTitle"]}, {p["fontUi"]}, sans-serif'
    f_menu = f'{p["fontMenu"]}, {p["fontUi"]}, sans-serif'
    f_ui = f'{p["fontUi"]}, sans-serif'
    f_mono = f'{p["fontMono"]}, {p["fontMonoFallback"]}, monospace'

    limine_svg = f"""
<svg viewBox="0 0 960 540" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="kh3bar" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{p['lightSelectBarStart']}"/>
      <stop offset="55%" stop-color="{p['lightSelectBarMid']}"/>
      <stop offset="100%" stop-color="{p['lightCanvas']}" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="amberGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{p['accentGold']}"/>
      <stop offset="65%" stop-color="{p['lightCursorGlow']}"/>
      <stop offset="100%" stop-color="{p['lightCursorBevel']}"/>
    </radialGradient>
  </defs>
  <rect width="960" height="540" fill="{p['lightCanvas']}"/>
  <g fill="none" stroke="{p['lightWatermark']}" stroke-width="4" opacity="0.8">
    <path d="M740,120 L760,160 L795,125 L790,195 L700,195 L695,125 L730,160 Z"/>
    <circle cx="745" cy="285" r="78"/>
    <path d="M745,235 C715,235 695,258 695,282 C695,318 745,355 745,355 C745,355 795,318 795,282 C795,258 775,235 745,235 Z"/>
  </g>
  <text x="72" y="96" font-family="{f_title}" font-size="36" font-weight="700" fill="{p['lightTextActive']}" letter-spacing="3">NIXOS · NIRI</text>
  <line x1="72" y1="112" x2="490" y2="112" stroke="{p['lightRule']}" stroke-width="{bw}"/>
  <text x="72" y="132" font-family="{f_menu}" font-size="12" fill="{p['lightTextMuted']}" letter-spacing="3">DEVELOPED ON THINKPAD T14 GEN 2 · LIMINE BOOT</text>
  <rect x="66" y="196" width="430" height="38" rx="{r}" fill="url(#kh3bar)"/>
  <rect x="74" y="206" width="18" height="18" rx="{r}" fill="{p['lightCursorBevel']}"/>
  <circle cx="83" cy="215" r="6" fill="url(#amberGlow)"/>
  <text x="108" y="221" font-family="{f_menu}" font-size="18" font-weight="700" fill="{p['lightTextActive']}">NixOS 26.05 · Niri (28fa23d)</text>
  <text x="108" y="264" font-family="{f_menu}" font-size="18" fill="{p['lightTextActive']}">Previous Generation (e9d44f5)</text>
  <text x="108" y="306" font-family="{f_menu}" font-size="18" fill="{p['lightTextActive']}">Recovery (Theme-Free TTY)</text>
  <text x="108" y="348" font-family="{f_menu}" font-size="18" fill="{p['lightTextMuted']}">Firmware Setup (UEFI)</text>
  <rect x="110" y="458" width="740" height="44" rx="{r}" fill="{p['lightDescStrip']}" opacity="0.9"/>
  <text x="480" y="485" text-anchor="middle" font-family="{f_ui}" font-size="14" fill="{p['lightTextActive']}">Boot Linux 7.3.6 · Btrfs zstd · Niri Wayland Session · Auto-boot in 4s</text>
</svg>
"""
    plymouth_svg = f"""
<svg viewBox="0 0 960 540" xmlns="http://www.w3.org/2000/svg">
  <rect width="960" height="540" fill="{p['lightCanvas']}"/>
  <g id="plymouth-splash">
    <circle cx="480" cy="210" r="68" fill="none" stroke="{p['lightRule']}" stroke-width="{bw}"/>
    <path d="M480,175 C455,175 440,192 440,210 C440,236 480,262 480,262 C480,262 520,236 520,210 C520,192 505,175 480,175 Z" fill="none" stroke="{p['lightSelectBarStart']}" stroke-width="3"/>
    <text x="480" y="318" text-anchor="middle" font-family="{f_title}" font-size="22" font-weight="700" fill="{p['lightTextActive']}" letter-spacing="4">UNLOCK ROOT VOLUME</text>
    <rect x="310" y="340" width="340" height="36" rx="{r}" fill="{p['lightCanvas']}" stroke="{p['lightSelectBarStart']}" stroke-width="{bw}"/>
    <text x="480" y="364" text-anchor="middle" font-family="{f_mono}" font-size="16" fill="{p['lightTextActive']}">••••••••••</text>
    <rect x="160" y="458" width="640" height="40" rx="{r}" fill="{p['lightDescStrip']}"/>
    <text x="480" y="483" text-anchor="middle" font-family="{f_ui}" font-size="13" fill="{p['lightTextActive']}">Plymouth Graphical Splash · Press Esc for plain-text boot diagnostics</text>
  </g>
  <g id="plymouth-diag" class="hidden">
    <rect x="40" y="40" width="880" height="460" rx="{r}" fill="{p['surface0']}" stroke="{p['border']}" stroke-width="{bw}"/>
    <text x="64" y="84" font-family="{f_mono}" font-size="14" fill="{p['gaugeHpEmerald']}">[  OK  ] Started Plymouth Boot Screen (Diagnostic TTY View)</text>
    <text x="64" y="114" font-family="{f_mono}" font-size="14" fill="{p['textPrimary']}">[  OK  ] Found device /dev/disk/by-label/root (Btrfs zstd)</text>
    <text x="64" y="144" font-family="{f_mono}" font-size="14" fill="{p['accentGold']}">[ INFO ] Passphrase prompt bypassed when LUKS2 deferred</text>
    <text x="64" y="174" font-family="{f_mono}" font-size="14" fill="{p['accentInfo']}">[  OK  ] Reached target Multi-User System / Graphical Session</text>
  </g>
</svg>
"""
    greeter_svg = f"""
<svg viewBox="0 0 960 540" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="kh3barG" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{p['lightSelectBarStart']}"/>
      <stop offset="60%" stop-color="{p['lightSelectBarMid']}"/>
      <stop offset="100%" stop-color="{p['lightCanvas']}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <rect width="960" height="540" fill="{p['lightCanvas']}"/>
  <circle cx="740" cy="255" r="110" fill="none" stroke="{p['lightWatermark']}" stroke-width="5"/>
  <text x="72" y="96" font-family="{f_title}" font-size="34" font-weight="700" fill="{p['lightTextActive']}" letter-spacing="2">WAYLAND GREETER</text>
  <line x1="72" y1="112" x2="470" y2="112" stroke="{p['lightRule']}" stroke-width="{bw}"/>
  <text x="72" y="132" font-family="{f_menu}" font-size="12" fill="{p['lightTextMuted']}" letter-spacing="2">USER: GLUPPLER · SESSION: NIRI</text>
  <rect x="72" y="185" width="380" height="40" rx="{r}" fill="{p['lightCanvas']}" stroke="{p['lightSelectBarStart']}" stroke-width="{bw}"/>
  <text x="88" y="210" font-family="{f_mono}" font-size="16" fill="{p['lightTextActive']}">••••••••••••</text>
  <rect x="66" y="252" width="390" height="36" rx="{r}" fill="url(#kh3barG)"/>
  <rect x="74" y="261" width="16" height="16" rx="{r}" fill="{p['lightCursorBevel']}"/>
  <circle cx="82" cy="269" r="5" fill="{p['lightCursorGlow']}"/>
  <text x="104" y="276" font-family="{f_menu}" font-size="17" font-weight="700" fill="{p['lightTextActive']}">Continue to Niri</text>
  <text x="104" y="316" font-family="{f_menu}" font-size="16" fill="{p['lightTextActive']}">Switch Session (Niri / TTY)</text>
  <text x="104" y="352" font-family="{f_menu}" font-size="16" fill="{p['lightTextMuted']}">Suspend · Reboot · Power Off</text>
  <rect x="110" y="458" width="740" height="44" rx="{r}" fill="{p['lightDescStrip']}" opacity="0.9"/>
  <text x="480" y="485" text-anchor="middle" font-family="{f_ui}" font-size="14" fill="{p['lightTextActive']}">Enter passphrase and press Return · Tab cycles actions cleanly</text>
</svg>
"""
    librewolf_svg = f"""
<svg viewBox="0 0 960 540" xmlns="http://www.w3.org/2000/svg">
  <rect width="960" height="540" fill="{p['lightCanvas']}"/>
  <rect x="0" y="0" width="960" height="44" fill="{p['surface1']}"/>
  <rect x="18" y="8" width="180" height="36" rx="{r}" fill="{p['surface0']}" stroke="{p['accentGold']}" stroke-width="{bw}"/>
  <text x="34" y="30" font-family="{f_menu}" font-size="12" fill="{p['textHighlight']}">New Tab · Start Page</text>
  <text x="72" y="114" font-family="{f_title}" font-size="30" font-weight="700" fill="{p['lightTextActive']}" letter-spacing="2">LIBREWOLF · OFFLINE PORTAL</text>
  <line x1="72" y1="128" x2="520" y2="128" stroke="{p['lightRule']}" stroke-width="{bw}"/>
  <rect x="72" y="156" width="520" height="42" rx="{r}" fill="{p['lightCanvas']}" stroke="{p['lightSelectBarStart']}" stroke-width="{bw}"/>
  <text x="90" y="182" font-family="{f_ui}" font-size="14" fill="{p['lightTextMuted']}">Search DuckDuckGo or open local file:///library/index.html ...</text>
  <rect x="72" y="232" width="240" height="92" rx="{r}" fill="{p['lightDescStrip']}" stroke="{p['lightRule']}" stroke-width="{bw}"/>
  <text x="92" y="266" font-family="{f_menu}" font-size="15" font-weight="700" fill="{p['lightTextActive']}">Offline Library</text>
  <text x="92" y="292" font-family="{f_ui}" font-size="12" fill="{p['lightTextActive']}">84 notes · 27 electronics pages</text>
  <rect x="336" y="232" width="240" height="92" rx="{r}" fill="{p['lightDescStrip']}" stroke="{p['lightRule']}" stroke-width="{bw}"/>
  <text x="356" y="266" font-family="{f_menu}" font-size="15" font-weight="700" fill="{p['lightTextActive']}">Arm &amp; Language Shelves</text>
  <text x="356" y="292" font-family="{f_ui}" font-size="12" fill="{p['lightTextActive']}">Arm, C, C++, Go, Rust offline</text>
  <rect x="600" y="232" width="240" height="92" rx="{r}" fill="{p['lightDescStrip']}" stroke="{p['lightRule']}" stroke-width="{bw}"/>
  <text x="620" y="266" font-family="{f_menu}" font-size="15" font-weight="700" fill="{p['lightTextActive']}">Practice Exercises</text>
  <text x="620" y="292" font-family="{f_ui}" font-size="12" fill="{p['lightTextActive']}">Rustlings, Golings, Verilog</text>
</svg>
"""
    script = """
function setPlymouth(diag) {
  var s = document.getElementById('plymouth-splash');
  var d = document.getElementById('plymouth-diag');
  var b1 = document.getElementById('btn-ply-splash');
  var b2 = document.getElementById('btn-ply-diag');
  if (!s || !d) return;
  s.classList.toggle('hidden', diag);
  d.classList.toggle('hidden', !diag);
  b1.classList.toggle('active', !diag);
  b2.classList.toggle('active', diag);
}
"""
    body = f"""
<section class="card">
  <h1>Visual System A — Light Title-Screen System</h1>
  <p>Used for Limine Boot Menu, Plymouth LUKS Prompt, Wayland Greeter, and LibreWolf Start Page.
  Features <code>{p['lightCanvas']}</code> canvas, luminous sky-blue gradient bars (<code>{p['lightSelectBarStart']}</code> &rarr; <code>{p['lightSelectBarMid']}</code>),
  glowing amber cursor (<code>{p['lightCursorGlow']}</code>), and bottom slate-blue description strip (<code>{p['lightDescStrip']}</code>).</p>
</section>
<section class="card">
  <h2>1. Limine Bootloader &amp; Recovery Entry</h2>
  <div class="svg-frame">{limine_svg}</div>
</section>
<section class="card">
  <h2>2. Plymouth Boot &amp; LUKS Prompt</h2>
  <div class="controls">
    <button id="btn-ply-splash" class="kh-btn active" onclick="setPlymouth(false)">Graphical Splash</button>
    <button id="btn-ply-diag" class="kh-btn" onclick="setPlymouth(true)">Esc: Diagnostic TTY</button>
  </div>
  <div class="svg-frame">{plymouth_svg}</div>
</section>
<section class="card">
  <h2>3. Wayland Kingdom Hearts Greeter</h2>
  <div class="svg-frame">{greeter_svg}</div>
</section>
<section class="card">
  <h2>4. LibreWolf Start Page</h2>
  <div class="svg-frame">{librewolf_svg}</div>
</section>
"""
    return page_shell("System A — Light Title-Screen Mockup", "system-a-title.html", body, p, script)


def render_system_b(p: dict[str, str]) -> str:
    r = p["radius"]
    bw = p["borderWidth"]
    f_menu = f'{p["fontMenu"]}, {p["fontUi"]}, sans-serif'
    f_ui = f'{p["fontUi"]}, sans-serif'
    f_mono = f'{p["fontMono"]}, {p["fontMonoFallback"]}, monospace'
    f_data = f'{p["fontData"]}, {p["fontMono"]}, monospace'

    desktop_svg = f"""
<svg viewBox="0 0 1120 630" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="cmdSel" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{p['accentInfo']}" stop-opacity="0.88"/>
      <stop offset="65%" stop-color="{p['border']}" stop-opacity="0.72"/>
      <stop offset="100%" stop-color="{p['surface1']}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="sitRibbon" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{p['accentGold']}"/>
      <stop offset="100%" stop-color="{p['accentInfo']}"/>
    </linearGradient>
  </defs>
  <rect width="1120" height="630" fill="{p['surface0']}"/>

  <g transform="translate(26,22)">
    <rect width="650" height="336" rx="{r}" fill="{p['surface1']}" stroke="{p['accentGold']}" stroke-width="{bw}"/>
    <rect x="0" y="0" width="650" height="28" rx="{r}" fill="{p['surface2']}"/>
    <text x="14" y="19" font-family="{f_mono}" font-size="12" fill="{p['accentGold']}">foot · tmux [0:nvim*] · {p['fontMono']}</text>
    <text x="18" y="60" font-family="{f_mono}" font-size="14" fill="{p['accentInfo']}">fn control_loop(&amp;mut self, dt: f32) -&gt; Torque {{</text>
    <text x="34" y="84" font-family="{f_mono}" font-size="14" fill="{p['textPrimary']}">let err = self.q_ref - self.q_meas;</text>
    <text x="34" y="108" font-family="{f_mono}" font-size="14" fill="{p['textPrimary']}">let tau = self.kp * err - self.kd * self.dq;</text>
    <text x="34" y="132" font-family="{f_mono}" font-size="14" fill="{p['gaugeHpEmerald']}">tau.clamp(-self.max_tau, self.max_tau)</text>
    <text x="18" y="156" font-family="{f_mono}" font-size="14" fill="{p['accentInfo']}">}}</text>
    <rect x="0" y="312" width="650" height="24" fill="{p['surface2']}"/>
    <text x="14" y="328" font-family="{f_mono}" font-size="12" fill="{p['textHighlight']}">NORMAL  src/foc_loop.rs  utf-8  ln 42  WS 1 [Engineering]</text>
  </g>

  <g transform="translate(694,22)">
    <rect width="400" height="246" rx="{r}" fill="{p['surface1']}" stroke="{p['border']}" stroke-width="{bw}"/>
    <rect x="0" y="0" width="400" height="28" rx="{r}" fill="{p['surface2']}"/>
    <text x="14" y="19" font-family="{f_mono}" font-size="12" fill="{p['textPrimary']}">yazi · ~/dotfiles</text>
    <text x="16" y="58" font-family="{f_mono}" font-size="13" fill="{p['accentGold']}">&gt; library/electronics/</text>
    <text x="16" y="82" font-family="{f_mono}" font-size="13" fill="{p['textPrimary']}">  modules/system/</text>
    <text x="16" y="106" font-family="{f_mono}" font-size="13" fill="{p['textPrimary']}">  tools/mem_kib_audit.py</text>
    <text x="16" y="130" font-family="{f_mono}" font-size="13" fill="{p['textMuted']}">  docs/mockups/</text>
  </g>

  <g transform="translate(730,284)">
    <polygon points="18,0 364,0 350,46 4,46" fill="{p['surface2']}" stroke="{p['accentInfo']}" stroke-width="{bw}"/>
    <text x="26" y="21" font-family="{f_menu}" font-size="12" font-weight="700" fill="{p['accentGold']}">NIXOS-EVAL COMPLETE</text>
    <text x="26" y="37" font-family="{f_ui}" font-size="11" fill="{p['textPrimary']}">90 tests passed · DND Off · Mod+Shift+N to mute</text>
  </g>

  <g transform="translate(26,374)">
    <polygon points="0,0 245,0 228,34 0,34" fill="url(#sitRibbon)"/>
    <polygon points="16,8 28,26 4,26" fill="{p['surface0']}"/>
    <text x="38" y="22" font-family="{f_menu}" font-size="13" font-weight="700" fill="{p['surface0']}">Δ  REBUILD / VERIFY (Mod+R)</text>
  </g>

  <g transform="translate(26,418)">
    <polygon points="0,0 210,0 198,24 0,24" fill="{p['surface2']}" stroke="{p['accentMutedGold']}" stroke-width="{bw}"/>
    <text x="14" y="16" font-family="{f_menu}" font-size="12" font-weight="700" fill="{p['accentGold']}" letter-spacing="2">COMMAND</text>
    <polygon points="0,30 248,30 236,64 0,64" fill="url(#cmdSel)" stroke="{p['accentGold']}" stroke-width="{bw}"/>
    <circle cx="18" cy="47" r="6" fill="{p['lightCursorGlow']}"/>
    <text x="34" y="52" font-family="{f_menu}" font-size="15" font-weight="700" fill="{p['textHighlight']}">LAUNCH / ATTACK</text>
    <polygon points="0,70 232,70 220,102 0,102" fill="{p['surface1']}" stroke="{p['border']}" stroke-width="{bw}"/>
    <text x="34" y="91" font-family="{f_menu}" font-size="14" fill="{p['textPrimary']}">WINDOWS / MAGIC</text>
    <polygon points="0,108 232,108 220,140 0,140" fill="{p['surface1']}" stroke="{p['border']}" stroke-width="{bw}"/>
    <text x="34" y="129" font-family="{f_menu}" font-size="14" fill="{p['textPrimary']}">WORKSPACES / ITEMS</text>
    <polygon points="0,146 232,146 220,178 0,178" fill="{p['surface1']}" stroke="{p['border']}" stroke-width="{bw}"/>
    <text x="34" y="167" font-family="{f_menu}" font-size="14" fill="{p['accentInfo']}">SYSTEM / DRIVE FORM</text>
  </g>

  <g transform="translate(740,400)">
    <path d="M 28 148 A 140 140 0 0 1 248 92" fill="none" stroke="{p['surface2']}" stroke-width="14" stroke-linecap="round"/>
    <path d="M 28 148 A 140 140 0 0 1 226 95" fill="none" stroke="{p['gaugeHpEmerald']}" stroke-width="10" stroke-linecap="round"/>
    <path d="M 48 174 A 118 118 0 0 1 244 126" fill="none" stroke="{p['surface2']}" stroke-width="12" stroke-linecap="round"/>
    <path d="M 48 174 A 118 118 0 0 1 214 134" fill="none" stroke="{p['gaugeMpCobalt']}" stroke-width="8" stroke-linecap="round"/>
    <path d="M 76 198 L 236 198" fill="none" stroke="{p['surface2']}" stroke-width="10" stroke-linecap="round"/>
    <path d="M 76 198 L 202 198" fill="none" stroke="{p['gaugeDriveCyan']}" stroke-width="6" stroke-linecap="round"/>
    <circle cx="294" cy="148" r="44" fill="{p['surface1']}" stroke="{p['accentGold']}" stroke-width="{bw}"/>
    <text x="294" y="142" text-anchor="middle" font-family="{f_data}" font-size="11" fill="{p['accentGold']}">DRIVE FORM</text>
    <text id="hud-drive-label" x="294" y="160" text-anchor="middle" font-family="{f_menu}" font-size="13" font-weight="700" fill="{p['textHighlight']}">ENGINEER</text>
    <text x="98" y="148" font-family="{f_data}" font-size="12" fill="{p['gaugeHpEmerald']}">HP 94% AC</text>
    <text x="98" y="168" font-family="{f_data}" font-size="12" fill="{p['accentInfo']}">MP 118 MiB USED</text>
    <text x="76" y="218" font-family="{f_data}" font-size="11" fill="{p['gaugeDriveCyan']}">DRIVE 78% · WS 1 · LOCKED: nvim</text>
  </g>
</svg>
"""
    pause_svg = f"""
<svg viewBox="0 0 960 540" xmlns="http://www.w3.org/2000/svg">
  <rect width="960" height="540" fill="{p['surface0']}"/>
  <rect x="180" y="64" width="600" height="412" rx="{r}" fill="{p['surface1']}" stroke="{p['accentGold']}" stroke-width="{bw}"/>
  <text x="480" y="112" text-anchor="middle" font-family="{f_menu}" font-size="22" font-weight="700" fill="{p['accentGold']}" letter-spacing="4">PAUSE MENU (Mod+Escape)</text>
  <line x1="220" y1="128" x2="740" y2="128" stroke="{p['border']}" stroke-width="{bw}"/>
  <g id="pause-main">
    <rect x="240" y="154" width="480" height="40" rx="{r}" fill="{p['surface3']}" stroke="{p['accentGold']}" stroke-width="{bw}"/>
    <circle cx="262" cy="174" r="6" fill="{p['lightCursorGlow']}"/>
    <text x="284" y="180" font-family="{f_menu}" font-size="16" font-weight="700" fill="{p['textHighlight']}">Key Map · Niri &amp; Quickshell Controls</text>
    <text x="284" y="226" font-family="{f_menu}" font-size="16" fill="{p['textPrimary']}">Lock Session (swaylock)</text>
    <text x="284" y="268" font-family="{f_menu}" font-size="16" fill="{p['textPrimary']}">Suspend (confirm lock first)</text>
    <text x="284" y="310" font-family="{f_menu}" font-size="16" fill="{p['textMuted']}">Log Out · Reboot · Power Off</text>
    <rect x="240" y="388" width="480" height="52" rx="{r}" fill="{p['surface2']}"/>
    <text x="480" y="419" text-anchor="middle" font-family="{f_ui}" font-size="13" fill="{p['accentInfo']}">Enter opens Key Map · Destructive power actions require confirmation</text>
  </g>
  <g id="pause-keymap" class="hidden">
    <text x="236" y="168" font-family="{f_mono}" font-size="14" fill="{p['accentGold']}">Mod+Return</text><text x="410" y="168" font-family="{f_ui}" font-size="14" fill="{p['textPrimary']}">Open foot terminal</text>
    <text x="236" y="200" font-family="{f_mono}" font-size="14" fill="{p['accentGold']}">Mod+Space</text><text x="410" y="200" font-family="{f_ui}" font-size="14" fill="{p['textPrimary']}">Toggle Command Menu</text>
    <text x="236" y="232" font-family="{f_mono}" font-size="14" fill="{p['accentGold']}">Mod+R / Shift+R</text><text x="410" y="232" font-family="{f_ui}" font-size="14" fill="{p['textPrimary']}">Execute / Dismiss Δ Situation Command</text>
    <text x="236" y="264" font-family="{f_mono}" font-size="14" fill="{p['accentGold']}">Mod+Shift+F</text><text x="410" y="264" font-family="{f_ui}" font-size="14" fill="{p['textPrimary']}">Cycle Drive Form</text>
    <text x="236" y="296" font-family="{f_mono}" font-size="14" fill="{p['accentGold']}">Mod+Shift+N</text><text x="410" y="296" font-family="{f_ui}" font-size="14" fill="{p['textPrimary']}">Toggle Notifications DND</text>
    <text x="236" y="328" font-family="{f_mono}" font-size="14" fill="{p['accentGold']}">Mod+Escape</text><text x="410" y="328" font-family="{f_ui}" font-size="14" fill="{p['textPrimary']}">Pause Menu / Close Key Map</text>
  </g>
</svg>
"""
    script = """
var forms = ['ENGINEER', 'RESEARCH', 'FOCUS', 'PRESENT'];
var formIdx = 0;
function cycleDrive() {
  formIdx = (formIdx + 1) % forms.length;
  var el = document.getElementById('hud-drive-label');
  if (el) el.textContent = forms[formIdx];
}
function setPauseView(keymap) {
  var m = document.getElementById('pause-main');
  var k = document.getElementById('pause-keymap');
  var b1 = document.getElementById('btn-pause-main');
  var b2 = document.getElementById('btn-pause-keymap');
  if (!m || !k) return;
  m.classList.toggle('hidden', keymap);
  k.classList.toggle('hidden', !keymap);
  b1.classList.toggle('active', !keymap);
  b2.classList.toggle('active', keymap);
}
"""
    body = f"""
<section class="card">
  <h1>Visual System B — Dark Midnight Battle &amp; HUD</h1>
  <p>Full Niri + native Wayland HUD composition using <code>{p['surface0']}</code> midnight canvas,
  angled metallic Command Menu, angled <code>&Delta;</code> Situation Command ribbon, OpenMono Nerd Font terminal panes,
  sculpted curved HP/MP/Drive arcs (replacing the flat bordered card criticized in Phase 15), and PauseMenu + Key Map.</p>
</section>
<section class="card">
  <h2>1. Niri Scrollable Workspace, Command Deck, Situation Ribbon &amp; Curved Battle HUD</h2>
  <div class="controls">
    <button class="kh-btn active" onclick="cycleDrive()">Mod+Shift+F: Cycle Drive Form</button>
  </div>
  <div class="svg-frame">{desktop_svg}</div>
</section>
<section class="card">
  <h2>2. PauseMenu &amp; Key Map Overlay</h2>
  <div class="controls">
    <button id="btn-pause-main" class="kh-btn active" onclick="setPauseView(false)">Pause Menu</button>
    <button id="btn-pause-keymap" class="kh-btn" onclick="setPauseView(true)">Key Map View</button>
  </div>
  <div class="svg-frame">{pause_svg}</div>
</section>
"""
    return page_shell("System B — Dark Midnight HUD Mockup", "system-b-desktop.html", body, p, script)


def build_pages(p: dict[str, str]) -> dict[str, str]:
    return {
        "index.html": render_index(p),
        "system-a-title.html": render_system_a(p),
        "system-b-desktop.html": render_system_b(p),
    }


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Build or check offline Kingdom Hearts mockups.")
    parser.add_argument("--check", action="store_true", help="Exit nonzero if docs/mockups differs or has stale HTML")
    args = parser.parse_args(argv)

    palette = parse_palette(PALETTE_PATH)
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
