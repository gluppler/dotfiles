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
REPO_ICON_BASE = REPO_WALLPAPER_BASE.replace("Wallpapers/", "Minimal/")
MENU_GLOVE = REPO_ICON_BASE.replace("Minimal/", "Detailed/") + "Config/Menu%20Glove.png"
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
    ".wp{display:flex;flex-wrap:wrap;align-items:center;gap:.5rem .75rem;margin:0 0 .875rem;font-size:.875rem;color:var(--text-muted)}"
    ".wp select{font:inherit;color:var(--text-primary);background:var(--surface1);border:.0625rem solid var(--border);border-radius:var(--r);padding:.375rem .625rem}"
    "@keyframes khGloveBob{50%{translate:14% 0}}"
)
WALLPAPER_JS = (
    "(()=>{const s=document.getElementById('wp-select'),w=document.querySelector('.kh-wallpaper');if(!s||!w)return;"
    "s.addEventListener('change',()=>{w.classList.add('swap');setTimeout(()=>{document.documentElement.style.setProperty('--wp',"
    "'url(\"'+'__BASE__'+encodeURIComponent(s.value)+'\")');w.classList.remove('swap')},140)})})();"
)
ICON_JS = """
const menuGlove='__GLOVE_URL__';
function loadLocalIcons(container=document) {
  for (const icon of container.querySelectorAll('[data-kh-icon]')) {
    if (icon.dataset.iconRequested || (container===document && icon.closest('#cmd,#pause,#map,#drive'))) continue;
    icon.dataset.iconRequested='true';
    const source=new Image();
    const glove=icon.dataset.khIcon==='glove';
    source.src=glove?menuGlove:'__ICON_BASE__'+encodeURI(icon.dataset.khIcon);
    source.decode().then(()=>{
      const view=icon.viewBox.baseVal;
      const image=document.createElementNS(icon.namespaceURI,'image');
      for (const key of ['x','y','width','height']) image.setAttribute(key,view[key]);
      if(glove) {
        const size=Math.min(view.width,view.height/.7);
        image.setAttribute('x',view.x+(view.width-size)/2);
        image.setAttribute('y',view.y-size*.216);
        image.setAttribute('width',size);
        image.setAttribute('height',size);
      }
      image.setAttribute('href',source.src);
      icon.replaceChildren(image);
      icon.dataset.iconLoaded='true';
    }).catch(()=>{});
  }
}
loadLocalIcons();
const pointer=new Image();
pointer.alt='';
pointer.className='kh-mouse-glove';
pointer.src='../../theme/kingdom-hearts/pointer-glove.svg';
pointer.decode().then(()=>{
  document.body.append(pointer);
  const root=document.documentElement;
  const hide=()=>root.classList.remove('kh-mouse');
  document.addEventListener('pointermove', e=>{
    if(e.pointerType!=='mouse'||e.target.closest('input,textarea,[contenteditable],pre')) {hide();return}
    pointer.style.translate=`${100*e.clientX/innerWidth}vw ${100*e.clientY/innerHeight}vh`;
    pointer.classList.toggle('on-link',e.target.closest('a[href],button:not(:disabled),summary,[role=button],[role=link]')!==null);
    root.classList.add('kh-mouse');
  });
  root.addEventListener('pointerleave',hide);
  addEventListener('blur',hide);
}).catch(()=>{});
"""


def wallpaper_picker() -> str:
    options = "".join(
        f'<option{" selected" if name == DEFAULT_WALLPAPER else ""}>{name}</option>'
        for name in WALLPAPERS
    )
    note = (
        "<code>kingdom-hearts/</code> 内の画像を使用。画像がなければ標準背景を表示。"
    )
    return f'<label class="wp"><span>Re:Collection 壁紙</span><select id="wp-select">{options}</select><small>{note}</small></label>'


WALLPAPER_LAYER = '<div class="kh-wallpaper" aria-hidden="true"></div>'
PAGES = (
    ("index.html", "概要"),
    ("system-a-title.html", "起動画面"),
    ("system-b-desktop.html", "作業環境"),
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
        '<symbol id="glove" data-kh-icon="glove" viewBox="-2 -1 50 33">'
        f'<path d="M 8,10 C 12,4 18,3 23,6 L 23,2 C 26,0 29,2 28,6 L 26,11 L 42,11 C 46,11 46,16 42,16 L 28,16 '
        f'C 31,17 31,21 27,21 C 30,22 29,26 25,26 C 27,27 25,30 20,29 L 9,25 Z" fill="{ink}" opacity=".3" transform="translate(2,3)"/>'
        f'<rect x="0" y="10" width="8" height="14" rx="2" fill="{fill}" stroke="{ink}" stroke-width="2"/>'
        f'<path d="M 8,10 C 11,4 17,3 22,7 L 23,2 C 25,0 29,1 28,5 L 25,11 L 42,11 C 46,11 46,16 42,16 L 27,16 '
        f'C 31,16 31,21 26,21 C 30,21 29,26 24,26 C 26,27 24,30 19,29 L 8,24 Z" fill="{fill}" stroke="{ink}" '
        f'stroke-width="2" stroke-linejoin="round"/>'
        f'<path d="M 22,16 L 28,16 M 21,21 L 26,21 M 13,12 Q 16,13 18,15 M 12,16 Q 15,17 17,19" fill="none" '
        f'stroke="{ink}" stroke-width="1.4" stroke-linecap="round"/>'
        "</symbol>"
        '<symbol id="crest" data-kh-icon="Config/Emblem.png" viewBox="-46 -46 92 106">'
        f'<path d="M 0,-36 C -26,-36 -44,-18 -44,4 C -44,32 0,58 0,58 C 0,58 44,32 44,4 C 44,-18 26,-36 0,-36 Z" '
        f'fill="none" stroke="currentColor" stroke-width="7" pathLength="100" class="crest-heart"/>'
        f'<path d="M -18,-38 L -10,-22 L 0,-42 L 10,-22 L 18,-38 L 15,-18 L -15,-18 Z" fill="{p["accentGold"]}" '
        f'stroke="{ink}" stroke-width="2" stroke-linejoin="round"/>'
        "</symbol></svg>"
    )


