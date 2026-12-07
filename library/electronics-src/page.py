"""Page template and prose helpers for the electronics guide.

Prose is trusted HTML written in the chapters; $...$ marks inline TeX. Pages are
well-formed XML as well as HTML and draw everything inline. The only script is viewer.js,
which turns 3D figures; it is inlined, allowed by its hash alone, and every page still
reads without it.
"""
import base64
import contextlib
import hashlib
import io
import json
import re
from html import escape
from pathlib import Path

import armref
import expr
from mathml import tex

KEY = []
CODES = []
MODELS = []        # 3D figures on the page being built
IN3D = {}          # key, or (chapter NAME, key), -> function returning (solid.Model, caption); see in3d.py
VIEWER = Path(__file__).resolve().parent / 'viewer.js'
RUNTIME = Path(__file__).resolve().parent / 'runtime.js'
CODE_DIR = Path(__file__).resolve().parent / 'code'
LANGUAGES = (('c', 'C'), ('rs', 'Rust'), ('go', 'Go'), ('py', 'Python'), ('v', 'Verilog'), ('x86.s', 'x86-64'),
             ('arm.s', 'AArch64'))
BOOK = ()
CURRENT = None

CSS = '''
:root { color-scheme: dark; --bg: #000; --fg: #fff; --text: #e8e8e8; --dim: #aaa; --faint: #666; --line: #2e2e2e; }
* { box-sizing: border-box; }
html { background: var(--bg); color: var(--fg); scroll-padding-top: 64px; }
body { margin: 0; font: 15px/1.7 "Azeret Mono", "Noto Sans Math", monospace; }
.bar { position: sticky; top: 0; z-index: 2; display: flex; flex-wrap: wrap; align-items: center; gap: 8px 24px;
  padding: 10px 24px; background: var(--bg); border-bottom: 1px solid var(--faint); font-size: 12px; }
.bar .site { font-family: Michroma, sans-serif; letter-spacing: .14em; text-transform: uppercase; text-decoration: none; }
.bar .grow { flex: 1; }
.bar label { display: inline-flex; align-items: center; gap: 8px; color: var(--dim); }
#still { accent-color: #fff; margin: 0; }
main { max-width: 1000px; margin: 0 auto; padding: 24px 24px 96px; }
h1, h2, h3 { font-family: Michroma, sans-serif; font-weight: 400; letter-spacing: .06em; line-height: 1.4; }
h1 { font-size: 26px; text-transform: uppercase; margin: 28px 0 10px; }
h2 { font-size: 17px; text-transform: uppercase; margin: 64px 0 14px; padding-top: 20px; border-top: 1px solid var(--line); }
h3 { font-size: 13.5px; margin: 34px 0 8px; }
p, li, td { color: var(--text); }
.lede { color: var(--dim); max-width: 760px; }
a { color: var(--fg); text-decoration-color: var(--faint); text-underline-offset: 3px; }
a:hover, a:focus-visible { text-decoration-color: var(--fg); }
:focus-visible { outline: 2px solid var(--fg); outline-offset: 3px; }
math { font-family: "Noto Sans Math", math; font-size: 1.1em; }
.nowrap { white-space: nowrap; }
.eq { overflow-x: auto; padding: 4px 0; }
.eq math { margin: 10px 0; }
.eq .why { display: block; color: var(--dim); font-size: 12.5px; text-align: center; }
.over { border-top: .065em solid currentColor; padding-top: .06em; }
.boxed { border: 1px solid var(--dim); padding: .25em .4em; }
figure { margin: 26px 0; }
figure svg { display: block; max-width: 100%; height: auto; margin: 0 auto; overflow: visible; }
figcaption { color: var(--dim); font-size: 12.5px; margin: 10px auto 0; max-width: 760px; text-align: center; }
table { border-collapse: collapse; margin: 18px 0; font-size: 13px; }
th, td { border: 1px solid var(--line); padding: 6px 10px; text-align: left; vertical-align: top; }
th { font-family: Michroma, sans-serif; font-weight: 400; font-size: 10.5px; letter-spacing: .08em;
  text-transform: uppercase; color: var(--dim); }
.wide { overflow-x: auto; }
pre { border: 1px solid var(--line); padding: 14px 16px; overflow-x: auto; font: 13px/1.55 "Azeret Mono", monospace; }
code { font-family: "Azeret Mono", monospace; }
kbd { font: 12px "Azeret Mono", monospace; border: 1px solid var(--faint); border-bottom-width: 2px; padding: 0 5px; }
.note { border-left: 2px solid var(--fg); margin: 20px 0; padding: 2px 0 2px 16px; }
.note p { margin: 6px 0; }
.toc { columns: 2 260px; margin: 16px 0 8px; padding: 0; list-style: none; font-size: 13px; }
.toc li { break-inside: avoid; padding: 2px 0; }
.cards { display: grid; grid-template-columns: repeat(auto-fill, minmax(210px, 1fr)); gap: 14px; margin: 18px 0; }
.card { border: 1px solid var(--line); padding: 12px 12px 10px; }
.card svg { display: block; margin: 0 auto 6px; max-width: 100%; height: auto; overflow: visible; }
.card h3 { margin: 4px 0; font-size: 11.5px; }
.card p { margin: 4px 0; font-size: 12.5px; line-height: 1.55; }
.card math { font-size: 1em; }
.card .formula { font-size: 14px; margin-top: 8px; }
.formula math { math-style: normal; }
.chapters { list-style: none; padding: 0; }
.chapters li { border-top: 1px solid var(--line); padding: 12px 0; }
.chapters a { font-family: Michroma, sans-serif; font-size: 13px; letter-spacing: .06em; text-transform: uppercase; }
.chapters p { margin: 4px 0 0; color: var(--dim); font-size: 13px; }
.sheet { width: 100%; }
.sheet td { vertical-align: middle; }
.sheet td:first-child { width: 34%; }
.pager { display: flex; justify-content: space-between; gap: 16px; margin-top: 72px; padding-top: 16px;
  border-top: 1px solid var(--faint); font-size: 13px; }
.w { fill: none; stroke: var(--fg); stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; }
.w.thin { stroke-width: 1.3; }
.w.heavy { stroke-width: 4.5; stroke-linecap: butt; }
.w.bold { stroke-width: 3.2; }
.w.dim { stroke: var(--dim); }
.w.faint { stroke: var(--faint); }
.w.dash { stroke-dasharray: 5 5; }
.w.dots { stroke-dasharray: 1.5 5; }
.w.solid, .solid { fill: var(--fg); }
.hollow { fill: var(--bg); }
.fill { fill: var(--fg); stroke: none; }
.shade { fill: #1c1c1c; stroke: none; }
.shade2 { fill: #333; stroke: none; }
.grid { stroke: var(--line); stroke-width: 1; fill: none; }
.curve { stroke-width: 2.2; }
.t { fill: var(--fg); font: 13px "Azeret Mono", "Noto Sans Math", monospace; }
body, pre, kbd, .t { font-variant-ligatures: none; }
.t.s { font-size: 11px; fill: var(--dim); }
.t.b { font-size: 15px; }
.t.mark { font-size: 14px; }
.t.inv { fill: var(--bg); }
.t.head { font-family: Michroma, sans-serif; font-size: 10.5px; letter-spacing: .08em; fill: var(--dim); }
.flow, .flow-halo { fill: none; stroke-linecap: round; stroke-dasharray: 0 16;
  animation: flow var(--t, 1.2s) linear infinite; }
.flow { stroke: var(--fg); stroke-width: 4.5; }
.flow-halo { stroke: var(--bg); stroke-width: 9; }
.rev { animation-direction: reverse; }
.flow.hole { stroke-width: 7; }
.flow.hole-in { stroke: var(--bg); stroke-width: 3.4; }
@keyframes flow { to { stroke-dashoffset: -16; } }
.walker { fill: var(--bg); stroke: var(--fg); stroke-width: 3; }
.phase { opacity: 0; }
.phase.first { opacity: 1; }
html:has(#still:checked) *, html:has(#still:checked) *::after { animation-play-state: paused !important; }
.codes { margin: 18px 0; }
.codes > input, .views > input { position: absolute; opacity: 0; width: 1px; height: 1px; margin: 0; }
.codes > label, .views > label { display: inline-block; padding: 3px 12px; margin-right: 4px; border: 1px solid var(--line);
  border-bottom: 0; font-size: 12px; color: var(--dim); cursor: pointer; }
.codes > input:checked + label, .views > input:checked + label { background: var(--fg); color: var(--bg); border-color: var(--fg); }
.codes > input:focus-visible + label, .views > input:focus-visible + label { outline: 2px solid var(--fg); outline-offset: 2px; }
.views > .pane { display: none; border-top: 1px solid var(--line); padding-top: 14px; }
.views > input:nth-of-type(1):checked ~ .pane:nth-of-type(1) { display: block; }
.views > input:nth-of-type(2):checked ~ .pane:nth-of-type(2) { display: block; }
.views > input:nth-of-type(3):checked ~ .pane:nth-of-type(3) { display: block; }
.views > input:nth-of-type(4):checked ~ .pane:nth-of-type(4) { display: block; }
.views .v3d { margin: 0; }
.v3d svg { overflow: hidden; cursor: grab; touch-action: none; user-select: none; }
.v3d svg:active { cursor: grabbing; }
.v3d .labels text { paint-order: stroke; stroke: var(--bg); stroke-width: 3px; stroke-linejoin: round; }
.v3d .controls { display: flex; flex-wrap: wrap; align-items: center; justify-content: center; gap: 6px;
  margin: 8px 0 0; font-size: 12px; color: var(--dim); }
.v3d .controls .gap { width: 14px; }
.v3d .controls .hint { margin-left: 8px; }
.v3d button { font: 12px "Azeret Mono", monospace; background: var(--bg); color: var(--dim); border: 1px solid var(--line);
  padding: 3px 10px; cursor: pointer; }
.v3d button:hover { color: var(--fg); border-color: var(--faint); }
.v3d button[aria-pressed="true"] { background: var(--fg); color: var(--bg); border-color: var(--fg); }
details.in3d { margin: 2px 0 20px; }
details.in3d > summary { cursor: pointer; color: var(--dim); font-size: 12.5px; text-align: center; }
details.in3d > summary:hover { color: var(--fg); }
details.in3d figure { margin: 10px 0 0; }
.codes > pre, .codes > div.pane > pre { margin: 0; }
.codes > div.pane { display: none; }
.codes .refs { font-size: 12.5px; line-height: 1.7; color: var(--dim); margin: 0 0 4px; }
.codes .refs a { color: var(--dim); }
.codes .refs a:hover { color: var(--fg); }
.codes > .label, .codes > div.pane > .label { font-family: Michroma, sans-serif; font-size: 10.5px; letter-spacing: .08em; text-transform: uppercase;
  color: var(--dim); margin: 12px 0 4px; }
.codes > input:nth-of-type(1):checked ~ div.pane:nth-of-type(1) { display: block; }
.codes > input:nth-of-type(2):checked ~ div.pane:nth-of-type(2) { display: block; }
.codes > input:nth-of-type(3):checked ~ div.pane:nth-of-type(3) { display: block; }
.codes > input:nth-of-type(4):checked ~ div.pane:nth-of-type(4) { display: block; }
.codes > input:nth-of-type(5):checked ~ div.pane:nth-of-type(5) { display: block; }
.codes > input:nth-of-type(6):checked ~ div.pane:nth-of-type(6) { display: block; }
.codes > input:nth-of-type(7):checked ~ div.pane:nth-of-type(7) { display: block; }
@media (prefers-reduced-motion: reduce) { *, *::before, *::after { animation: none !important; } }
@media (max-width: 640px) { main { padding: 16px 16px 64px; } .bar { padding: 8px 16px; } h1 { font-size: 21px; } }
.quiz { border: 1px solid var(--line); padding: 14px 16px; margin: 16px 0; }
.quiz p { margin: 0 0 10px; }
.quiz .choices { list-style: none; padding: 0; margin: 0 0 10px; }
.quiz .choices li { margin: 4px 0; }
.quiz .choices label { display: inline-flex; align-items: baseline; gap: 8px; cursor: pointer; }
.quiz .controls { display: flex; flex-wrap: wrap; align-items: center; gap: 10px; margin: 8px 0 4px; }
.quiz input[type="text"] { font: 13px "Azeret Mono", monospace; background: var(--bg); color: var(--fg); border: 1px solid var(--faint); padding: 4px 8px; min-width: 140px; }
.quiz button, .exam button.attempt, button.forget { font: 12px "Azeret Mono", monospace; background: var(--bg); color: var(--fg); border: 1px solid var(--faint); padding: 4px 12px; cursor: pointer; }
.quiz button:hover, .exam button.attempt:hover, button.forget:hover { background: var(--fg); color: var(--bg); }
.quiz .verdict { font-size: 12.5px; color: var(--dim); }
.quiz.right .verdict { color: var(--fg); }
.quiz.wrong .verdict { color: var(--fg); text-decoration: underline; }
.quiz details { margin-top: 8px; font-size: 12.5px; color: var(--dim); }
.quiz details summary { cursor: pointer; color: var(--text); }
.exam { border-top: 1px solid var(--line); padding-top: 10px; margin-top: 18px; }
.exam-bar { display: flex; flex-wrap: wrap; align-items: center; gap: 12px; margin: 10px 0 14px; font-size: 12.5px; color: var(--dim); }
.exam.running details.hint, .exam.running details.solution, .exam.running .verdict { display: none; }
.progress { display: inline-block; margin-left: 8px; font-size: 11.5px; color: var(--dim); }
html:not(.live) .exam-bar, html:not(.live) .quiz .controls button, html:not(.live) button.forget { display: none; }
'''


