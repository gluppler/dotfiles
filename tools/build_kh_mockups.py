#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kh_desktop_mockup

ROOT = Path(__file__).resolve().parents[1]
PALETTE_PATH = ROOT / "theme/kingdom-hearts/palette.nix"
OUT_DIR = ROOT / "docs/mockups"
FONT_DIR = "../../kingdom-hearts/Kingdom%20Hearts%20ReCollection/Fonts/Optimised%20for%20Websites"
REPO_WALLPAPER_BASE = "../../kingdom-hearts/Kingdom%20Hearts%20ReCollection/Wallpapers/"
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
WALLPAPER_CSS = (
    ':root{--wp:url("__WP__")}'
    ".kh-wallpaper{position:absolute;inset:0;z-index:0;pointer-events:none;background:var(--wp) center/cover no-repeat;"
    "transition:opacity var(--slow) var(--ease)}"
    ".kh-wallpaper::after{content:\"\";position:absolute;inset:0}"
    ".kh-wallpaper.swap{opacity:0;transition-duration:var(--fast)}"
    ".wp{display:flex;flex-wrap:wrap;align-items:center;gap:8px 12px;margin:0 0 14px;font-size:14px;color:var(--text-muted)}"
    ".wp select{font:inherit;color:var(--text-primary);background:var(--surface1);border:1px solid var(--border);border-radius:var(--r);padding:6px 10px}"
    "@keyframes khGloveBob{50%{translate:14% 0}}"
)
WALLPAPER_JS = (
    "(()=>{const s=document.getElementById('wp-select'),w=document.querySelector('.kh-wallpaper');if(!s||!w)return;"
    "s.addEventListener('change',()=>{w.classList.add('swap');setTimeout(()=>{document.documentElement.style.setProperty('--wp',"
    "'url(\"'+'__BASE__'+encodeURIComponent(s.value)+'\")');w.classList.remove('swap')},140)})})();"
)


def wallpaper_picker() -> str:
    options = "".join(
        f'<option{" selected" if name == DEFAULT_WALLPAPER else ""}>{name}</option>' for name in WALLPAPERS
    )
    return (
        '<label class="wp"><span>Re:Collection wallpaper</span>'
        f'<select id="wp-select">{options}</select>'
        "<small>Loads from the local, git-ignored <code>kingdom-hearts/</code> folder in the primary worktree. "
        "The drawn sky shows when it is absent.</small></label>"
    )


WALLPAPER_LAYER = '<div class="kh-wallpaper" aria-hidden="true"></div>'
PAGES = (
    ("index.html", "Overview"),
    ("system-a-title.html", "Title screens"),
    ("system-b-desktop.html", "Desktop"),
)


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


def kebab(name: str) -> str:
    return re.sub(r"(?<=[a-z0-9])([A-Z])", r"-\1", name).lower()


def glove_symbol(p: dict[str, str]) -> str:
    ink = p["lightTextActive"]
    fill = "#ffffff"
    return (
        '<svg width="0" height="0" aria-hidden="true" style="position:absolute">'
        '<symbol id="glove" viewBox="-2 -1 50 33">'
        f'<path d="M 8,10 C 12,4 18,3 23,6 L 23,2 C 26,0 29,2 28,6 L 26,11 L 42,11 C 46,11 46,16 42,16 L 28,16 '
        f'C 31,17 31,21 27,21 C 30,22 29,26 25,26 C 27,27 25,30 20,29 L 9,25 Z" fill="{ink}" opacity=".3" transform="translate(2,3)"/>'
        f'<rect x="0" y="10" width="8" height="14" rx="2" fill="{fill}" stroke="{ink}" stroke-width="2"/>'
        f'<path d="M 8,10 C 11,4 17,3 22,7 L 23,2 C 25,0 29,1 28,5 L 25,11 L 42,11 C 46,11 46,16 42,16 L 27,16 '
        f'C 31,16 31,21 26,21 C 30,21 29,26 24,26 C 26,27 24,30 19,29 L 8,24 Z" fill="{fill}" stroke="{ink}" '
        f'stroke-width="2" stroke-linejoin="round"/>'
        f'<path d="M 22,16 L 28,16 M 21,21 L 26,21 M 13,12 Q 16,13 18,15 M 12,16 Q 15,17 17,19" fill="none" '
        f'stroke="{ink}" stroke-width="1.4" stroke-linecap="round"/>'
        "</symbol>"
        '<symbol id="crest" viewBox="-46 -46 92 106">'
        f'<path d="M 0,-36 C -26,-36 -44,-18 -44,4 C -44,32 0,58 0,58 C 0,58 44,32 44,4 C 44,-18 26,-36 0,-36 Z" '
        f'fill="none" stroke="currentColor" stroke-width="7" pathLength="100" class="crest-heart"/>'
        f'<path d="M -18,-38 L -10,-22 L 0,-42 L 10,-22 L 18,-38 L 15,-18 L -15,-18 Z" fill="{p["accentGold"]}" '
        f'stroke="{ink}" stroke-width="2" stroke-linejoin="round"/>'
        "</symbol></svg>"
    )