BASE_CSS = """
@font-face{font-family:"Kingdom Hearts Display";src:url("../../theme/kingdom-hearts/fonts/datascape-jp.woff2") format("woff2");font-weight:100 900;font-display:swap}
__FACES__
:root{__TOKENS__
--f-kh:"Kingdom Hearts Display","Noto Sans CJK JP","Hiragino Sans",sans-serif;
--ease:cubic-bezier(.16,1,.3,1);--fast:140ms;--base:220ms;--slow:420ms;--r:calc(var(--radius) * .0625rem)}
*{box-sizing:border-box}
html{background:var(--surface0);color:var(--text-primary);font:500 1rem/1.5 var(--f-kh);font-synthesis:none;letter-spacing:.015em;color-scheme:dark}
body{margin:0;min-height:100vh}
a{color:var(--accent-info);text-underline-offset:.2em}
::selection{background:var(--accent-gold);color:var(--surface0)}
:focus-visible{outline:.125rem solid var(--accent-gold);outline-offset:.1875rem;border-radius:var(--r)}
::-webkit-scrollbar{height:.625rem;width:.625rem}::-webkit-scrollbar-thumb{background:var(--border);border-radius:.375rem}
.site{display:flex;align-items:center;gap:1.5rem;padding:.875rem max(1rem,4vw);border-bottom:.0625rem solid var(--border);
background:linear-gradient(180deg,var(--surface1),var(--surface0))}
.site b{font:600 .9375rem/1 var(--f-kh);color:var(--accent-gold);text-transform:uppercase}
.site nav{display:flex;gap:.375rem;margin-left:auto;flex-wrap:wrap}
.site nav a{padding:.5rem .875rem;border:.0625rem solid transparent;border-radius:var(--r);color:var(--text-primary);
text-decoration:none;font:500 .875rem/1 var(--f-kh);transition:border-color var(--fast),background var(--fast)}
.site nav a:hover{border-color:var(--border);background:var(--surface2)}
.site nav a[aria-current]{border-color:var(--accent-gold);color:var(--text-highlight)}
.page{margin:0 auto;padding:1.5rem max(1rem,3vw) 3rem}
h1{font:400 clamp(1.625rem,3vw,2.5rem)/1.15 var(--f-kh);margin:.5rem 0 .375rem;text-wrap:balance}
h2{font:400 1.375rem/1.2 var(--f-kh);margin:2.5rem 0 .75rem;color:var(--text-highlight)}
.lede{max-width:70ch;color:var(--text-muted);margin:0 0 1.25rem}
kbd{font:600 .75rem/1 var(--f-kh);padding:.1875rem .375rem;border:.0625rem solid var(--border);border-bottom-width:.125rem;
border-radius:.25rem;background:var(--surface2);color:var(--text-highlight);white-space:nowrap}
.scroller{overflow-x:auto;padding-bottom:.375rem}
[data-display] body{display:grid;place-content:center;min-height:100dvh;overflow:hidden}
[data-display] .site,[data-display] main>:not(.scroller){display:none}
[data-display] main{display:contents}
[data-display] .scroller{padding:0}
[data-display] :is(.stage,.screen){width:min(100vw,calc(100dvh * 16 / 9));min-width:0;margin:auto}
.kh-mouse-glove{display:none;position:fixed;inset:0 auto auto 0;width:2.75rem;aspect-ratio:1;
pointer-events:none;z-index:100;transform-origin:0 0;transform:rotate(var(--glove-angle,-36deg)) translate(-38%,-6%)}
.kh-mouse-glove.on-link{--glove-angle:5deg}
.kh-mouse,.kh-mouse *{cursor:none!important}
.kh-mouse .kh-mouse-glove{display:block}

button{font:inherit}
code,kbd,pre,input,select{font-family:inherit}
.btn{padding:.5625rem .875rem;border-radius:var(--r);border:.0625rem solid var(--border);background:var(--surface2);
color:var(--text-primary);cursor:pointer;transition:transform var(--fast) var(--ease),border-color var(--fast),background var(--fast)}
.btn:hover{border-color:var(--accent-info);background:var(--surface3)}
.btn:active{transform:translateY(.0625rem) scale(.98)}
.btn[aria-pressed="true"]{border-color:var(--accent-gold);color:var(--text-highlight)}
@media (prefers-reduced-motion: reduce){*,*::before,*::after{animation-duration:1ms!important;
animation-iteration-count:1!important;transition-property:opacity,color,background-color,border-color,fill,stroke!important}}
html.away *,html.away *::before,html.away *::after{animation-play-state:paused!important}
"""