OPENING, CLOSING = '(["‘“', '.,;:!?)]’”%'


def mathify(text):
    """Prose with $...$ replaced by inline MathML; \\$ is a literal dollar.

    Brackets and punctuation touching an equation stay on its line.
    """
    parts = text.replace('\\$', '\0').split('$')
    if len(parts) % 2 == 0:
        raise ValueError(f'unbalanced $ in {text[:60]!r}')
    words = [part.replace('\0', '$') for part in parts[0::2]]
    out = [words[0]]
    for k, source in enumerate(parts[1::2]):
        before, after = out[-1], words[k + 1]
        lead = len(before) - len(before.rstrip(OPENING))
        trail = len(after) - len(after.lstrip(CLOSING))
        math = tex(source.replace('\0', '\\$'))
        if lead or trail:
            out[-1] = before[:len(before) - lead]
            math = f'<span class="nowrap">{before[len(before) - lead:]}{math}{after[:trail]}</span>'
        out += [math, after[trail:]]
    return ''.join(out)


def p(text, cls=None):
    attribute = f' class="{cls}"' if cls else ''
    return f'<p{attribute}>{mathify(text)}</p>'


def ul(*items):
    return '<ul>' + ''.join(f'<li>{mathify(item)}</li>' for item in items) + '</ul>'


