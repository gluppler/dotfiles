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


def page_shell(title: str, active: str, body: str, p: dict[str, str]) -> str:
    nav_links = [
        ("index.html", "Overview &amp; Tokens"),
        ("system-a-title.html", "System A: Light Title-Screen"),
        ("system-b-desktop.html", "System B: Dark Midnight HUD"),
    ]
    nav_html = "".join(
        f'<a class="nav{" active" if href == active else ""}" href="{href}">{label}</a>'
        for href, label in nav_links
    )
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
  gap: 12px;
  padding: 14px 24px;
  background: var(--surface1);
  border-bottom: 1px solid var(--border);
}}
header.topbar .brand {{
  font-weight: 700;
  color: var(--accentGold);
  letter-spacing: 0.08em;
  text-transform: uppercase;
  margin-right: auto;
}}
header.topbar a.nav {{
  color: var(--textPrimary);
  text-decoration: none;
  padding: 6px 12px;
  border-radius: {p['radius']}px;
  border: 1px solid transparent;
}}
header.topbar a.nav.active, header.topbar a.nav:hover {{
  background: var(--surface3);
  border-color: var(--accentGold);
  color: var(--textHighlight);
}}
main {{ max-width: 1220px; margin: 0 auto; padding: 24px; }}
h1, h2, h3 {{ color: var(--textHighlight); margin-top: 0; }}
.card {{
  background: var(--surface1);
  border: 1px solid var(--border);
  border-radius: {p['radius']}px;
  padding: 18px;
  margin-bottom: 22px;
}}
.svg-frame {{
  width: 100%;
  overflow: hidden;
  border-radius: {p['radius']}px;
  border: 1px solid var(--border);
  background: var(--surface0);
}}
svg {{ display: block; width: 100%; height: auto; }}
table.tokens {{ width: 100%; border-collapse: collapse; font-size: 14px; }}
table.tokens th, table.tokens td {{
  text-align: left;
  padding: 8px 10px;
  border-bottom: 1px solid var(--border);
}}
.swatch {{
  display: inline-block;
  width: 18px;
  height: 18px;
  border-radius: 3px;
  vertical-align: middle;
  margin-right: 8px;
  border: 1px solid var(--textMuted);
}}
code {{
  font-family: "{p['fontMono']}", monospace;
  background: var(--surface2);
  padding: 2px 6px;
  border-radius: 3px;
  color: var(--textHighlight);
}}
"""
    return (
        "<!DOCTYPE html>\n"
        '<html lang="en">\n<head>\n<meta charset="utf-8"/>\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1"/>\n'
        f"<title>{html.escape(title)}</title>\n"
        f"<style>{css}</style>\n"
        "</head>\n<body>\n"
        f'<header class="topbar"><span class="brand">Kingdom Hearts NixOS + Niri Mockups</span>{nav_html}</header>\n'
        f"<main>\n{body}\n</main>\n</body>\n</html>\n"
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
  Designed to resolve the Phase 15 visual critique: System A uses airy KH1/KHFM/KH3 title-screen geometry,
  while System B replaces flat bordered status cards with sculpted curved battle gauges and metallic-beveled command bars.</p>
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
  <text x="72" y="96" font-family="{p['fontTitle']}, Inter, sans-serif" font-size="36" font-weight="700" fill="{p['lightTextActive']}" letter-spacing="3">NIXOS · NIRI</text>
  <line x1="72" y1="112" x2="490" y2="112" stroke="{p['lightRule']}" stroke-width="2"/>
  <text x="72" y="132" font-family="{p['fontMenu']}, Inter, sans-serif" font-size="12" fill="{p['lightTextMuted']}" letter-spacing="3">DEVELOPED ON THINKPAD T14 GEN 2 · LIMINE BOOT</text>
  <rect x="66" y="196" width="430" height="38" rx="4" fill="url(#kh3bar)"/>
  <rect x="74" y="206" width="18" height="18" rx="3" fill="{p['lightCursorBevel']}"/>
  <circle cx="83" cy="215" r="6" fill="url(#amberGlow)"/>
  <text x="108" y="221" font-family="{p['fontMenu']}, Inter, sans-serif" font-size="18" font-weight="700" fill="{p['lightTextActive']}">NixOS 26.05 · Niri (28fa23d)</text>
  <text x="108" y="264" font-family="{p['fontMenu']}, Inter, sans-serif" font-size="18" fill="{p['lightTextActive']}">Previous Generation (e9d44f5)</text>
  <text x="108" y="306" font-family="{p['fontMenu']}, Inter, sans-serif" font-size="18" fill="{p['lightTextActive']}">Recovery (Theme-Free TTY)</text>
  <text x="108" y="348" font-family="{p['fontMenu']}, Inter, sans-serif" font-size="18" fill="{p['lightTextMuted']}">Firmware Setup (UEFI)</text>
  <rect x="110" y="458" width="740" height="44" rx="6" fill="{p['lightDescStrip']}" opacity="0.9"/>
  <text x="480" y="485" text-anchor="middle" font-family="{p['fontUi']}, sans-serif" font-size="14" fill="{p['lightTextActive']}">Boot Linux 7.3.6 · Btrfs zstd · Niri Wayland Session · Auto-boot in 4s</text>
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
  <text x="72" y="96" font-family="{p['fontTitle']}, Inter, sans-serif" font-size="34" font-weight="700" fill="{p['lightTextActive']}" letter-spacing="2">WAYLAND GREETER</text>
  <line x1="72" y1="112" x2="470" y2="112" stroke="{p['lightRule']}" stroke-width="2"/>
  <text x="72" y="132" font-family="{p['fontMenu']}, Inter, sans-serif" font-size="12" fill="{p['lightTextMuted']}" letter-spacing="2">USER: GLUPPLER · SESSION: NIRI</text>
  <rect x="72" y="185" width="380" height="40" rx="4" fill="#ffffff" stroke="{p['lightSelectBarStart']}" stroke-width="2"/>
  <text x="88" y="210" font-family="{p['fontMono']}, monospace" font-size="16" fill="{p['lightTextActive']}">••••••••••••</text>
  <rect x="66" y="252" width="390" height="36" rx="4" fill="url(#kh3barG)"/>
  <rect x="74" y="261" width="16" height="16" rx="3" fill="{p['lightCursorBevel']}"/>
  <circle cx="82" cy="269" r="5" fill="{p['lightCursorGlow']}"/>
  <text x="104" y="276" font-family="{p['fontMenu']}, Inter, sans-serif" font-size="17" font-weight="700" fill="{p['lightTextActive']}">Continue to Niri</text>
  <text x="104" y="316" font-family="{p['fontMenu']}, Inter, sans-serif" font-size="16" fill="{p['lightTextActive']}">Switch Session (Niri / TTY)</text>
  <text x="104" y="352" font-family="{p['fontMenu']}, Inter, sans-serif" font-size="16" fill="{p['lightTextMuted']}">Suspend · Reboot · Power Off</text>
  <rect x="110" y="458" width="740" height="44" rx="6" fill="{p['lightDescStrip']}" opacity="0.9"/>
  <text x="480" y="485" text-anchor="middle" font-family="{p['fontUi']}, sans-serif" font-size="14" fill="{p['lightTextActive']}">Enter passphrase and press Return · Tab cycles actions cleanly</text>
</svg>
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
  <h2>2. Wayland Kingdom Hearts Greeter</h2>
  <div class="svg-frame">{greeter_svg}</div>
</section>
"""
    return page_shell("System A — Light Title-Screen Mockup", "system-a-title.html", body, p)