BASE_CSS = """
__FACES__
:root{__TOKENS__
--f-menu:"__fontMenu__","__fontUi__",system-ui,sans-serif;--f-title:"__fontTitle__",Georgia,serif;
--f-data:"__fontData__","__fontUi__",system-ui,sans-serif;--f-ui:"__fontUi__",system-ui,sans-serif;
--f-mono:"__fontMono__","__fontMonoFallback__",ui-monospace,SFMono-Regular,Menlo,monospace;
--ease:cubic-bezier(.16,1,.3,1);--fast:140ms;--base:220ms;--slow:420ms;--r:calc(var(--radius) * 1px)}
*{box-sizing:border-box}
html{background:var(--surface0);color:var(--text-primary);font:16px/1.5 var(--f-ui);color-scheme:dark}
body{margin:0;min-height:100vh}
a{color:var(--accent-info);text-underline-offset:.2em}
::selection{background:var(--accent-gold);color:var(--surface0)}
:focus-visible{outline:2px solid var(--accent-gold);outline-offset:3px;border-radius:var(--r)}
::-webkit-scrollbar{height:10px;width:10px}::-webkit-scrollbar-thumb{background:var(--border);border-radius:6px}
.site{display:flex;align-items:center;gap:24px;padding:14px max(16px,4vw);border-bottom:1px solid var(--border);
background:linear-gradient(180deg,var(--surface1),var(--surface0))}
.site b{font:600 15px/1 var(--f-menu);letter-spacing:.16em;color:var(--accent-gold);text-transform:uppercase}
.site nav{display:flex;gap:6px;margin-left:auto;flex-wrap:wrap}
.site nav a{padding:8px 14px;border:1px solid transparent;border-radius:var(--r);color:var(--text-primary);
text-decoration:none;font:500 14px/1 var(--f-ui);transition:border-color var(--fast),background var(--fast)}
.site nav a:hover{border-color:var(--border);background:var(--surface2)}
.site nav a[aria-current]{border-color:var(--accent-gold);color:var(--text-highlight)}
.page{max-width:1600px;margin:0 auto;padding:24px max(16px,3vw) 48px}
h1{font:400 clamp(26px,3vw,40px)/1.15 var(--f-menu);letter-spacing:.04em;margin:8px 0 6px;text-wrap:balance}
h2{font:400 22px/1.2 var(--f-menu);letter-spacing:.06em;margin:40px 0 12px;color:var(--text-highlight)}
.lede{max-width:70ch;color:var(--text-muted);margin:0 0 20px}
kbd{font:600 12px/1 var(--f-mono);padding:3px 6px;border:1px solid var(--border);border-bottom-width:2px;
border-radius:4px;background:var(--surface2);color:var(--text-highlight);white-space:nowrap}
.scroller{overflow-x:auto;padding-bottom:6px}
button{font:inherit}
.btn{padding:9px 14px;border-radius:var(--r);border:1px solid var(--border);background:var(--surface2);
color:var(--text-primary);cursor:pointer;transition:transform var(--fast) var(--ease),border-color var(--fast),background var(--fast)}
.btn:hover{border-color:var(--accent-info);background:var(--surface3)}
.btn:active{transform:translateY(1px) scale(.98)}
.btn[aria-pressed="true"]{border-color:var(--accent-gold);color:var(--text-highlight)}
@media (prefers-reduced-motion: reduce){*,*::before,*::after{animation-duration:1ms!important;
animation-iteration-count:1!important;transition-property:opacity,color,background-color,border-color,fill,stroke!important}}
html.away *,html.away *::before,html.away *::after{animation-play-state:paused!important}
"""