def page(p: dict[str, str], name: str, title: str, body: str, css: str = "", script: str = "") -> str:
    tokens = "".join(f"--{kebab(k)}:{v};" for k, v in p.items() if not k.startswith("font"))
    clock_face = p["fontData"]
    faces = (
        f'@font-face{{font-family:"Kingdom Hearts Display";src:local("{clock_face}"),'
        f'url("{FONT_DIR}/{clock_face}.woff2") format("woff2");font-weight:100 900;font-display:swap;'
        'unicode-range:U+0000-2FFF}'
    )
    base = BASE_CSS.replace("__TOKENS__", tokens).replace("__FACES__", faces)
    for key, value in p.items():
        base = base.replace(f"__{key}__", value)
    links = "".join(
        f'<a href="{href}"{" aria-current=\"page\"" if href == name else ""}>{label}</a>' for href, label in PAGES
    )
    assets = WALLPAPER_JS.replace("__BASE__", REPO_WALLPAPER_BASE) + (
        ICON_JS.replace("__ICON_BASE__", REPO_ICON_BASE).replace("__GLOVE_URL__", MENU_GLOVE)
    )
    return (
        '<!doctype html><html lang="ja"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        f"<title>{title}</title><style>{base}{WALLPAPER_CSS.replace('__WP__', REPO_WALLPAPER_BASE + quote(DEFAULT_WALLPAPER))}{css}</style></head><body>"
        f'{glove_symbol(p)}<header class="site"><b>NixOS · Kingdom Hearts</b><nav aria-label="試作一覧">{links}</nav></header>'
        f"{body}<script>document.documentElement.toggleAttribute('data-display',new URLSearchParams(location.search).has('display'));document.addEventListener('visibilitychange',()=>document.documentElement.classList.toggle('away',document.hidden));{assets}{script}</script></body></html>\n"
    )


INDEX_CSS = """
.overview{position:relative;isolation:isolate;min-height:min(54rem,79svh);display:grid;align-content:center;
padding:clamp(1.25rem,5vw,4.5rem);border-block:.0625rem solid var(--border);background:var(--surface0)}
.overview .kh-wallpaper{z-index:-1}
.overview .kh-wallpaper::after{background:linear-gradient(90deg,var(--surface0) 10%,color-mix(in srgb,var(--surface0) 83%,transparent) 40%,transparent 82%)}
.overview h1{margin:0 0 1.75rem}
.views{display:grid;inline-size:min(100%,26rem);border-block-start:.0625rem solid var(--border)}
.views a{display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:center;gap:.75rem;
min-block-size:3.25rem;padding:.625rem 1rem;color:var(--text-primary);border-block-end:.0625rem solid var(--border);
background:color-mix(in srgb,var(--surface0) 80%,transparent);text-decoration:none;
transition:background var(--fast) var(--ease),color var(--fast)}
.views a:is(:hover,:focus-visible){background:var(--surface3);color:var(--text-highlight)}
.views a:focus-visible{outline-offset:-.125rem}
.views b{font:600 1.125rem/1.3 var(--f-kh)}
.views small{color:var(--text-primary);font:400 .875rem/1.3 var(--f-kh);text-align:right}
.review-notes{margin-block-start:1.5rem}
.review-notes summary{width:fit-content;padding:.5rem 0;color:var(--text-primary);cursor:pointer}
@media(max-width:39.375rem){.site{align-items:flex-start;flex-direction:column;gap:.625rem}.site nav{margin-left:0}
.overview{min-height:35rem}.overview .kh-wallpaper{background-position:68% center}
.overview .kh-wallpaper::after{background:color-mix(in srgb,var(--surface0) 76%,transparent)}}
.swatches{display:grid;grid-template-columns:repeat(auto-fill,minmax(10.625rem,1fr));gap:.625rem}
.sw{display:flex;gap:.625rem;align-items:center;padding:.5rem;border:.0625rem solid var(--border);border-radius:var(--r);background:var(--surface1);font-size:.8125rem}
.sw i{width:1.75rem;height:1.75rem;border-radius:var(--r);border:.0625rem solid #ffffff22;flex:none}
.sw code{display:block;color:var(--text-muted);font:.75rem var(--f-kh)}
table{border-collapse:collapse;width:100%;max-width:61.25rem;font-size:.875rem}
th,td{text-align:left;padding:.5rem .625rem;border-bottom:.0625rem solid var(--border);vertical-align:top}
th{color:var(--text-muted);font-weight:500}
"""


