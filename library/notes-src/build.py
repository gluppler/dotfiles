#!/usr/bin/env python3
"""Build HTML pages, in the look of the electronics guide, from the library's Markdown notes.

Reads reference/*.md and secret-knowledge/*.md and writes an .html page beside each one,
an index.html for each folder, and the library's home page, library/index.html. The
Markdown stays the source. Pages carry no scripts and load nothing from the network;
web addresses are shown as text, not links, because the library is read offline.

    python3 build.py           write the pages
    python3 build.py --check   rebuild in memory; exit 1 if any page differs

Standard library only. Covers the Markdown these notes use: headings, paragraphs, nested
lists, pipe tables, fenced code, quoted notes, links, autolinks, code spans, bold, italic.
"""
import html
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LIBRARY = os.path.dirname(HERE)
FOLDERS = (
    ('reference', 'Language and tool notes',
     'Notes and example templates for assembly, C, C++, embedded development, Go, KiCad, Neovim, NixOS, Python, Rust, '
     'shell and Zephyr.'),
    ('secret-knowledge', 'The Book of Secret Knowledge',
     'Chapters selected from The Book of Secret Knowledge by trimstray: one-liners, shell tricks, tools, '
     'services, networks, how-tos and lists, under the MIT license.'),
)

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
h4, h5, h6 { font-size: 12.5px; margin: 28px 0 6px; color: var(--dim); }
p, li, td { color: var(--text); }
.lede { color: var(--dim); max-width: 760px; }
a { color: var(--fg); text-decoration-color: var(--faint); text-underline-offset: 3px; }
a:hover, a:focus-visible { text-decoration-color: var(--fg); }
:focus-visible { outline: 2px solid var(--fg); outline-offset: 3px; }
.url { color: var(--dim); font-size: 12.5px; overflow-wrap: anywhere; }
table { border-collapse: collapse; margin: 18px 0; font-size: 13px; }
th, td { border: 1px solid var(--line); padding: 6px 10px; text-align: left; vertical-align: top; }
th { font-family: Michroma, sans-serif; font-weight: 400; font-size: 10.5px; letter-spacing: .08em; color: var(--dim); }
.wide { overflow-x: auto; }
pre { border: 1px solid var(--line); padding: 14px 16px; overflow-x: auto; font: 13px/1.55 "Azeret Mono", monospace; }
code { font-family: "Azeret Mono", monospace; }
.note { border-left: 2px solid var(--fg); margin: 20px 0; padding: 2px 0 2px 16px; }
.toc { columns: 2 260px; margin: 16px 0 8px; padding: 0; list-style: none; font-size: 13px; }
.toc li { break-inside: avoid; padding: 2px 0; }
.shelf { list-style: none; padding: 0; }
.shelf li { border-top: 1px solid var(--line); padding: 14px 0; }
.shelf .what { display: block; color: var(--dim); font-size: 13px; }
.pager { display: flex; justify-content: space-between; gap: 16px; margin-top: 72px; padding-top: 16px;
  border-top: 1px solid var(--faint); font-size: 13px; }