def ol(*items):
    return '<ol>' + ''.join(f'<li>{mathify(item)}</li>' for item in items) + '</ol>'


def m(source):
    return tex(source)


def anchor(key):
    """The id of a keyed equation, from its name."""
    return 'eq-' + re.sub('[^a-z0-9]+', '-', key.lower()).strip('-')


def eq(source, key=None, why=None):
    """A displayed equation; key files it on the formula sheet under that name and, where in3d.py has
    one, adds a view of what it looks like in three dimensions, opened on request."""
    attribute, extra = '', ''
    if key:
        KEY.append((CURRENT, key, source))
        attribute = f' id="{anchor(key)}"'
        build = IN3D.get((CURRENT.NAME, key)) or IN3D.get(key)
        if build:
            shape, caption = build()
            extra = (f'<details class="in3d"><summary>See it in 3D</summary>'
                     f'{model(anchor(key) + "-3d", shape, caption, static=False)}</details>')
    note = f'<span class="why">{mathify(why)}</span>' if why else ''
    return f'<div class="eq"{attribute}>{tex(source, display=True)}{note}</div>{extra}'


def model(key, shape, caption=None, static=True):
    """A 3D figure the reader can turn (a solid.Model). static draws it in the page too, for reading
    without the script; caption is left out when the figure sits in a views() tab with its own."""
    MODELS.append(key)
    ident = f'm-{key}'
    note = f'<figcaption>{mathify(caption)}</figcaption>' if caption else ''
    return (f'<figure class="v3d" id="{ident}">{shape.svg(ident, static)}'
            f'<script type="application/json">{shape.data()}</script>{note}</figure>')