def render_index(p: dict[str, str]) -> str:
    startup_links = "".join(
        f'<a href="system-a-title.html#{scene}"><b>{label}</b><small>{tool}</small></a>'
        for scene, label, tool in SCENES
    )
    swatches = "".join(
        f'<div class="sw"><i style="background:{v}"></i><span>{k}<code>{v}</code></span></div>'
        for k, v in p.items() if v.startswith("#")
    )
    motion = [
        ("指令選択", "選択帯と手袋が次の項目へ移動", "140 ms", "色のみ変更"),
        ("残量変化", "HP が即時変化し、450 ms 後に減少帯が追従", "200 ms + 600 ms", "数値のみ変更"),
        ("画面切替", "担当する画面端から表示。終了は短く", "表示220 ms・終了140 ms", "明滅のみ"),
        ("領域移動", "作業領域を上下に移動", "420 ms", "即時切替"),
        ("作業形態", "画面端を形態色で一度照らす", "600 ms", "状態表示の色のみ変更"),
        ("背景演出", "演出設定で光粒を表示。非表示時は停止", "14–24秒", "無効"),
    ]
    rows = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in motion)
    body = (
        '<main class="page"><section class="overview">'
        f'{WALLPAPER_LAYER}<h1>試作一覧</h1><nav class="views" aria-label="画面を選択">'
        f'{startup_links}<a href="system-b-desktop.html"><b>待機画面</b></a>'
        '<a href="system-b-desktop.html#working"><b>作業環境</b></a>'
        '<a href="system-b-desktop.html#pause"><b>一時停止</b></a>'
        '</nav></section>'
        '<details class="review-notes"><summary>画面仕様・配色・参照資料</summary>'
        f"<h2>画面演出</h2><div class=\"scroller\"><table><thead><tr><th>操作</th><th>変化</th><th>時間</th>"
        f"<th>動作軽減</th></tr></thead><tbody>{rows}</tbody></table></div>"
        f'<h2>配色</h2><div class="swatches">{swatches}</div>'
        '<h2>参照資料</h2><ul class="lede"><li><code>kingdom-hearts/</code> の起動画面と Re:Collection。</li>'
        '<li>Hyper Aero の周辺配置と ProjectNier の項目・操作・結果の構成。</li>'
        '<li>space_dots Golden Era の曲面・粒子・透過。</li></ul></details></main>'
    )
    return page(p, "index.html", "試作一覧", body, INDEX_CSS)


def render_system_b(p: dict[str, str]) -> str:
    body, css, script = kh_desktop_mockup.render(p)
    sky = '<div class="sky" aria-hidden="true">'
    assert body.count(sky) == 1
    body = body.replace(sky, WALLPAPER_LAYER + sky).replace(
        '<div class="scroller">', wallpaper_picker() + '<div class="scroller">', 1
    )
    css += ".stage .kh-wallpaper{background-position:center;background-size:cover;background-repeat:no-repeat}"
    css += ".stage .kh-wallpaper::after{background:linear-gradient(180deg,#08132966 0%,#0d2a5226 50%,#08172d80 100%)}"
    css += ".win[data-kind=yazi] pre svg{width:1em;height:1em;vertical-align:-.17em;margin-inline-end:.3em}"
    return page(p, "system-b-desktop.html", "作業環境", body, css, script)