def render_system_b(p: dict[str, str]) -> str:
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
    <rect width="650" height="400" rx="6" fill="{p['surface1']}" stroke="{p['accentGold']}" stroke-width="2"/>
    <rect x="0" y="0" width="650" height="28" rx="6" fill="{p['surface2']}"/>
    <text x="14" y="19" font-family="{p['fontMono']}, monospace" font-size="12" fill="{p['accentGold']}">foot · tmux [0:nvim*] · OpenMono Nerd Font</text>
    <text x="18" y="60" font-family="{p['fontMono']}, monospace" font-size="14" fill="{p['accentInfo']}">fn control_loop(&amp;mut self, dt: f32) -&gt; Torque {{</text>
    <text x="34" y="84" font-family="{p['fontMono']}, monospace" font-size="14" fill="{p['textPrimary']}">let err = self.q_ref - self.q_meas;</text>
    <text x="34" y="108" font-family="{p['fontMono']}, monospace" font-size="14" fill="{p['textPrimary']}">let tau = self.kp * err - self.kd * self.dq;</text>
    <text x="34" y="132" font-family="{p['fontMono']}, monospace" font-size="14" fill="{p['gaugeHpEmerald']}">tau.clamp(-self.max_tau, self.max_tau)</text>
    <text x="18" y="156" font-family="{p['fontMono']}, monospace" font-size="14" fill="{p['accentInfo']}">}}</text>
    <rect x="0" y="376" width="650" height="24" fill="{p['surface2']}"/>
    <text x="14" y="392" font-family="{p['fontMono']}, monospace" font-size="12" fill="{p['textHighlight']}">NORMAL  src/foc_loop.rs  utf-8  ln 42  WS 1 [Engineering]</text>
  </g>

  <g transform="translate(694,22)">
    <rect width="400" height="260" rx="6" fill="{p['surface1']}" stroke="{p['border']}" stroke-width="2"/>
    <rect x="0" y="0" width="400" height="28" rx="6" fill="{p['surface2']}"/>
    <text x="14" y="19" font-family="{p['fontMono']}, monospace" font-size="12" fill="{p['textPrimary']}">yazi · ~/dotfiles</text>
    <text x="16" y="58" font-family="{p['fontMono']}, monospace" font-size="13" fill="{p['accentGold']}">&gt; library/electronics/</text>
    <text x="16" y="82" font-family="{p['fontMono']}, monospace" font-size="13" fill="{p['textPrimary']}">  modules/system/</text>
    <text x="16" y="106" font-family="{p['fontMono']}, monospace" font-size="13" fill="{p['textPrimary']}">  tools/mem_kib_audit.py</text>
    <text x="16" y="130" font-family="{p['fontMono']}, monospace" font-size="13" fill="{p['textMuted']}">  docs/mockups/</text>
  </g>

  <g transform="translate(730,300)">
    <polygon points="18,0 364,0 350,46 4,46" fill="{p['surface2']}" stroke="{p['accentInfo']}" stroke-width="1.5"/>
    <text x="26" y="21" font-family="{p['fontMenu']}, Inter, sans-serif" font-size="12" font-weight="700" fill="{p['accentGold']}">NIXOS-EVAL COMPLETE</text>
    <text x="26" y="37" font-family="{p['fontUi']}, sans-serif" font-size="11" fill="{p['textPrimary']}">89 tests passed · DND Off · Mod+Shift+N to mute</text>
  </g>

  <g transform="translate(26,386)">
    <polygon points="0,0 245,0 228,34 0,34" fill="url(#sitRibbon)"/>
    <polygon points="16,8 28,26 4,26" fill="{p['surface0']}"/>
    <text x="38" y="22" font-family="{p['fontMenu']}, Inter, sans-serif" font-size="13" font-weight="700" fill="{p['surface0']}">Δ  REBUILD / VERIFY (Mod+R)</text>
  </g>

  <g transform="translate(26,430)">
    <polygon points="0,0 210,0 198,24 0,24" fill="{p['surface2']}" stroke="{p['accentMutedGold']}" stroke-width="1.5"/>
    <text x="14" y="16" font-family="{p['fontMenu']}, Inter, sans-serif" font-size="12" font-weight="700" fill="{p['accentGold']}" letter-spacing="2">COMMAND</text>
    <polygon points="0,30 248,30 236,64 0,64" fill="url(#cmdSel)" stroke="{p['accentGold']}" stroke-width="1.5"/>
    <circle cx="18" cy="47" r="6" fill="{p['lightCursorGlow']}"/>
    <text x="34" y="52" font-family="{p['fontMenu']}, Inter, sans-serif" font-size="15" font-weight="700" fill="{p['textHighlight']}">LAUNCH / ATTACK</text>
    <polygon points="0,70 232,70 220,102 0,102" fill="{p['surface1']}" stroke="{p['border']}" stroke-width="1.5"/>
    <text x="34" y="91" font-family="{p['fontMenu']}, Inter, sans-serif" font-size="14" fill="{p['textPrimary']}">WINDOWS / MAGIC</text>
    <polygon points="0,108 232,108 220,140 0,140" fill="{p['surface1']}" stroke="{p['border']}" stroke-width="1.5"/>
    <text x="34" y="129" font-family="{p['fontMenu']}, Inter, sans-serif" font-size="14" fill="{p['textPrimary']}">WORKSPACES / ITEMS</text>
    <polygon points="0,146 232,146 220,178 0,178" fill="{p['surface1']}" stroke="{p['border']}" stroke-width="1.5"/>
    <text x="34" y="167" font-family="{p['fontMenu']}, Inter, sans-serif" font-size="14" fill="{p['accentInfo']}">SYSTEM / DRIVE FORM</text>
  </g>

  <g transform="translate(760,410)">
    <path d="M 30 165 A 120 120 0 0 1 250 95" fill="none" stroke="{p['surface2']}" stroke-width="14" stroke-linecap="round"/>
    <path d="M 30 165 A 120 120 0 0 1 225 98" fill="none" stroke="{p['gaugeHpEmerald']}" stroke-width="10" stroke-linecap="round"/>
    <path d="M 55 182 A 95 95 0 0 1 245 128" fill="none" stroke="{p['surface2']}" stroke-width="12" stroke-linecap="round"/>
    <path d="M 55 182 A 95 95 0 0 1 215 135" fill="none" stroke="{p['gaugeMpCobalt']}" stroke-width="8" stroke-linecap="round"/>
    <path d="M 85 196 L 245 196" fill="none" stroke="{p['surface2']}" stroke-width="10" stroke-linecap="round"/>
    <path d="M 85 196 L 208 196" fill="none" stroke="{p['gaugeDriveCyan']}" stroke-width="6" stroke-linecap="round"/>
    <circle cx="272" cy="145" r="44" fill="{p['surface1']}" stroke="{p['accentGold']}" stroke-width="3"/>
    <text x="272" y="139" text-anchor="middle" font-family="{p['fontData']}, OpenMono Nerd Font, monospace" font-size="11" fill="{p['accentGold']}">DRIVE FORM</text>
    <text x="272" y="158" text-anchor="middle" font-family="{p['fontMenu']}, Inter, sans-serif" font-size="13" font-weight="700" fill="{p['textHighlight']}">ENGINEER</text>
    <text x="32" y="140" font-family="{p['fontData']}, OpenMono Nerd Font, monospace" font-size="12" fill="{p['gaugeHpEmerald']}">HP 94% AC</text>
    <text x="64" y="164" font-family="{p['fontData']}, OpenMono Nerd Font, monospace" font-size="12" fill="{p['accentInfo']}">MP 118 MiB USED</text>
    <text x="86" y="186" font-family="{p['fontData']}, OpenMono Nerd Font, monospace" font-size="11" fill="{p['gaugeDriveCyan']}">DRIVE 78% · WS 1 · LOCKED: nvim</text>
  </g>
</svg>
"""
    body = f"""
<section class="card">
  <h1>Visual System B — Dark Midnight Battle &amp; HUD</h1>
  <p>Full Niri + native Wayland HUD composition using <code>{p['surface0']}</code> midnight canvas,
  angled metallic Command Menu, angled <code>&Delta;</code> Situation Command ribbon, OpenMono Nerd Font terminal panes,
  and sculpted curved HP/MP/Drive arcs (replacing the flat bordered card criticized in Phase 15).</p>
</section>
<section class="card">
  <h2>Niri Scrollable Workspace, Command Deck, Situation Ribbon &amp; Curved Battle HUD</h2>
  <div class="svg-frame">{desktop_svg}</div>
</section>
"""
    return page_shell("System B — Dark Midnight HUD Mockup", "system-b-desktop.html", body, p)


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