def viewer():
    """The script element for 3D figures and its hash for the security policy."""
    script = '//<![CDATA[\n' + VIEWER.read_text(encoding='utf-8') + '//]]>'
    digest = base64.b64encode(hashlib.sha256(script.encode('utf-8')).digest()).decode('ascii')
    return f'<script>{script}</script>', f"'sha256-{digest}'"


def runtime():
    """The inline page runtime script element and its CSP hash."""
    script = '//<![CDATA[\n' + RUNTIME.read_text(encoding='utf-8') + '//]]>'
    digest = base64.b64encode(hashlib.sha256(script.encode('utf-8')).digest()).decode('ascii')
    return f'<script>{script}</script>', f"'sha256-{digest}'"


def quiz_num(qid, prompt, expr_src, env, unit='', tol=0.02, abs_tol=None, hint=None, solution=None):
    val = expr.value(expr_src, env)
    if abs(val.imag) > expr.TINY * max(1.0, abs(val.real)):
        raise ValueError(f'{qid}: expected real value, got {val!r}')
    spec = {'kind': 'number', 'value': float(val.real), 'unit': unit, 'tol': tol}
    if abs_tol is not None:
        spec['abs'] = abs_tol
    unit_note = f' <span class="dim">({escape(unit)})</span>' if unit else ''
    hint_html = f'<details class="hint"><summary>Hint</summary><p>{mathify(hint)}</p></details>' if hint else ''
    shown = expr.show(val, unit)
    sol_text = solution or f'Result: {shown}.'
    sol_html = f'<details class="solution"><summary>Worked answer</summary><p>{mathify(sol_text)}</p></details>'
    return (f'<form class="quiz" id="{escape(qid)}" data-quiz="{escape(json.dumps(spec), quote=True)}">'
            f'<p>{mathify(prompt)}</p>'
            f'<div class="controls"><input type="text" name="answer" autocomplete="off" aria-label="Answer"/>{unit_note}'
            f'<button type="submit">Check</button><span class="verdict" aria-live="polite"></span></div>'
            f'{hint_html}{sol_html}</form>')