TITLE_CSS = """
.tpage{margin:0 auto;padding:1rem max(1rem,2vw) 2.5rem}
.seg{display:inline-flex;gap:.25rem;padding:.25rem;border:.0625rem solid var(--border);border-radius:calc(var(--r) * 2);background:var(--surface1);margin-bottom:.875rem}
.seg button{all:unset;cursor:pointer;padding:.5rem .875rem;border-radius:var(--r);font:500 .875rem var(--f-kh);color:var(--text-muted);transition:background var(--fast),color var(--fast)}
.seg button:focus-visible{outline:.125rem solid var(--accent-info);outline-offset:.125rem}
.seg button[aria-selected="true"]{background:var(--surface3);color:var(--text-highlight)}
.screen{position:relative;container-type:inline-size;aspect-ratio:16/9;min-width:60rem;overflow:hidden;border-radius:.625rem;
border:.0625rem solid var(--light-rule);background:var(--light-canvas);color:var(--light-text-active);isolation:isolate}
.screen:focus-visible{outline-offset:-.1875rem}
.scene{position:absolute;inset:0;opacity:0;transform:translateY(1cqw);pointer-events:none;transition:opacity var(--slow) var(--ease),transform var(--slow) var(--ease)}
.scene.on{opacity:1;transform:none;pointer-events:auto}
.scene [hidden]{display:none}
.scene-title{margin:0;font:600 clamp(1.8125rem,4cqw,3.5rem)/1.18 var(--f-kh);color:var(--light-text-active)}
.boot-pane,.login-pane{position:absolute;left:7cqw;top:9cqw;width:47cqw}
.boot-entries{list-style:none;margin:2cqw 0 0;padding:0;border-top:.0625rem solid var(--light-rule)}
.boot-entries button{position:relative;display:flex;gap:1.1cqw;align-items:center;justify-content:space-between;width:100%;
min-height:2.875rem;padding:.7cqw 1.5cqw .7cqw 2.8cqw;border:0;border-bottom:.0625rem solid var(--light-rule);
background:transparent;color:var(--light-text-active);font:600 max(1rem,1.4cqw) var(--f-kh);text-align:left;cursor:pointer}
.boot-entries button[aria-current]{background:linear-gradient(90deg,var(--light-select-bar-start),var(--light-select-bar-mid) 56%,transparent)}
.boot-entries button[aria-current]::before,.login-account::before{content:"";position:absolute;left:.75cqw;width:max(.5625rem,.85cqw);aspect-ratio:1;
background:var(--light-cursor-glow);border:.125rem solid var(--light-cursor-bevel)}
.boot-entries small{font:500 max(.8125rem,1cqw) var(--f-kh);color:var(--border)}
.boot-info{padding:1.1cqw 1.5cqw;background:var(--light-desc-strip);margin:1.2cqw 0 0;color:var(--light-text-active)}
.boot-info p{margin:0}.boot-info p+p{margin-top:.4cqw;color:var(--border)}
#timer{font:600 max(.875rem,1.1cqw) var(--f-kh);font-variant-numeric:tabular-nums}
.plym{position:absolute;inset:0;display:grid;place-content:center;justify-items:center;gap:1.4cqw;
background:color-mix(in srgb,var(--light-canvas) 94%,transparent);text-align:center}
.plym svg{width:5cqw;height:5cqw;color:var(--border)}
.plym progress{appearance:none;width:28cqw;height:.65cqw;min-height:.5rem;border:.0625rem solid var(--border);background:var(--light-rule)}
.plym progress::-webkit-progress-bar{background:var(--light-rule)}
.plym progress::-webkit-progress-value{background:var(--accent-info)}
.plym progress::-moz-progress-bar{background:var(--accent-info)}
.plym p{margin:0;color:var(--border);font:500 max(.9375rem,1.1cqw) var(--f-kh)}
.scene .console{position:absolute;inset:0;z-index:2;padding:6cqw;background:var(--surface0);color:var(--text-primary)}
.console h2{margin:0 0 2cqw;color:var(--text-primary)}
.console pre{margin:0 0 2cqw;font:500 max(.9375rem,1.25cqw)/1.7 var(--f-kh);white-space:pre-wrap}
.console p{color:var(--text-muted)}
.login-pane{width:37cqw;top:10cqw}
.login-account{position:relative;display:flex;align-items:center;gap:1cqw;margin:2.4cqw 0 1.5cqw;
padding:.8cqw 1.25cqw .8cqw 2.8cqw;background:var(--light-desc-strip);min-height:2.5rem}
.login-account svg,.browser-page a svg{width:max(1rem,1.25cqw);height:auto;flex:none}
.login-pane label,.lock-pane label{display:block;margin-bottom:.45cqw;font-weight:600}
.login-pane input,.lock-pane input{min-width:0;flex:1;padding:.6cqw 1cqw;font:inherit;border:.0625rem solid var(--border);border-radius:var(--r);
background:var(--light-canvas);color:var(--light-text-active);color-scheme:light}
.login-actions{display:flex;gap:.8cqw;align-items:stretch}
.login-actions button,.login-power button{min-height:2.5625rem;padding:.55cqw 1.1cqw;font:600 max(.875rem,1.13cqw) var(--f-kh);cursor:pointer;
border:.0625rem solid var(--border);border-radius:var(--r);color:var(--light-text-active);background:var(--light-select-bar-mid)}
.login-pane :focus-visible,.boot-pane :focus-visible{outline-color:var(--border)}
#loginStatus{min-height:3.3em;margin:1.3cqw 0 0;color:var(--border)}
#loginStatus[data-error]{color:var(--light-text-active);font-weight:600}
.login-power{position:absolute;inset-inline-start:7cqw;bottom:5cqw;display:flex;gap:.8cqw}
.login-power button{background:var(--light-canvas)}
.lock-pane{position:absolute;inset:0;display:grid;justify-content:center;align-content:center;justify-items:center;gap:1.5cqw;
color:var(--text-primary);background:linear-gradient(90deg,color-mix(in srgb,var(--surface0) 65%,transparent),
color-mix(in srgb,var(--surface0) 33%,transparent))}
.screen:has([data-scene="lock"].on){background:var(--surface0);border-color:var(--border)}
.screen:has([data-scene="lock"].on) .kh-wallpaper::after{display:none}
.lock-pane .scene-title{color:inherit;font:500 clamp(1.75rem,3.6cqw,3.125rem)/1.15 var(--f-kh)}
.lock-ring{display:grid;place-items:center;width:8cqw;aspect-ratio:1;border:.125rem solid var(--accent-gold);border-radius:50%;
background:var(--surface0)}
.lock-ring svg{width:4cqw;height:4cqw}
.lock-pane form{width:min(30cqw,25.625rem);padding:1.1cqw;background:var(--surface0);border:.0625rem solid var(--border);border-radius:var(--r)}
.lock-pane form p{min-height:2.8em;margin:.65cqw 0 0}
.lock-pane form p[data-error]{color:var(--text-highlight)}
.lock-pane time{position:absolute;left:4cqw;bottom:3cqw;font:400 2.7cqw/1 var(--f-kh);color:var(--text-highlight)}
.browser-chrome{display:flex;align-items:center;gap:2cqw;padding:0 2cqw;height:4cqw;color:var(--text-primary);background:var(--surface1);
font:500 max(.875rem,1.1cqw) var(--f-kh);border-bottom:.0625rem solid var(--border)}
.browser-chrome span{background:var(--surface3);padding:.55cqw 1.4cqw;border-bottom:.125rem solid var(--accent-info)}
.browser-page{position:absolute;left:7cqw;top:12cqw;width:43cqw}
.browser-page h2{margin:0 0 1.9cqw;font-size:3.6cqw;color:var(--light-text-active)}
.browser-page label{display:block;margin-bottom:.4cqw;font:600 max(.875rem,1cqw) var(--f-kh)}
.browser-page input{width:100%;min-height:2.5rem;padding:.8cqw 1.1cqw;border:.0625rem solid var(--border);border-radius:var(--r);
background:var(--light-canvas);color:var(--light-text-active);font:400 max(.9375rem,1.25cqw) var(--f-kh);color-scheme:light}
.browser-page ul{margin:1.4cqw 0 0;padding:0;list-style:none;border-top:.0625rem solid var(--light-rule)}
.browser-page a{display:grid;grid-template-columns:auto 1fr auto;gap:1cqw;align-items:center;min-height:2.375rem;padding:.5cqw 1.1cqw;
border-bottom:.0625rem solid var(--light-rule);color:var(--light-text-active);text-decoration:none;font:600 max(.9375rem,1.2cqw) var(--f-kh);
transition:background var(--fast)}
.browser-page a[aria-current]{background:linear-gradient(90deg,var(--light-select-bar-start),var(--light-desc-strip) 85%)}
.browser-page a:not([aria-current]):hover{background:var(--light-desc-strip)}
.browser-page a:focus-visible,.browser-page input:focus-visible{outline-color:var(--border)}
.browser-page a small,#startDesc{font:500 max(.8125rem,1cqw) var(--f-kh);color:var(--border)}
.hint{margin-top:.75rem;color:var(--text-muted);font-size:.875rem}
"""

