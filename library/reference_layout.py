"""Page layout shared with the local Jon's Arm Reference edition."""

import html
import re

CSS = '''
:root { color-scheme: dark; --bg: #000; --fg: #fff; --text: #e8e8e8; --dim: #aaa; --faint: #666; --line: #2e2e2e; }
* { box-sizing: border-box; }
html { background: var(--bg); color: var(--fg); scroll-padding-top: 64px; }
body { margin: 0; font: 15px/1.7 "Azeret Mono", "Noto Sans Math", monospace; font-variant-ligatures: none; }
.bar { position: sticky; top: 0; z-index: 2; display: flex; flex-wrap: wrap; align-items: center; gap: 8px 24px;
  padding: 10px 24px; background: var(--bg); border-bottom: 1px solid var(--faint); font-size: 12px; }
.bar .site { font-family: Michroma, sans-serif; letter-spacing: .14em; text-transform: uppercase; text-decoration: none; }
.bar .grow { flex: 1; }
main { max-width: 1000px; margin: 0 auto; padding: 24px 24px 96px; }
h1, h2, h3, h4, h5 { font-family: Michroma, sans-serif; font-weight: 400; letter-spacing: .06em; line-height: 1.4; }
h1 { font-size: 26px; text-transform: uppercase; margin: 28px 0 10px; }
h2 { font-size: 17px; text-transform: uppercase; margin: 64px 0 14px; padding-top: 20px; border-top: 1px solid var(--line); }
h3 { font-size: 13.5px; margin: 34px 0 8px; }
h4, h5 { font-size: 12.5px; margin: 28px 0 6px; color: var(--dim); }
p, li, td { color: var(--text); }
.lede { color: var(--dim); max-width: 760px; }
a { color: var(--fg); text-decoration-color: var(--faint); text-underline-offset: 3px; transition: color 160ms ease, text-decoration-color 160ms ease; }
a:hover, a:focus-visible { text-decoration-color: var(--fg); }
.bar a { transition: color 160ms ease, opacity 160ms ease; }
.bar a:hover, .bar a:focus-visible { opacity: .82; }
.toc a { display: inline-block; transition: color 160ms ease, transform 160ms ease; }
.toc a:hover, .toc a:focus-visible { transform: translateX(4px); }
.pager a { transition: color 160ms ease, transform 160ms ease; }
.pager a:hover, .pager a:focus-visible { transform: translateX(3px); }
:focus-visible { outline: 2px solid var(--fg); outline-offset: 3px; }
h2:target, h3:target, h4:target { animation: target-flash 900ms ease-out; }
@keyframes target-flash {
  0% { background: rgba(255, 255, 255, .14); box-shadow: -6px 0 0 var(--fg); }
  100% { background: transparent; box-shadow: 0 0 0 transparent; }
}
table { border-collapse: collapse; margin: 18px 0; font-size: 13px; }
th, td { border: 1px solid var(--line); padding: 6px 10px; text-align: left; vertical-align: top; }
th { font-family: Michroma, sans-serif; font-weight: 400; font-size: 10.5px; letter-spacing: .08em; color: var(--dim); }
.wide { overflow-x: auto; }
pre { border: 1px solid var(--line); padding: 14px 16px; overflow-x: auto; font: 13px/1.55 "Azeret Mono", monospace; }
code { font-family: "Azeret Mono", monospace; }
.note { border-left: 2px solid var(--fg); margin: 20px 0; padding: 2px 0 2px 16px; transition: border-color 180ms ease; }
.note p { margin: 6px 0; }
.label { font-family: Michroma, sans-serif; font-size: 10.5px; letter-spacing: .08em; text-transform: uppercase; color: var(--dim); }
.toc { columns: 2 260px; margin: 16px 0 8px; padding: 0; list-style: none; font-size: 13px; }
.toc li { break-inside: avoid; padding: 2px 0; }
figure { margin: 26px 0; }
figure img { display: block; max-width: 100%; height: auto; margin: 0 auto; background: #fff; padding: 12px; }
figure svg { display: block; max-width: 100%; height: auto; margin: 0 auto; overflow: visible; }
figcaption { color: var(--dim); font-size: 12.5px; margin: 10px auto 0; max-width: 760px; text-align: center; }
.pager { display: flex; justify-content: space-between; gap: 16px; margin-top: 72px; padding-top: 16px;
  border-top: 1px solid var(--faint); font-size: 13px; }
footer { color: var(--faint); font-size: 12px; margin-top: 32px; }
@media (max-width: 640px) { main { padding: 16px 16px 64px; } .bar { padding: 8px 16px; } h1 { font-size: 21px; } }
@media (prefers-reduced-motion: reduce) { *, *::before, *::after { animation: none !important; transition: none !important; scroll-behavior: auto !important; } }
'''

DEFAULT_CSP = "default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'"


def esc(text):
    return html.escape(text, quote=False)


def document(title, bar, body, footer, *, css=CSS, csp=DEFAULT_CSP, stylesheet=None):
    style = (f'<link rel="stylesheet" href="{html.escape(stylesheet)}"/>'
             if stylesheet else f'<style>{css}</style>')
    name = html.unescape(re.sub(r'<[^>]+>', '', title))
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<meta name="color-scheme" content="dark"/>
<meta http-equiv="Content-Security-Policy" content="{csp}"/>
<title>{esc(name)}</title>
{style}
</head>
<body>
<header class="bar">{bar}</header>
<main>
{body}
<footer>{footer}</footer>
</main>
</body>
</html>
'''