def quiz_choice(qid, prompt, options, correct, why=None, hint=None, solution=None):
    multi = len(correct) > 1
    itype = 'checkbox' if multi else 'radio'
    spec = {'kind': 'choice', 'correct': list(correct)}
    if why:
        spec['why'] = {str(k): v for k, v in why.items()}
    items = ''.join(
        f'<li><label><input type="{itype}" name="answer" value="{k}"/><span>{mathify(opt)}</span></label></li>'
        for k, opt in enumerate(options)
    )
    hint_html = f'<details class="hint"><summary>Hint</summary><p>{mathify(hint)}</p></details>' if hint else ''
    answer_text = ', '.join(options[i] for i in correct)
    sol_text = solution or f'Correct choice: {answer_text}.'
    sol_html = f'<details class="solution"><summary>Worked answer</summary><p>{mathify(sol_text)}</p></details>'
    return (f'<form class="quiz" id="{escape(qid)}" data-quiz="{escape(json.dumps(spec), quote=True)}">'
            f'<p>{mathify(prompt)}</p><ul class="choices">{items}</ul>'
            f'<div class="controls"><button type="submit">Check</button><span class="verdict" aria-live="polite"></span></div>'
            f'{hint_html}{sol_html}</form>')


def exam(eid, title, minutes, *items):
    spec = json.dumps({'minutes': int(minutes)})
    return (f'<div class="exam" id="{escape(eid)}" data-exam="{escape(spec, quote=True)}">'
            f'<h3>{mathify(title)}</h3>'
            f'<div class="exam-bar"><button type="button" class="attempt">Start timed attempt ({int(minutes)} min)</button>'
            f'<span class="clock"></span><span class="score"></span></div>'
            f'{"".join(items)}</div>')