def page(p: dict[str, str], name: str, title: str, body: str, css: str = "", script: str = "") -> str:
    tokens = "".join(f"--{kebab(k)}:{v};" for k, v in p.items() if not k.startswith("font"))
    faces = "".join(
        f'@font-face{{font-family:"{p[k]}";src:local("{p[k]}"),url("{FONT_DIR}/{p[k]}.woff2") format("woff2");font-display:swap}}'
        for k in ("fontMenu", "fontTitle", "fontData")
    )
    base = BASE_CSS.replace("__TOKENS__", tokens).replace("__FACES__", faces)
    for key, value in p.items():
        base = base.replace(f"__{key}__", value)
    links = "".join(
        f'<a href="{href}"{" aria-current=\"page\"" if href == name else ""}>{label}</a>' for href, label in PAGES
    )
    return (
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        f"<title>{title}</title><style>{base}{WALLPAPER_CSS.replace('__WP__', REPO_WALLPAPER_BASE + quote(DEFAULT_WALLPAPER))}{css}</style></head><body>"
        f'{glove_symbol(p)}<header class="site"><b>NixOS · Niri · Kingdom Hearts</b><nav aria-label="Mockups">{links}</nav></header>'
        f"{body}<script>document.addEventListener('visibilitychange',()=>document.documentElement.classList.toggle('away',document.hidden));{WALLPAPER_JS.replace('__BASE__', REPO_WALLPAPER_BASE)}{script}</script></body></html>\n"
    )


INDEX_CSS = """
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:16px}
.card{display:block;padding:18px;border:1px solid var(--border);border-radius:calc(var(--r) * 2);background:var(--surface1);
text-decoration:none;color:inherit;transition:transform var(--base) var(--ease),border-color var(--base)}
a.card:hover{transform:translateY(-2px);border-color:var(--accent-info)}
.card h3{font:400 18px/1.2 var(--f-menu);letter-spacing:.08em;margin:12px 0 4px;color:var(--text-highlight)}
.card p{margin:0;color:var(--text-muted);font-size:14px}
.mini{position:relative;height:120px;border-radius:var(--r);overflow:hidden}
.mini.light{background:var(--light-canvas)}
.mini.light i{position:absolute;left:12%;right:10%;height:16px;border-bottom:1px solid var(--light-rule)}
.mini.light i:nth-child(1){top:28px}.mini.light i:nth-child(2){top:52px}.mini.light i:nth-child(3){top:76px}
.mini.light b{position:absolute;left:12%;width:70%;top:28px;height:16px;transform-origin:left;
background:linear-gradient(90deg,var(--light-select-bar-start),var(--light-select-bar-mid) 60%,transparent);
animation:sel 3.2s var(--ease) infinite}
.mini.light u{position:absolute;left:calc(12% - 12px);top:33px;width:7px;height:7px;border-radius:50%;
background:var(--light-cursor-glow);box-shadow:0 0 10px var(--light-cursor-glow);animation:selDot 3.2s var(--ease) infinite}
@keyframes sel{0%,22%{top:28px;transform:scaleX(1)}30%{transform:scaleX(.2)}38%,55%{top:52px;transform:scaleX(1)}
63%{transform:scaleX(.2)}71%,90%{top:76px;transform:scaleX(1)}100%{top:28px}}
@keyframes selDot{0%,22%{top:33px}38%,55%{top:57px}71%,90%{top:81px}100%{top:33px}}
.mini.dark{background:radial-gradient(120% 90% at 50% 0%,#1d4f86,var(--surface0) 70%)}
.mini.dark svg{position:absolute;right:10px;bottom:6px;width:72%}
.hp{animation:hp 3.6s var(--ease) infinite}.trail{animation:trail 3.6s var(--ease) infinite}
@keyframes hp{0%,20%{stroke-dasharray:80 100}28%,80%{stroke-dasharray:52 100}100%{stroke-dasharray:80 100}}
@keyframes trail{0%,34%{stroke-dasharray:80 100}52%,80%{stroke-dasharray:52 100}100%{stroke-dasharray:80 100}}
.mini.curve{background:var(--surface2)}
.mini.curve span{position:absolute;left:8%;bottom:16px;width:12px;height:12px;border-radius:50%;background:var(--accent-gold);
animation:ease 2.8s var(--ease) infinite}
@keyframes ease{0%,15%{left:8%}55%,100%{left:86%}}
.swatches{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:10px}
.sw{display:flex;gap:10px;align-items:center;padding:8px;border:1px solid var(--border);border-radius:var(--r);background:var(--surface1);font-size:13px}
.sw i{width:28px;height:28px;border-radius:var(--r);border:1px solid #ffffff22;flex:none}
.sw code{display:block;color:var(--text-muted);font:12px var(--f-mono)}
table{border-collapse:collapse;width:100%;max-width:980px;font-size:14px}
th,td{text-align:left;padding:8px 10px;border-bottom:1px solid var(--border);vertical-align:top}
th{color:var(--text-muted);font-weight:500}
"""


