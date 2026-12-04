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
import posixpath
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LIBRARY = os.path.dirname(HERE)
sys.path.insert(0, LIBRARY)
from reference_layout import CSS, document

NOTE_CSS = CSS + '.url { overflow-wrap: anywhere; }\n'

FOLDERS = (
    ('reference', 'Language and tool notes',
     'Notes and example templates for assembly, C, C++, embedded development, Go, hardware optimization, KiCad, Neovim, '
     'NixOS, Python, Rust, security hardening, shell, systemd/networking, Wayland/Quickshell and Zephyr.'),
    ('secret-knowledge', 'The Book of Secret Knowledge',
     'Chapters selected from The Book of Secret Knowledge by trimstray: one-liners, shell tricks, tools, '
     'services, networks, how-tos and lists, under the MIT license.'),
)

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


def page_path(folder, name):
    stem = name[:-3]
    return f'{folder}/{stem}/index.html' if folder == 'reference' else f'{folder}/{stem}.html'


class Page:
    """One Markdown note while it is converted."""

    def __init__(self, folder, name, known, output):
        self.folder, self.name, self.known, self.output = folder, name, known, output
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
        target = page_path(posixpath.dirname(local), posixpath.basename(local))
        return posixpath.relpath(target, posixpath.dirname(self.output)) + (f'#{frag}' if frag else '')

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


def build():
    """Every page, as {path relative to the library: text}."""
    known = {os.path.join(folder, name) for folder, _, _ in FOLDERS
             for name in os.listdir(os.path.join(LIBRARY, folder)) if name.endswith('.md')}
    pages, shelves = {}, []
    for folder, heading, what in FOLDERS:
        names = sorted(name for name in os.listdir(os.path.join(LIBRARY, folder)) if name.endswith('.md'))
        names = [n for n in names if n != 'LICENSE.md'] + [n for n in names if n == 'LICENSE.md']
        titles = []
        for name in names:
            with open(os.path.join(LIBRARY, folder, name), encoding='utf-8') as handle:
                lines = handle.read().split('\n')
            canonical = page_path(folder, name)
            title = Page(folder, name, known, canonical).inline(lines[0][2:].strip()) if name != 'LICENSE.md' else 'License'
            titles.append((canonical, title, lines))
        for k, (canonical, title, lines) in enumerate(titles):
            name = names[k]
            legacy = f'{folder}/{name[:-3]}.html'
            for output in dict.fromkeys((canonical, legacy)):
                page = Page(folder, name, known, output)
                if name == 'LICENSE.md':
                    body = f'<pre>{esc(chr(10).join(lines).strip())}</pre>'
                elif lines[0].startswith('# '):
                    body = page.blocks(lines[1:])
                else:
                    raise ValueError(f'{folder}/{name}: no title line')
                h2 = [(sid, text) for level, sid, text in page.heads if level == 2]
                toc = ''
                if len(h2) >= 3:
                    toc = '<ul class="toc">' + ''.join(f'<li><a href="#{sid}">{page.inline(t)}</a></li>'
                                                       for sid, t in h2) + '</ul>'

                def go(target, label, style=''):
                    href = posixpath.relpath(target, posixpath.dirname(output))
                    return f'<a{style} href="{href}">{label}</a>'

                before = titles[k - 1] if k else None
                after = titles[k + 1] if k + 1 < len(titles) else None
                bar = go('index.html', 'Library', ' class="site"')
                bar += go(f'{folder}/index.html', esc(heading)) + '<span class="grow"></span>'
                bar += (go(before[0], '← previous') if before else '') + (go(after[0], 'next →') if after else '')
                pager = ('<nav class="pager">' +
                         (go(before[0], f'← {before[1]}') if before else '<span></span>') +
                         (go(after[0], f'{after[1]} →') if after else '<span></span>') + '</nav>')
                footer = f'{esc(heading)}. Built from <code>{folder}/{name}</code>, which stays the source.'
                pages[output] = document(title, bar, f'<h1>{title}</h1>\n{toc}\n{body}\n{pager}', footer, css=NOTE_CSS)
        shelf = ''.join(f'<li><a href="{posixpath.relpath(href, folder)}">{title}</a></li>' for href, title, _ in titles)
        bar = f'<a class="site" href="../index.html">Library</a><span class="grow"></span>'
        pages[f'{folder}/index.html'] = document(
            heading, bar, f'<h1>{esc(heading)}</h1>\n<p class="lede">{esc(what)}</p>\n<ul>{shelf}</ul>',
            f'{esc(heading)}: {len(titles)} pages.')
        shelves.append((f'{folder}/index.html', heading, what))
    books = [('electronics/00-contents.html', 'Electronics guide',
              'An illustrated, animated guide from schematic symbols through circuits, signals, robotics, interfaces, '
              'PCB design, transmission lines and the parts on a board, with worked programs in several languages '
              'and a formula sheet.'),
             ('arm-reference/index.html', "Jon's Arm Reference",
              'Every Armv8-A and Armv9-A instruction and system register.')] + shelves
    shelf = ''.join(f'<li><a href="{href}">{esc(name)}</a> <span class="lede">{esc(what)}</span></li>'
                    for href, name, what in books)
    pages['index.html'] = document(
        'Offline library', '<a class="site" href="index.html">Library</a><span class="grow"></span>',
        '<h1>Offline library</h1>\n<p class="lede">Everything here reads with the network unplugged: the pages link '
        'only to each other and load nothing from outside.</p>\n' f'<ul>{shelf}</ul>',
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
                os.makedirs(os.path.dirname(path), exist_ok=True)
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