footer { color: var(--faint); font-size: 12px; margin-top: 32px; }
@media (max-width: 640px) { main { padding: 16px 16px 64px; } .bar { padding: 8px 16px; } h1 { font-size: 21px; } }
'''

HEAD = re.compile(r'^(#{1,6}) (.*)$')
LIST = re.compile(r'^([-*]|\d+\.) (.*)$')
RULE = re.compile(r'^\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?\s*$')
ESCAPE = re.compile(r'\\([!-/:-@\[-`{-~])')
AUTOLINK = re.compile(r'<((?:https?|ftp)://[^>\s]+)>')


def esc(text):
    return html.escape(text, quote=False)


def slug(text):
    return re.sub(r'[^a-z0-9]+', '-', text.lower()).strip('-') or 'section'


def plain(markdown):
    """Heading text with Markdown marks removed."""
    text = ESCAPE.sub(r'\1', markdown.replace('`', ''))
    text = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', text)
    return re.sub(r'\*+', '', text).strip()


def starts_block(lines, i):
    line = lines[i]
    return bool(line.startswith(('```', '>')) or HEAD.match(line) or LIST.match(line)
                or (line.startswith('|') and i + 1 < len(lines) and RULE.match(lines[i + 1])))


def cells(row):
    row = row.strip()
    row = row[1:] if row.startswith('|') else row
    row = row[:-1] if row.endswith('|') and not row.endswith('\\|') else row
    return [part.strip().replace('\\|', '|') for part in re.split(r'(?<!\\)\|', row)]


class Page:
    """One Markdown note while it is converted."""

    def __init__(self, folder, name, known):
        self.folder, self.name, self.known = folder, name, known
        self.ids, self.heads, self.addresses, self.missing = set(), [], 0, []

    def anchor(self, text):
        base = slug(text)
        sid, n = base, 2
        while sid in self.ids:
            sid, n = f'{base}-{n}', n + 1
        self.ids.add(sid)
        return sid

    def target(self, address):
        """A local page for a link, or None for a web address (shown as text)."""
        if re.match(r'[a-z]+:', address):
            return None
        path, _, frag = address.partition('#')
        if not path:
            return address
        local = os.path.normpath(os.path.join(self.folder, path))
        if not path.endswith('.md') or local not in self.known:
            self.missing.append(address)
            return False
        return os.path.basename(path)[:-3] + '.html' + (f'#{frag}' if frag else '')

    def inline(self, text, kept=None):
        """Inline Markdown to HTML. Finished fragments wait in kept as placeholders, shared with the
        recursion into link labels, and are put back only at the top level."""
        top = kept is None
        kept = [] if top else kept

        def keep(fragment):
            kept.append(fragment)
            return f'\ue000{len(kept) - 1}\ue001'

        def web(address):
            self.addresses += 1
            return f'<span class="url">{esc(address)}</span>'

        text = re.sub(r'`([^`]+)`', lambda m: keep(f'<code>{esc(m.group(1))}</code>'), text)
        text = AUTOLINK.sub(lambda m: keep(web(m.group(1))), text)
        text = ESCAPE.sub(lambda m: keep(esc(m.group(1))), text)
        text = self.links(text, kept, keep, web)
        text = esc(text)
        text = re.sub(r'\*\*(?=\S)(.+?)(?<=\S)\*\*', r'<strong>\1</strong>', text)
        text = re.sub(r'(?<![\w*])\*(?=[^\s*])(.+?)(?<=[^\s*])\*(?![\w*])', r'<em>\1</em>', text)
        text = re.sub(r'(?<![\w_])_(?=[^\s_])(.+?)(?<=[^\s_])_(?![\w_])', r'<em>\1</em>', text)
        while top and '\ue000' in text:
            text = re.sub('\ue000(\\d+)\ue001', lambda m: kept[int(m.group(1))], text)
        return text

    def links(self, text, kept, keep, web):
        out, i = [], 0
        while True:
            j = text.find('[', i)
            if j < 0:
                break
            depth, k = 0, j
            while k < len(text):
                depth += {'[': 1, ']': -1}.get(text[k], 0)
                if depth == 0:
                    break
                k += 1
            end = text.find(')', k) if k + 1 < len(text) and text[k + 1] == '(' else -1
            if depth or end < 0:
                out.append(text[i:j + 1])
                i = j + 1
                continue
            label, address = text[j + 1:k], text[k + 2:end].strip()
            out.append(text[i:j])
            href = self.target(address)
            shown = self.inline(label, kept)
            if href:
                out.append(keep(f'<a href="{html.escape(href)}">{shown}</a>'))
            elif href is False:
                out.append(keep(f'{shown} <span class="url">({esc(address)}, not in this library)</span>'))
            else:
                out.append(keep(f'{shown} {web(address)}'))
            i = end + 1
        out.append(text[i:])
        return ''.join(out)

    def blocks(self, lines, tight=False):
        out, i, n = [], 0, len(lines)
        while i < n:
            line = lines[i]
            if not line.strip():
                i += 1
                continue
            if line.startswith('```'):
                lang, body, i = line[3:].strip(), [], i + 1
                while i < n and not lines[i].startswith('```'):
                    body.append(lines[i])
                    i += 1
                if i == n:
                    raise ValueError(f'{self.folder}/{self.name}: unclosed code fence')
                cls = f' class="{slug(lang)}"' if lang else ''
                out.append(f'<pre{cls}><code>{esc(chr(10).join(body))}</code></pre>')
                i += 1
                continue
            head = HEAD.match(line)
            if head:
                text = head.group(2).strip()
                level, sid = len(head.group(1)), self.anchor(plain(text))
                self.heads.append((level, sid, text))
                out.append(f'<h{level} id="{sid}">{self.inline(text)}</h{level}>')
                i += 1
                continue
            if line.startswith('>'):
                inner = []
                while i < n and lines[i].startswith('>'):
                    inner.append(lines[i][2:] if lines[i].startswith('> ') else lines[i][1:])
                    i += 1
                out.append(f'<div class="note">{self.blocks(inner)}</div>')
                continue
            if line.startswith('|') and i + 1 < n and RULE.match(lines[i + 1]):
                rows = []
                while i < n and lines[i].startswith('|'):
                    rows.append(lines[i])
                    i += 1
                out.append(self.table(rows))
                continue
            if LIST.match(line):
                i = self.list(lines, i, out)
                continue
            para = []
            while i < n and lines[i].strip() and not starts_block(lines, i):
                para.append(lines[i].strip())
                i += 1
            if not para:
                raise ValueError(f'{self.folder}/{self.name}: line {i + 1} not understood: {line!r}')
            text = self.inline(' '.join(para))
            out.append(text if tight else f'<p>{text}</p>')
        return ''.join(out)

    def list(self, lines, i, out):
        n = len(lines)
        ordered = LIST.match(lines[i]).group(1)[0].isdigit()
        items, loose = [], False
        while i < n:
            if not lines[i].strip():
                k = i
                while k < n and not lines[k].strip():
                    k += 1
                m = LIST.match(lines[k]) if k < n else None
                if not m or m.group(1)[0].isdigit() != ordered:
                    break
                loose, i = True, k
            m = LIST.match(lines[i])
            if not m or m.group(1)[0].isdigit() != ordered:
                break
            item, i = [m.group(2)], i + 1
            while i < n:
                if lines[i].startswith('  '):
                    item.append(lines[i][4:] if lines[i].startswith('    ') and ordered else lines[i][2:])
                    i += 1
                elif not lines[i].strip():
                    k = i
                    while k < n and not lines[k].strip():
                        k += 1
                    if k < n and lines[k].startswith('  '):
                        item.extend([''] * (k - i))
                        i = k
                    else:
                        break
                else:
                    break
            items.append(item)
        tag = 'ol' if ordered else 'ul'
        body = ''.join(f'<li>{self.blocks(item, tight=not loose and "" not in item)}</li>' for item in items)
        out.append(f'<{tag}>{body}</{tag}>')
        return i

    def table(self, rows):
        head, *body = [cells(row) for row in rows[:1] + rows[2:]]
        thead = '<tr>' + ''.join(f'<th>{self.inline(t)}</th>' for t in head) + '</tr>'
        tbody = ''.join('<tr>' + ''.join(f'<td>{self.inline(t)}</td>' for t in r) + '</tr>' for r in body)
        return f'<div class="wide"><table><thead>{thead}</thead><tbody>{tbody}</tbody></table></div>'


def document(title, bar, body, footer):
    csp = "default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'"
    name = html.unescape(re.sub(r'<[^>]+>', '', title))
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<meta name="color-scheme" content="dark"/>
<meta http-equiv="Content-Security-Policy" content="{csp}"/>
<title>{esc(name)}</title>
<style>{CSS}</style>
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


def build():
    """Every page, as {path relative to the library: text}."""
    known = {os.path.join(folder, name) for folder, _, _ in FOLDERS
             for name in os.listdir(os.path.join(LIBRARY, folder)) if name.endswith('.md')}
    pages, shelves = {}, []
    for folder, heading, what in FOLDERS:
        names = sorted(name for name in os.listdir(os.path.join(LIBRARY, folder)) if name.endswith('.md'))
        names = [n for n in names if n != 'LICENSE.md'] + [n for n in names if n == 'LICENSE.md']
        titles, rendered = [], []
        for name in names:
            with open(os.path.join(LIBRARY, folder, name), encoding='utf-8') as handle:
                lines = handle.read().split('\n')
            page = Page(folder, name, known)
            if lines[0].startswith('# '):
                body, title = page.blocks(lines[1:]), page.inline(lines[0][2:].strip())
            elif name == 'LICENSE.md':
                # A licence is kept word for word, line breaks and all.
                body, title = f'<pre>{esc(chr(10).join(lines).strip())}</pre>', 'License'
            else:
                raise ValueError(f'{folder}/{name}: no title line')
            titles.append((name[:-3] + '.html', title))
            rendered.append((name, title, body, page))
        for k, (name, title, body, page) in enumerate(rendered):
            h2 = [(sid, text) for level, sid, text in page.heads if level == 2]
            toc = ''
            if len(h2) >= 3:
                toc = '<ul class="toc">' + ''.join(f'<li><a href="#{sid}">{page.inline(t)}</a></li>'
                                                   for sid, t in h2) + '</ul>'
            before = titles[k - 1] if k else None
            after = titles[k + 1] if k + 1 < len(titles) else None
            bar = (f'<a class="site" href="../index.html">Library</a><a href="index.html">{esc(heading)}</a>'
                   '<span class="grow"></span>' + (f'<a href="{before[0]}">← previous</a>' if before else '') +
                   (f'<a href="{after[0]}">next →</a>' if after else ''))
            pager = ('<nav class="pager">' + (f'<a href="{before[0]}">← {before[1]}</a>' if before else '<span></span>') +
                     (f'<a href="{after[0]}">{after[1]} →</a>' if after else '<span></span>') + '</nav>')
            footer = f'{esc(heading)}. Built from <code>{folder}/{name}</code>, which stays the source.'
            pages[f'{folder}/{name[:-3]}.html'] = document(title, bar, f'<h1>{title}</h1>\n{toc}\n{body}\n{pager}',
                                                           footer)
        shelf = ''.join(f'<li><a href="{href}">{title}</a></li>' for href, title in titles)
        bar = f'<a class="site" href="../index.html">Library</a><span class="grow"></span>'
        pages[f'{folder}/index.html'] = document(
            heading, bar, f'<h1>{esc(heading)}</h1>\n<p class="lede">{esc(what)}</p>\n<ul class="shelf">{shelf}</ul>',
            f'{esc(heading)}: {len(titles)} pages.')
        shelves.append((f'{folder}/index.html', heading, what))
    books = [('electronics/00-contents.html', 'Electronics guide',
              'An illustrated, animated guide from schematic symbols through circuits, signals, robotics, interfaces, '
              'PCB design, transmission lines and the parts on a board, with worked programs in several languages '
              'and a formula sheet.'),
             ('arm-reference/index.html', "Jon's Arm Reference",
              'Every Armv8-A and Armv9-A instruction and system register.')] + shelves
    shelf = ''.join(f'<li><a href="{href}">{esc(name)}</a><span class="what">{esc(what)}</span></li>'
                    for href, name, what in books)
    pages['index.html'] = document(
        'Offline library', '<a class="site" href="index.html">Library</a><span class="grow"></span>',
        '<h1>Offline library</h1>\n<p class="lede">Everything here reads with the network unplugged: the pages link '
        'only to each other and load nothing from outside.</p>\n' f'<ul class="shelf">{shelf}</ul>',
        'Offline library.')
    return pages


def main(argv):
    check = argv[1:] == ['--check']
    if argv[1:] and not check:
        print(__doc__.strip().split('\n\n')[2])
        return 2
    pages = build()
    differ = []
    for rel, text in sorted(pages.items()):
        path = os.path.join(LIBRARY, rel)
        current = open(path, encoding='utf-8').read() if os.path.exists(path) else None
        if current != text:
            differ.append(rel)
            if not check:
                with open(path, 'w', encoding='utf-8') as handle:
                    handle.write(text)
    if check:
        for rel in differ:
            print('Out of date:', rel, file=sys.stderr)
        return 1 if differ else 0
    print(f'{len(pages)} pages; {len(differ)} written')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