SCENES = [
    ("boot", "起動", "Limine"),
    ("splash", "読込", "Plymouth"),
    ("login", "認証", "SDDM"),
    ("start", "閲覧", "LibreWolf"),
    ("lock", "施錠", "swaylock"),
]

BOOT_ENTRIES = [
    ("NixOS", "現行", "現行の構成を起動。"),
    ("以前の構成", "前回", "現行の構成に問題があれば、以前の構成を起動。"),
    ("復旧", "端末", "起動画面と認証を省略し、端末で起動。"),
]

START_ENTRIES = [
    ("技術資料", "目録", "保存済みの技術資料を閲覧。", "index.html"),
    ("電子工学", "回路", "回路・信号・無線・機構の資料。", "electronics/00-contents.html"),
    ("NixOS 構成", "設定", "NixOS と Home Manager の項目を確認。", "nixos-reference/index.html"),
    ("Wayland 解説", "画面", "画面層と施錠の仕組みを確認。", "wayland-desktop-reference/index.html"),
]

LOG_LINES = [
    "/nix を接続", "systemd-networkd 起動", "iwd 起動", "BlueZ 起動",
    "PipeWire 起動", "画面準備完了",
]

TITLE_JS = """
const D=__DATA__,$=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const scr=$('#screen'),S={scene:0,boot:0,start:0,left:5,timer:null};
const bootPane=$('#bootPane'),bootRows=$$('#bootMenu button'),recovery=$('#recoveryView');
const diagnostics=$('#splashDiagnostics'),powerView=$('#powerView'),loginPower=$('.login-power');
const loginForm=$('#loginForm'),loginPin=$('#loginPin'),lockForm=$('#lockForm'),lockPin=$('#lockPin');
const startQuery=$('#startQuery'),startRows=$$('#startMenu li');
function show(i,generation=0){
clearTimeout(S.timer);
if(scr.contains(document.activeElement))scr.focus({preventScroll:true});
S.scene=i;
$$('.scene').forEach((s,j)=>{
const active=j===i;
s.classList.toggle('on',active);
s.inert=!active;
s.setAttribute('aria-hidden',String(!active));
});
$$('.seg button').forEach((b,j)=>b.setAttribute('aria-selected',j===i));
const scene=D.scenes[i][0];
if(scene==='boot')bootTimer();
if(scene==='splash'){diagnostics.hidden=true;$('#bootingGeneration').textContent=D.boot[generation][0];splash(0)}
if(scene==='login'){powerView.hidden=true;loginForm.hidden=false;loginPower.hidden=false;resetAuth(loginForm)}
if(scene==='start')moveStart();
if(scene==='lock'){
resetAuth(lockForm);
$('#lockTime').textContent=new Date().toLocaleTimeString('en-GB',{hour:'2-digit',minute:'2-digit'});
}
}
function paintBoot(){
for(const [index,button] of bootRows.entries()){
if(index===S.boot)button.setAttribute('aria-current','true');
else button.removeAttribute('aria-current');
}
$('#bootDesc').textContent=D.boot[S.boot][2];
}
function bootTimer(){
recovery.hidden=true;
bootPane.hidden=false;
S.boot=0;S.left=5;paintBoot();tick();
}
function tick(){
if(!S.left){openBoot();return}
$('#timer').textContent='自動起動まで '+S.left--+' 秒';
S.timer=setTimeout(tick,1000);
}
function stopTimer(){
clearTimeout(S.timer);
$('#timer').textContent='自動起動を停止。Enter で決定。';
}
function moveBoot(by){
if(!recovery.hidden)return;
const fromRow=bootRows.includes(document.activeElement);
S.boot=(S.boot+by+bootRows.length)%bootRows.length;
stopTimer();paintBoot();
if(fromRow)bootRows[S.boot].focus();
}
function openBoot(){
if(!recovery.hidden)return;
if(S.boot===bootRows.length-1){
stopTimer();bootPane.hidden=true;recovery.hidden=false;scr.focus();
}else{show(1,S.boot);scr.focus()}
}
function splash(step){
$('#prog').value=step;
$('#plymText').textContent=Math.round(100*step/(D.log.length-1))+'% · '+D.log[step];
$('#bootLog').textContent=D.log.slice(0,step+1).join('\\n');
S.timer=setTimeout(()=>{if(step===D.log.length-1){show(2);scr.focus()}else splash(step+1)},850);
}
function resetAuth(form){
form.reset();
const status=form.querySelector('[role=status]');
status.removeAttribute('data-error');
status.textContent='試作です。入力して操作を確認できます。';
}
for(const form of [loginForm,lockForm])form.addEventListener('submit',event=>{
event.preventDefault();
const pin=form.querySelector('input'),status=form.querySelector('[role=status]');
if(pin.value.trim()){
form.reset();
location.href='system-b-desktop.html';
}else{
status.setAttribute('data-error','');
status.textContent='入力してください。';
pin.value='';pin.focus();
}
});
bootRows.forEach((button,index)=>{
button.addEventListener('focus',()=>{S.boot=index;stopTimer();paintBoot()});
button.addEventListener('click',()=>{S.boot=index;openBoot()});
});
$$('[data-restart-preview]').forEach(button=>button.addEventListener('click',()=>{show(0);scr.focus()}));
$('#powerPreview').addEventListener('click',()=>{
resetAuth(loginForm);loginForm.hidden=true;loginPower.hidden=true;powerView.hidden=false;scr.focus();
});
function moveStart(by=0){
const visible=startRows.filter(row=>!row.hidden);
S.start=visible.length?(S.start+by+visible.length)%visible.length:0;
const selected=visible[S.start];
for(const row of startRows){
const link=row.firstElementChild;
if(row===selected)link.setAttribute('aria-current','true');else link.removeAttribute('aria-current');
}
$('#startDesc').textContent=selected?.dataset.description||'該当資料なし';
if(by&&startRows.some(row=>row.contains(document.activeElement)))selected?.firstElementChild.focus();
return selected?.firstElementChild;
}
for(const row of startRows)row.firstElementChild.addEventListener('focus',()=>{
S.start=startRows.filter(item=>!item.hidden).indexOf(row);moveStart();
});
function filterStart(){
const query=startQuery.value.trim().toLowerCase();
for(const row of startRows)row.hidden=!(row.textContent+' '+row.dataset.description).toLowerCase().includes(query);
S.start=0;moveStart();
}
startQuery.addEventListener('input',filterStart);
const keys={boot:{ArrowDown:()=>moveBoot(1),ArrowUp:()=>moveBoot(-1),Enter:openBoot,
Escape:()=>{if(!recovery.hidden){show(0);scr.focus()}stopTimer()}},
splash:{Escape:()=>{diagnostics.hidden=!diagnostics.hidden}},
login:{Enter:()=>{if(powerView.hidden)loginPin.focus()},Escape:()=>{if(powerView.hidden){resetAuth(loginForm);scr.focus()}}},
lock:{Enter:()=>lockPin.focus(),Escape:()=>{resetAuth(lockForm);scr.focus()}},
start:{ArrowDown:()=>moveStart(1),ArrowUp:()=>moveStart(-1),Enter:()=>moveStart()?.click(),
Escape:()=>{startQuery.value='';filterStart();scr.focus()}}};
scr.addEventListener('keydown',e=>{
const id=D.scenes[S.scene][0];
if(e.isComposing||e.key==='Enter'&&e.target.closest('a,button,input[type=password]'))return;
const action=keys[id][e.key];
if(action){e.preventDefault();action()}
});
$$('.seg button').forEach((b,i)=>b.addEventListener('click',()=>{show(i);scr.focus()}));
scr.addEventListener('click',e=>{if(!e.target.closest('input,a,label,button'))scr.focus()});
function showLocation(){
show(Math.max(0,D.scenes.findIndex(([id])=>location.hash==='#'+id)));
scr.focus({preventScroll:true});
}
window.addEventListener('hashchange',showLocation);
showLocation();
"""