def fig(figure, caption):
    return f'<figure>{figure.svg()}<figcaption>{mathify(caption)}</figcaption></figure>'


def views(key, panes, caption):
    """One subject drawn several ways, such as in 3D, in section and as a graph, shown as tabs.

    panes is a list of (tab label, figure); the first is shown until another tab is chosen. A figure
    that is a solid.Model becomes a 3D view the reader can turn.
    """
    group = f'view-{key}'
    tabs = ''.join(f'<input type="radio" name="{group}" id="{group}-{k}"' + (' checked="checked"' if k == 0 else '') +
                   f'/><label for="{group}-{k}">{escape(label)}</label>' for k, (label, _) in enumerate(panes))
    body = ''.join(f'<div class="pane">{model(f"{key}-{k}", figure) if hasattr(figure, "data") else figure.svg()}</div>'
                   for k, (_, figure) in enumerate(panes))
    return f'<figure class="views" id="{group}">{tabs}{body}<figcaption>{mathify(caption)}</figcaption></figure>'


def table(head, *rows, wide=False):
    cells = ''.join(f'<th>{mathify(h)}</th>' for h in head)
    body = ''.join('<tr>' + ''.join(f'<td>{mathify(c)}</td>' for c in row) + '</tr>' for row in rows)
    out = f'<table><thead><tr>{cells}</tr></thead><tbody>{body}</tbody></table>'
    return f'<div class="wide">{out}</div>' if wide else out


def code(source):
    return f'<pre><code>{escape(source.strip(chr(10)))}</code></pre>'


def code_set(key, caption=None):
    """One program in several languages, read from code/<chapter>/<key>.<ext>, shown as tabs.

    The Python version runs while the page is built and its output is printed under
    the tabs; build.py --check-code compiles and runs every version and checks that
    each prints exactly the same.
    """
    folder = CODE_DIR / CURRENT.NAME
    samples = [(ext, name, (folder / f'{key}.{ext}').read_text(encoding='utf-8'))
               for ext, name in LANGUAGES if (folder / f'{key}.{ext}').exists()]
    if not any(ext == 'py' for ext, _, _ in samples):
        raise ValueError(f'{CURRENT.NAME}/{key}: a Python version is required')
    source = next(text for ext, _, text in samples if ext == 'py')
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        exec(compile(source, str(folder / f'{key}.py'), 'exec'), {'__name__': '__main__'})
    output = buffer.getvalue()
    CODES.append((CURRENT, key, folder, [ext for ext, _, _ in samples], output))
    group = f'code-{key}'
    tabs = ''.join(f'<input type="radio" name="{group}" id="{group}-{ext}"' +
                   (' checked="checked"' if k == 0 else '') + f'/><label for="{group}-{ext}">{name}</label>'
                   for k, (ext, name, _) in enumerate(samples))
    panes = ''.join(f'<div class="pane"><pre><code>{escape(text.strip(chr(10)))}</code></pre>'
                    f'{armref.links(text) if ext == "arm.s" else ""}</div>' for ext, _, text in samples)
    words = f'<p class="label">{mathify(caption)}</p>' if caption else ''
    return (f'<div class="codes" id="{group}">{tabs}{panes}<p class="label">Output, the same from every '
            f'language</p><pre class="out"><code>{escape(output.rstrip())}</code></pre>{words}</div>')