def render_index(p: dict[str, str]) -> str:
    swatches = "".join(
        f'<div class="sw"><i style="background:{v}"></i><span>{k}<code>{v}</code></span></div>'
        for k, v in p.items() if v.startswith("#")
    )
    motion = [
        ("Command cursor", "Selection slab and glove glide to the next command", "140 ms", "Colour change only"),
        ("Gauge change", "HP drains at once; the damage segment follows after 450 ms", "200 ms + 600 ms", "Value changes without travel"),
        ("Panel entry", "Each surface enters from the edge it belongs to and leaves faster", "220 ms in, 140 ms out", "Fade only"),
        ("World travel", "Workspaces move vertically, as Niri stacks them", "420 ms", "Instant switch"),
        ("Drive Form", "Screen edge washes in the form colour once", "600 ms", "Status label takes the form colour"),
        ("Ambient", "Light motes rise behind the windows in the Cinematic profile only", "14 to 24 s loops, paused when hidden", "Off"),
    ]
    rows = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in motion)
    hud = (
        '<svg viewBox="0 0 220 70" aria-hidden="true"><path d="M 190 8 A 30 30 0 0 0 166 54 L 10 54" fill="none" '
        'stroke="#ffffff1a" stroke-width="9" stroke-linecap="round" pathLength="100"/>'
        f'<path class="trail" d="M 190 8 A 30 30 0 0 0 166 54 L 10 54" fill="none" stroke="{p["stateDanger"]}" '
        'stroke-width="9" stroke-linecap="round" pathLength="100"/>'
        f'<path class="hp" d="M 190 8 A 30 30 0 0 0 166 54 L 10 54" fill="none" stroke="{p["gaugeHpEmerald"]}" '
        'stroke-width="9" stroke-linecap="round" pathLength="100"/>'
        f'<circle cx="190" cy="38" r="22" fill="{p["surface2"]}" stroke="#c9d2e3" stroke-width="3"/></svg>'
    )
    body = (
        '<main class="page"><h1>Kingdom Hearts desktop for NixOS and Niri</h1>'
        '<p class="lede">Design mockups for review. Each surface is keyboard driven and moves only to explain a change. '
        'Colours, radius and type come from <code>theme/kingdom-hearts/palette.nix</code>.</p>'
        '<div class="cards">'
        '<a class="card" href="system-a-title.html"><div class="mini light" aria-hidden="true"><i></i><i></i><i></i><b></b><u></u></div>'
        "<h3>Title screens</h3><p>Limine, Plymouth, the greeter and the browser start page in the light title-screen system.</p></a>"
        f'<a class="card" href="system-b-desktop.html"><div class="mini dark" aria-hidden="true">{hud}</div>'
        "<h3>Desktop</h3><p>Niri columns, Command Menu, gauges, Situation Command, World Map, Drive Forms and the Pause Menu.</p></a>"
        '<div class="card"><div class="mini curve" aria-hidden="true"><span></span></div>'
        "<h3>Motion</h3><p>Exponential ease-out for arrivals. Exits run faster than entries. Reduced motion keeps colour and state.</p></div>"
        "</div>"
        f"<h2>Motion rules</h2><div class=\"scroller\"><table><thead><tr><th>Change</th><th>What moves</th><th>Duration</th>"
        f"<th>Reduced motion</th></tr></thead><tbody>{rows}</tbody></table></div>"
        f'<h2>Palette tokens</h2><div class="swatches">{swatches}</div>'
        "<h2>References</h2><ul class=\"lede\"><li>Kingdom Hearts title screens and the Re:Collection pack under "
        "<code>&lt;primary_worktree&gt;/kingdom-hearts/</code> set the identity.</li>"
        "<li>Hyper Aero (GPL-3.0, visual reference only) sets the resting desktop: glass edge surfaces and an open centre.</li>"
        "<li>ProjectNier (MIT) sets the Pause Menu hierarchy: tabs, actions, a description and a work area.</li></ul></main>"
    )
    return page(p, "index.html", "Mockups", body, INDEX_CSS)