def render_system_a(p: dict[str, str]) -> str:
    data = {"scenes": SCENES, "boot": BOOT_ENTRIES, "log": LOG_LINES}
    seg = "".join(f'<button type="button" role="tab">{label} · {tool}</button>' for _, label, tool in SCENES)
    generations = "".join(
        f'<li><button type="button">{label}<small>{state}</small></button></li>'
        for label, state, _ in BOOT_ENTRIES
    )
    boot = (
        '<div class="scene" data-scene="boot"><section class="boot-pane" id="bootPane">'
        '<h2 class="scene-title">起動構成</h2>'
        f'<ol class="boot-entries" id="bootMenu" aria-label="起動構成">{generations}</ol>'
        '<div class="boot-info"><p id="timer"></p><p id="bootDesc" role="status"></p></div></section>'
        '<section class="console" id="recoveryView" hidden><h2>復旧端末</h2>'
        '<pre>NixOS · multi-user.target\nTTY</pre>'
        '<p><kbd>Esc</kbd> 起動構成へ戻る</p></section></div>'
    )
    splash = (
        '<div class="scene" data-scene="splash"><div class="plym"><svg aria-hidden="true"><use href="#crest"/></svg>'
        '<h2 class="scene-title">起動準備</h2><p id="bootingGeneration"></p>'
        f'<progress id="prog" max="{len(LOG_LINES) - 1}" value="0" aria-label="起動の進行"></progress>'
        '<p id="plymText" role="status"></p><p><kbd>Esc</kbd> 診断表示</p></div>'
        '<section class="console" id="splashDiagnostics" hidden><h2>起動診断</h2>'
        '<pre id="bootLog"></pre><p><kbd>Esc</kbd> 進行表示</p></section></div>'
    )
    login = (
        '<div class="scene" data-scene="login"><form class="login-pane" id="loginForm" autocomplete="off">'
        '<h2 class="scene-title">利用者認証</h2>'
        f'<p class="login-account">{kh_desktop_mockup.menu_icon("Keyblade")}<strong>試作用アカウント</strong></p>'
        '<label for="loginPin">暗証入力</label>'
        '<div class="login-actions"><input id="loginPin" type="password"'
        ' aria-describedby="loginStatus"><button type="submit">認証</button></div>'
        '<p id="loginStatus" role="status"></p></form>'
        '<div class="login-power"><button type="button" data-restart-preview>再起動</button>'
        '<button type="button" id="powerPreview">電源切断</button></div>'
        '<section class="console" id="powerView" hidden><h2>電源切断</h2>'
        '<button type="button" class="btn" data-restart-preview>起動</button></section></div>'
    )
    bookmarks = "".join(
        f'<li data-description="{description}"><a href="../../library/{path}">{kh_desktop_mockup.menu_icon(icon)}'
        f'<span>{label}</span><small>{section}</small></a></li>'
        for (label, section, description, path), icon in zip(START_ENTRIES, ("Map", "Material", "Ability", "PC Detected"), strict=True)
    )
    start = (
        '<div class="scene" data-scene="start"><div class="browser-chrome">LibreWolf<span>資料目録</span></div>'
        '<section class="browser-page" aria-labelledby="browser-title"><h2 id="browser-title">技術資料</h2>'
        '<label for="startQuery">資料検索</label><input type="search" id="startQuery" autocomplete="off">'
        f'<ul id="startMenu" aria-label="資料一覧">{bookmarks}</ul>'
        '<p id="startDesc" role="status"></p></section></div>'
    )
    lock = (
        '<div class="scene" data-scene="lock"><section class="lock-pane" aria-labelledby="lock-title">'
        '<span class="lock-ring"><svg viewBox="0 0 24 24" data-kh-icon="Config/Keyblade.png" aria-hidden="true">'
        '<use href="#crest" width="24" height="24"/></svg></span><h2 class="scene-title" id="lock-title">画面施錠</h2>'
        '<form id="lockForm" autocomplete="off"><label for="lockPin">暗証入力</label>'
        '<div class="login-actions"><input id="lockPin" type="password" aria-describedby="lockStatus">'
        '<button type="submit">解除</button></div><p id="lockStatus" role="status"></p></form>'
        '<time id="lockTime"></time></section></div>'
    )
    body = (
        '<main class="tpage"><h1>起動画面</h1>'
        f'<div class="seg" role="tablist" aria-label="起動画面の選択">{seg}</div>{wallpaper_picker()}'
        f'<div class="scroller"><section class="screen" id="screen" tabindex="0" aria-label="起動と認証の試作">{WALLPAPER_LAYER}{boot}{splash}{login}{start}{lock}</section></div>'
        '<p class="hint"><kbd>上</kbd><kbd>下</kbd> 選択。<kbd>Tab</kbd> 入力・操作。<kbd>Enter</kbd> 決定。</p></main>'
    )
    script = TITLE_JS.replace("__DATA__", json.dumps(data, ensure_ascii=False))
    css = TITLE_CSS + (".screen .kh-wallpaper::after{background:linear-gradient(90deg,var(--light-canvas) 0%,"
                       "color-mix(in srgb,var(--light-canvas) 97%,transparent) 59%,transparent 83%)}")
    return page(p, "system-a-title.html", "起動画面", body, css, script)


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