def note(*paragraphs):
    return '<div class="note">' + ''.join(p(text) for text in paragraphs) + '</div>'


def h3(title):
    return f'<h3>{mathify(title)}</h3>'


def card(figure, title, *paragraphs):
    """A symbol card; a paragraph that starts with an equation is set as a formula."""
    return (f'<div class="card">{figure.svg()}<h3>{mathify(title)}</h3>' +
            ''.join(p(text, 'formula' if text.startswith('$') else None) for text in paragraphs) + '</div>')


def cards(*items):
    return '<div class="cards">' + ''.join(items) + '</div>'


def link(name, anchor=None, label=None):
    target = f'{name}.html' + (f'#{anchor}' if anchor else '')
    return f'<a href="{target}">{escape(label or name)}</a>'


def render(chapter, index, chapters):
    """One chapter as a complete page."""
    global BOOK, CURRENT
    BOOK, CURRENT = chapters, chapter
    MODELS.clear()
    import quizzes
    sections = chapter.sections() + quizzes.for_chapter(chapter.NAME)
    toc = ''.join(f'<li><a href="#{sid}">{mathify(title)}</a></li>' for sid, title, _ in sections)
    body = ''.join(f'<section id="{sid}"><h2>{mathify(title)}</h2>{"".join(parts)}</section>'
                   for sid, title, parts in sections)
    js_parts = []
    if MODELS:
        js_parts.append(VIEWER.read_text(encoding='utf-8'))
    if any(tok in body for tok in ('data-quiz=', 'data-calc=', 'data-logic=', 'data-progress=', 'class="codes"')):
        js_parts.append(RUNTIME.read_text(encoding='utf-8'))
    if js_parts:
        combined = '//<![CDATA[\n' + '\n'.join(js_parts) + '//]]>'
        digest = base64.b64encode(hashlib.sha256(combined.encode('utf-8')).digest()).decode('ascii')
        script = f'<script>{combined}</script>'
        policy = f" script-src 'sha256-{digest}';"
    else:
        script, policy = '', ''
    previous = chapters[index - 1] if index else None
    following = chapters[index + 1] if index + 1 < len(chapters) else None
    pager = ('<nav class="pager">' +
             (f'<a href="{previous.NAME}.html">← {escape(previous.TITLE)}</a>' if previous else '<span></span>') +
             (f'<a href="{following.NAME}.html">{escape(following.TITLE)} →</a>' if following else '<span></span>') +
             '</nav>')
    nav = ''
    if previous:
        nav += f'<a href="{previous.NAME}.html">← previous</a>'
    if following:
        nav += f'<a href="{following.NAME}.html">next →</a>'
    toc_html = f'<ul class="toc">{toc}</ul>' if len(sections) > 1 and getattr(chapter, 'TOC', True) else ''
    return f'''<!DOCTYPE html>
<html lang="en" data-page="{escape(chapter.NAME)}.html">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<meta name="color-scheme" content="dark"/>
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline';{policy} base-uri 'none'; form-action 'none'"/>
<title>{escape(chapter.TITLE)}</title>
<style>{CSS}</style>
</head>
<body>
<header class="bar"><a class="site" href="../index.html">Library</a><a href="00-contents.html">Electronics guide</a><span class="grow"></span>{nav}<label><input type="checkbox" id="still"/>Pause motion</label></header>
<main>
<h1>{escape(chapter.TITLE)}</h1>
<p class="lede">{mathify(chapter.LEDE)}</p>
{toc_html}
{body}
{pager}
</main>
{script}
</body>
</html>
'''