def render_system_b(p: dict[str, str]) -> str:
    body, css, script = kh_desktop_mockup.render(p)
    sky = '<div class="sky" aria-hidden="true">'
    assert body.count(sky) == 1
    body = body.replace(sky, WALLPAPER_LAYER + sky).replace('<div class="scroller">', wallpaper_picker() + '<div class="scroller">', 1)
    css += ".stage .kh-wallpaper::after{background:linear-gradient(180deg,#081329cc 0%,#0d2a5299 50%,#08172de6 100%)}"
    return page(p, "system-b-desktop.html", "Desktop mockup", body, css, script)


TITLE_CSS = """
.tpage{max-width:1680px;margin:0 auto;padding:16px max(16px,2vw) 40px}
.seg{display:inline-flex;gap:4px;padding:4px;border:1px solid var(--border);border-radius:calc(var(--r) * 2);background:var(--surface1);margin-bottom:14px}
.seg button{all:unset;cursor:pointer;padding:8px 14px;border-radius:var(--r);font:500 14px var(--f-ui);color:var(--text-muted);transition:background var(--fast),color var(--fast)}
.seg button[aria-selected="true"]{background:var(--surface3);color:var(--text-highlight)}
.screen{position:relative;container-type:inline-size;aspect-ratio:16/9;min-width:960px;overflow:hidden;border-radius:10px;
border:1px solid var(--light-rule);background:var(--light-canvas);color:var(--light-text-active);isolation:isolate}
.scene{position:absolute;inset:0;opacity:0;transform:translateY(1cqw);pointer-events:none;transition:opacity var(--slow) var(--ease),transform var(--slow) var(--ease)}
.scene.on{opacity:1;transform:none;pointer-events:auto}
.wm{position:absolute;color:var(--light-watermark);pointer-events:none}
.wm svg{width:100%;height:100%}
.logo{position:absolute;left:8cqw;top:7cqw;font:400 6cqw/1 var(--f-title);letter-spacing:.06em;color:#9aa3b2;
background:linear-gradient(180deg,#ffffff,#c9d2e3 45%,#6d7ea8);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;
filter:drop-shadow(.15cqw .2cqw 0 #18192333)}
.logo small{display:block;font:400 1.1cqw var(--f-menu);letter-spacing:.5em;-webkit-text-fill-color:#6d7ea8;margin-top:1cqw}
.menu{position:absolute;left:20cqw;top:26cqw;width:46cqw;margin:0;padding:0;list-style:none}
.menu li{position:relative;z-index:1;height:3cqw;padding-left:1.4cqw;display:flex;align-items:center;justify-content:space-between;
font:400 1.45cqw/1 var(--f-menu);letter-spacing:.08em;border-bottom:1px solid var(--light-rule);color:var(--light-text-active)}
.menu li small{font:500 .8cqw var(--f-mono);letter-spacing:0;color:var(--light-text-muted);padding-right:1cqw}
.menu .bar{position:absolute;z-index:0;left:0;top:0;width:100%;height:3cqw;transform-origin:left;
background:linear-gradient(90deg,var(--light-select-bar-start),var(--light-select-bar-mid) 55%,transparent);
transition:transform var(--fast) var(--ease)}
.menu .bar.sweep{animation:sweep var(--base) var(--ease)}
@keyframes sweep{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0 0 0 0)}}
.menu .dot{position:absolute;z-index:2;left:-.4cqw;top:1cqw;width:1cqw;height:1cqw;border-radius:50%;background:var(--light-cursor-glow);
box-shadow:0 0 .8cqw .2cqw var(--light-cursor-glow);transition:transform var(--fast) var(--ease);animation:glow 2.8s ease-in-out infinite}
@keyframes glow{50%{box-shadow:0 0 1.4cqw .5cqw var(--light-cursor-glow)}}
.desc{position:absolute;left:12cqw;right:12cqw;bottom:3cqw;height:3cqw;display:flex;align-items:center;justify-content:center;
font:400 1.1cqw var(--f-menu);letter-spacing:.04em;color:var(--light-text-active);
background:linear-gradient(90deg,transparent,var(--light-desc-strip) 18%,var(--light-desc-strip) 82%,transparent)}
.desc span{transition:opacity var(--fast)}.desc.swap span{opacity:0}
.timer{position:absolute;left:20cqw;top:43cqw;width:46cqw;font:500 .9cqw var(--f-mono);color:var(--light-text-muted)}
.timer i{display:block;height:2px;margin-top:.5cqw;background:var(--light-select-bar-start);transform-origin:left;transition:transform 1s linear}
.plym{position:absolute;inset:0;display:grid;place-items:center;align-content:center;gap:2cqw}
.plym svg{width:11cqw;height:13cqw;color:var(--light-select-bar-start)}
.crest-heart{stroke-dasharray:100;stroke-dashoffset:var(--off,100);transition:stroke-dashoffset 300ms linear}
.plym p{margin:0;font:400 1.1cqw var(--f-menu);letter-spacing:.2em;color:var(--light-text-muted);min-height:1.6cqw;transition:opacity var(--fast)}
.plym .prog{width:24cqw;height:.25cqw;background:var(--light-rule);overflow:hidden}
.plym .prog i{display:block;height:100%;background:var(--light-select-bar-start);transform-origin:left;transform:scaleX(var(--p,0));transition:transform 300ms linear}
.dev{position:absolute;left:3cqw;top:31cqw;font:400 1.5cqw var(--f-menu);letter-spacing:.6em;color:#9aa3b2;border-bottom:.15cqw solid #9aa3b2;padding:0 2cqw .4cqw 0}
.kh1{position:absolute;left:3cqw;top:38cqw;width:52cqw;margin:0;padding:0;list-style:none}
.kh1 li{position:relative;height:4.2cqw;display:flex;align-items:center;padding-left:5cqw;font:600 1.8cqw var(--f-menu);letter-spacing:.9em;color:#c0c6d0;transition:color var(--fast)}
.kh1 li.on{color:var(--light-text-active)}
.kh1 .rail{position:absolute;left:3.6cqw;right:0;top:3.1cqw;height:.9cqw;background:linear-gradient(90deg,#c0c6d0,#e4e9f2 70%,transparent);transition:transform var(--fast) var(--ease)}
.kh1 .sq{position:absolute;left:1cqw;top:.6cqw;width:2.6cqw;height:2.6cqw;border:.45cqw solid var(--light-cursor-bevel);
background:radial-gradient(circle,#ffd27a,var(--light-cursor-glow) 60%,#d97f12);transition:transform var(--fast) var(--ease)}
.pw{position:absolute;left:30cqw;top:39.4cqw;display:flex;gap:.6cqw;align-items:center;font:500 1cqw var(--f-mono);color:var(--light-text-muted)}
.pw i{width:.8cqw;height:.8cqw;border-radius:50%;background:var(--light-text-active);animation:pop var(--base) var(--ease)}
@keyframes pop{from{transform:scale(0)}}
.whiteout{position:absolute;inset:0;background:#fff;opacity:0;pointer-events:none;transition:opacity var(--slow)}
.whiteout.on{opacity:1}
.search{position:absolute;left:20cqw;top:20cqw;width:46cqw;padding:1cqw 1.4cqw;border:1px solid var(--light-rule);border-radius:2cqw;
font:400 1.2cqw var(--f-ui);color:var(--light-text-muted);background:#fff;box-shadow:0 .4cqw 1.4cqw #18192314}
.search b{color:var(--light-text-active);font-weight:500}
.caret{display:inline-block;width:2px;height:1.2cqw;background:var(--light-text-active);vertical-align:middle;animation:caret 1.1s steps(1) infinite}
@keyframes caret{50%{opacity:0}}
.hint{margin-top:12px;color:var(--text-muted);font-size:14px}
@media (prefers-reduced-motion: reduce){.menu .dot,.caret{animation:none}}
"""

SCENES = [
    ("boot", "Boot", "Limine"),
    ("splash", "Splash", "Plymouth"),
    ("login", "Sign in", "Greeter"),
    ("start", "Start page", "Browser"),
]

BOOT_ENTRIES = [
    ("NixOS · generation 142", "current", "Boot the current generation, built today from main."),
    ("NixOS · generation 141", "2 days", "Boot the previous generation if 142 misbehaves."),
    ("Recovery", "no theme", "Plain text console, no Plymouth, no greeter."),
    ("Firmware setup", "UEFI", "Restart into the ThinkPad firmware settings."),
]

START_ENTRIES = [
    ("Journal", "library", "Search the offline engineering library."),
    ("Electronics guide", "27 chapters", "Circuits, signals, RF and robotics with live figures."),
    ("NixOS options", "offline", "Search NixOS and Home Manager options without a network."),
    ("Wayland notes", "notes", "Layer shell, session lock and Niri IPC."),
]

LOG_LINES = [
    "Mounting /nix", "Starting systemd-networkd", "Starting iwd", "Starting BlueZ",
    "Starting PipeWire", "Reached graphical target",
]

TITLE_JS = """
const D=__DATA__,$=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const scr=$('#screen'),S={scene:0,boot:0,start:0,login:0,pw:0,left:5,timer:null};
function show(i){S.scene=i;$$('.scene').forEach((s,j)=>s.classList.toggle('on',j===i));$$('.seg button').forEach((b,j)=>b.setAttribute('aria-selected',j===i));
clearInterval(S.timer);if(D.scenes[i][0]==='boot')bootTimer();if(D.scenes[i][0]==='splash')splash();if(D.scenes[i][0]==='login')paintLogin();if(D.scenes[i][0]==='start')paintMenu('start');}
function desc(id,t){const d=$('#'+id+'Desc');d.classList.add('swap');setTimeout(()=>{d.firstChild.textContent=t;d.classList.remove('swap')},110)}
function paintMenu(id){const m=$('#'+id+'Menu'),li=m.querySelectorAll('li')[S[id]],bar=m.querySelector('.bar'),dot=m.querySelector('.dot');
bar.style.transform=`translateY(${li.offsetTop}px)`;bar.classList.remove('sweep');void bar.offsetWidth;bar.classList.add('sweep');
dot.style.transform=`translateY(${li.offsetTop}px)`;desc(id+'',D[id][S[id]][2])}
function bootTimer(){S.left=5;paintMenu('boot');tick();S.timer=setInterval(tick,1000)}
function tick(){$('#timer b').textContent=S.left;$('#timer i').style.transform=`scaleX(${S.left/5})`;
if(S.left<=0){clearInterval(S.timer);show(1)}S.left--}
function stopTimer(){clearInterval(S.timer);$('#timer').innerHTML='Timeout stopped. Enter boots the selected entry.<i style="transform:scaleX(0)"></i>'}
async function splash(){const lines=D.log;const h=$('.crest-heart'),p=$('#prog'),t=$('#plymText');
for(let k=0;k<=lines.length;k++){if(S.scene!==1)return;const f=k/lines.length;h.style.setProperty('--off',100-100*f);p.style.setProperty('--p',f);
t.style.opacity=0;await new Promise(r=>setTimeout(r,140));t.textContent=lines[k]||'Welcome';t.style.opacity=1;await new Promise(r=>setTimeout(r,520))}
setTimeout(()=>S.scene===1&&show(2),500)}
function paintLogin(){const items=$$('.kh1 li');items.forEach((l,i)=>l.classList.toggle('on',i===S.login));
const y=items[S.login].offsetTop;$('.kh1 .rail').style.transform=`translateY(${y}px)`;$('.kh1 .sq').style.transform=`translateY(${y}px)`}
const keys={boot:{ArrowDown:()=>{stopTimer();S.boot=(S.boot+1)%4;paintMenu('boot')},ArrowUp:()=>{stopTimer();S.boot=(S.boot+3)%4;paintMenu('boot')},Enter:()=>show(1)},
splash:{Escape:()=>show(2)},
login:{ArrowDown:()=>{S.login=(S.login+1)%3;paintLogin()},ArrowUp:()=>{S.login=(S.login+2)%3;paintLogin()},
Backspace:()=>{const p=$('#pw');p.lastElementChild&&p.lastElementChild.tagName==='I'&&p.lastElementChild.remove()},
Enter:()=>{const w=$('#whiteout');w.classList.add('on');setTimeout(()=>location.href='system-b-desktop.html',500)}},
start:{ArrowDown:()=>{S.start=(S.start+1)%4;paintMenu('start')},ArrowUp:()=>{S.start=(S.start+3)%4;paintMenu('start')}}};
scr.addEventListener('keydown',e=>{const id=D.scenes[S.scene][0],f=keys[id][e.key];if(f){e.preventDefault();f()}
else if(id==='login'&&e.key.length===1){const p=$('#pw');if(p.querySelectorAll('i').length<16)p.insertAdjacentHTML('beforeend','<i></i>')}});
$$('.seg button').forEach((b,i)=>b.addEventListener('click',()=>{show(i);scr.focus()}));
scr.addEventListener('click',()=>scr.focus());show(0);scr.focus({preventScroll:true});
"""


def watermarks() -> str:
    shapes = [
        ("6cqw", "6cqw", "70cqw", "8cqw", '<path d="M50 85 C20 60 5 45 5 28 C5 14 16 5 28 5 C38 5 46 11 50 20 C54 11 62 5 72 5 C84 5 95 14 95 28 C95 45 80 60 50 85Z" fill="none" stroke="currentColor" stroke-width="5"/>'),
        ("9cqw", "7cqw", "84cqw", "30cqw", '<path d="M15 80 L25 30 L40 55 L50 15 L60 55 L75 30 L85 80 Z" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round"/>'),
        ("7cqw", "7cqw", "4cqw", "48cqw", '<circle cx="50" cy="50" r="40" fill="none" stroke="currentColor" stroke-width="5"/><circle cx="50" cy="50" r="16" fill="currentColor"/>'),
    ]
    return "".join(
        f'<div class="wm" style="width:{w};height:{h};left:{x};top:{y}"><svg viewBox="0 0 100 100" aria-hidden="true">{s}</svg></div>'
        for w, h, x, y, s in shapes
    )


def kh3_menu(menu_id: str, entries: list[tuple[str, str, str]]) -> str:
    items = "".join(f"<li>{a}<small>{b}</small></li>" for a, b, _ in entries)
    return (
        f'<ol class="menu" id="{menu_id}Menu"><div class="bar"></div><i class="dot"></i>{items}</ol>'
        f'<p class="desc" id="{menu_id}Desc"><span></span></p>'
    )


def render_system_a(p: dict[str, str]) -> str:
    data = {"scenes": SCENES, "boot": BOOT_ENTRIES, "start": START_ENTRIES, "log": LOG_LINES}
    seg = "".join(f'<button type="button" role="tab">{label} · {tool}</button>' for _, label, tool in SCENES)
    boot = (
        f'<div class="scene" data-scene="boot">{watermarks()}<div class="logo">NixOS · Niri<small>Limine · ThinkPad T14</small></div>'
        f'{kh3_menu("boot", BOOT_ENTRIES)}<p class="timer" id="timer">Booting in <b>5</b> s<i></i></p></div>'
    )
    splash = (
        '<div class="scene" data-scene="splash"><div class="plym"><svg aria-hidden="true"><use href="#crest"/></svg>'
        '<p id="plymText">Loading</p><div class="prog" id="prog"><i></i></div></div></div>'
    )
    login = (
        f'<div class="scene" data-scene="login">{watermarks()}<div class="logo" style="left:3cqw;top:5cqw">NixOS<small>Wayland greeter</small></div>'
        '<p class="dev">SIGN IN TO NIRI</p><ol class="kh1"><div class="rail"></div><div class="sq"></div>'
        '<li>USER</li><li>SESSION · NIRI</li><li>POWER</li></ol>'
        '<div class="pw" id="pw">Password</div><div class="whiteout" id="whiteout"></div></div>'
    )
    start = (
        f'<div class="scene" data-scene="start">{watermarks()}'
        '<div class="search">Search the library <b>niri layer-shell</b><span class="caret"></span></div>'
        f'{kh3_menu("start", START_ENTRIES)}</div>'
    )
    body = (
        '<main class="tpage"><h1>Title screens</h1><p class="lede">The light system from the Kingdom Hearts title screens: '
        "a pale canvas, faint emblems, a sky-blue selection bar that sweeps to the chosen entry, a glowing cursor and a description strip. "
        "Boot runs on into the splash and the greeter, as it will on the machine.</p>"
        f'<div class="seg" role="tablist">{seg}</div>{wallpaper_picker()}'
        f'<div class="scroller"><section class="screen" id="screen" tabindex="0" aria-label="Title screen mockup">{WALLPAPER_LAYER}{boot}{splash}{login}{start}</section></div>'
        '<p class="hint"><kbd>↑</kbd><kbd>↓</kbd> move. <kbd>Enter</kbd> boots or signs in. Any key stops the Limine timeout. '
        "Type to fill the password, then <kbd>Enter</kbd> opens the desktop mockup.</p></main>"
    )
    script = TITLE_JS.replace("__DATA__", json.dumps(data, ensure_ascii=False))
    css = TITLE_CSS + (".screen .kh-wallpaper::after{background:linear-gradient(90deg,var(--light-canvas) 0%,"
                       "color-mix(in srgb,var(--light-canvas) 94%,transparent) 58%,transparent 79%)}")
    return page(p, "system-a-title.html", "Title screen mockup", body, css, script)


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
    pages = build_pages(parse_palette(PALETTE_PATH))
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
    sys.exit(main(sys.argv[1:]))
