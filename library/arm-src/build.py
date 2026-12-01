#!/usr/bin/env python3
"""Build the offline Arm reference pages from the Markdown archive.

Reads archive/ (the Markdown archive of Jon's Arm Reference, kept unchanged)
and writes ../arm-reference/: one HTML page per Markdown page, in the look of
the electronics guide. Pages carry no scripts and no links off the machine;
the seven figures are embedded in the pages that show them.

    python3 build.py           write the pages
    python3 build.py --check   rebuild in memory; exit 1 if the pages differ

Standard library only. Covers exactly the Markdown the archive uses: headings,
paragraphs, nested lists, pipe tables, fenced code, quoted notes, figures,
links, code spans, bold, italic, backslash escapes, and <br>, <sub>, <sup>.
"""
import base64
import html
import os
import posixpath
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'archive')
OUT = os.path.join(os.path.dirname(HERE), 'arm-reference')
VERSION = '2026.09'
COPYRIGHT = 'Copyright © 2010-2026 Arm Limited or its affiliates.'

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
a { color: var(--fg); text-decoration-color: var(--faint); text-underline-offset: 3px; }
a:hover, a:focus-visible { text-decoration-color: var(--fg); }
:focus-visible { outline: 2px solid var(--fg); outline-offset: 3px; }
table { border-collapse: collapse; margin: 18px 0; font-size: 13px; }
th, td { border: 1px solid var(--line); padding: 6px 10px; text-align: left; vertical-align: top; }
th { font-family: Michroma, sans-serif; font-weight: 400; font-size: 10.5px; letter-spacing: .08em; color: var(--dim); }
.wide { overflow-x: auto; }
pre { border: 1px solid var(--line); padding: 14px 16px; overflow-x: auto; font: 13px/1.55 "Azeret Mono", monospace; }
code { font-family: "Azeret Mono", monospace; }
.note { border-left: 2px solid var(--fg); margin: 20px 0; padding: 2px 0 2px 16px; }
.note p { margin: 6px 0; }
.label { font-family: Michroma, sans-serif; font-size: 10.5px; letter-spacing: .08em; text-transform: uppercase; color: var(--dim); }
.toc { columns: 2 260px; margin: 16px 0 8px; padding: 0; list-style: none; font-size: 13px; }
.toc li { break-inside: avoid; padding: 2px 0; }
figure { margin: 26px 0; }
figure img { display: block; max-width: 100%; height: auto; margin: 0 auto; background: #fff; padding: 12px; }
figcaption { color: var(--dim); font-size: 12.5px; margin: 10px auto 0; max-width: 760px; text-align: center; }
.pager { display: flex; justify-content: space-between; gap: 16px; margin-top: 72px; padding-top: 16px;
  border-top: 1px solid var(--faint); font-size: 13px; }
footer { color: var(--faint); font-size: 12px; margin-top: 32px; }
@media (max-width: 640px) { main { padding: 16px 16px 64px; } .bar { padding: 8px 16px; } h1 { font-size: 21px; } }
'''

HEAD = re.compile(r'^(#{1,6}) (.*)$')
LIST = re.compile(r'^([-*]|\d+\.) (.*)$')
RULE = re.compile(r'^\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?\s*$')
IMAGE = re.compile(r'^!\[([^\]]*)\]\(([^)\s]+)\)$')
TAGS = re.compile(r'<(/?)(br|sub|sup)\s*/?>')
ESCAPE = re.compile(r'\\([!-/:-@\[-`{-~])')


def esc(text):
    return html.escape(text, quote=False)


def slug(text):
    return re.sub(r'[^a-z0-9]+', '-', text.lower()).strip('-') or 'section'


def plain(markdown):
    """Heading or cell text with Markdown marks removed, for matching."""
    text = ESCAPE.sub(r'\1', markdown.replace('`', ''))
    return re.sub(r'\*+', '', text).strip()


class Page:
    """State for one page while it is converted."""

    def __init__(self, book, rel):
        self.book, self.rel = book, rel
        self.ids, self.fields, self.heads, self.seq = set(), [], [], 0
        self.images = False

    def anchor(self, text):
        base = slug(text)
        sid, n = base, 2
        while sid in self.ids:
            sid, n = f'{base}-{n}', n + 1
        self.ids.add(sid)
        return sid

    def href(self, target):
        """Local page for a Markdown link target, or None for anything else."""
        if re.match(r'[a-z]+:', target):
            self.book.external += 1
            return None
        path, _, frag = target.partition('#')
        full = posixpath.normpath(posixpath.join(posixpath.dirname(self.rel), path))
        if full not in self.book.pages:
            self.book.broken.append(f'{self.rel}: {target}')
            return None
        rel = posixpath.relpath(out_name(full), posixpath.dirname(out_name(self.rel)))
        return rel + (f'#{frag}' if frag else '')

    # inline text

    def inline(self, text):
        kept = []

        def keep(fragment):
            kept.append(fragment)
            return f'\ue000{len(kept) - 1}\ue001'

        text = re.sub(r'`([^`]+)`', lambda m: keep(f'<code>{esc(m.group(1))}</code>'), text)
        text = ESCAPE.sub(lambda m: keep(esc(m.group(1))), text)
        text = TAGS.sub(lambda m: keep('<br/>' if m.group(2) == 'br' else f'<{m.group(1)}{m.group(2)}>'), text)
        text = self.links(esc(text))
        text = re.sub(r'\*\*(?=\S)(.+?)(?<=\S)\*\*', r'<strong>\1</strong>', text)
        text = re.sub(r'(?<![\w*])\*(?=[^\s*])(.+?)(?<=[^\s*])\*(?![\w*])', r'<em>\1</em>', text)
        while '\ue000' in text:
            text = re.sub('\ue000(\\d+)\ue001', lambda m: kept[int(m.group(1))], text)
        return text

    def links(self, text):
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
            if j and text[j - 1] == '!':
                raise ValueError(f'{self.rel}: image inside a paragraph')
            label, target = text[j + 1:k], html.unescape(text[k + 2:end])
            out.append(text[i:j])
            href = self.href(target)
            out.append(f'<a href="{html.escape(href)}">{label}</a>' if href else label)
            i = end + 1
        out.append(text[i:])
        return ''.join(out)

    # blocks

    def blocks(self, lines, tight=False, quoted=False):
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
                    raise ValueError(f'{self.rel}: unclosed code fence')
                cls = f' class="{slug(lang)}"' if lang else ''
                out.append(f'<pre{cls}><code>{esc(chr(10).join(body))}</code></pre>')
                i += 1
                continue
            head = HEAD.match(line)
            if head:
                text = head.group(2).strip()
                if quoted:
                    out.append(f'<p class="label">{self.inline(text)}</p>')
                else:
                    level, sid = len(head.group(1)), self.anchor(plain(text))
                    self.seq += 1
                    self.heads.append((self.seq, plain(text).split(',')[0].strip(), sid, level, text))
                    out.append(f'<h{level} id="{sid}">{self.inline(text)}</h{level}>')
                i += 1
                continue
            if line.startswith('>'):
                inner = []
                while i < n and lines[i].startswith('>'):
                    inner.append(lines[i][2:] if lines[i].startswith('> ') else lines[i][1:])
                    i += 1
                out.append(f'<div class="note">{self.blocks(inner, quoted=True)}</div>')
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
            image = IMAGE.match(line.strip())
            if image:
                out.append(self.figure(image.group(1), image.group(2)))
                i += 1
                continue
            para = []
            while i < n and lines[i].strip() and not starts_block(lines, i):
                para.append(lines[i].strip())
                i += 1
            if not para:
                raise ValueError(f'{self.rel}: line {i + 1} not understood')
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
                    item.append(lines[i][2:])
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
        field = head.index('Field') if 'Field' in head else -1

        def cell(tag, col, text):
            content = self.inline(text)
            if tag == 'td' and col == field and plain(text):
                self.seq += 1
                self.fields.append((self.seq, plain(text), content))
                content = f'\ue002{len(self.fields) - 1}\ue003'
            return f'<{tag}>{content}</{tag}>'

        thead = '<tr>' + ''.join(cell('th', c, t) for c, t in enumerate(head)) + '</tr>'
        tbody = ''.join('<tr>' + ''.join(cell('td', c, t) for c, t in enumerate(r)) + '</tr>' for r in body)
        return f'<div class="wide"><table><thead>{thead}</thead><tbody>{tbody}</tbody></table></div>'

    def figure(self, alt, target):
        path = posixpath.normpath(posixpath.join(posixpath.dirname(self.rel), target))
        with open(os.path.join(SRC, path), 'rb') as handle:
            data = base64.b64encode(handle.read()).decode('ascii')
        self.images, alt = True, ESCAPE.sub(r'\1', alt)
        return (f'<figure><img src="data:image/svg+xml;base64,{data}" alt="{html.escape(alt)}"/>'
                f'<figcaption>{esc(alt)}</figcaption></figure>')

    def resolve_fields(self, body):
        """Link each field name in a field table to the next heading about it."""
        def link(m):
            seq, name, content = self.fields[int(m.group(1))]
            for hseq, hname, sid, _, _ in self.heads:
                if hseq > seq and hname == name:
                    return f'<a href="#{sid}">{content}</a>'
            return content
        return re.sub('\ue002(\\d+)\ue003', link, body)


def starts_block(lines, i):
    line = lines[i]
    return bool(line.startswith(('```', '>')) or HEAD.match(line) or LIST.match(line) or IMAGE.match(line.strip())
                or (line.startswith('|') and i + 1 < len(lines) and RULE.match(lines[i + 1])))


def cells(row):
    row = row.strip()
    row = row[1:] if row.startswith('|') else row
    row = row[:-1] if row.endswith('|') and not row.endswith('\\|') else row
    return [part.strip().replace('\\|', '|') for part in re.split(r'(?<!\\)\|', row)]


def out_name(rel):
    return 'index.html' if rel == 'README.md' else rel[:-3] + '.html'


class Book:
    """The whole archive: page list, titles, reading order."""

    def __init__(self):
        self.pages = {}
        for folder, _, files in os.walk(SRC):
            for name in files:
                if name.endswith('.md'):
                    full = os.path.join(folder, name)
                    rel = os.path.relpath(full, SRC).replace(os.sep, '/')
                    with open(full, encoding='utf-8') as handle:
                        self.pages[rel] = handle.read().split('\n')
        self.titles = {rel: lines[0][2:].strip() for rel, lines in self.pages.items()}
        self.external, self.broken = 0, []
        self.order = {}
        for rel, lines in self.pages.items():
            if not rel.endswith('index.md'):
                continue
            listed = []
            for line in lines:
                m = re.match(r'^- \[.*?\]\(([^)]+\.md)\)', line)
                if m:
                    listed.append(posixpath.normpath(posixpath.join(posixpath.dirname(rel), m.group(1))))
            self.order[rel] = listed

    def neighbours(self, rel, index):
        listed = self.order.get(index, [])
        if rel not in listed:
            return None, None
        k = listed.index(rel)
        return (listed[k - 1] if k else None), (listed[k + 1] if k + 1 < len(listed) else None)

    def render(self, rel):
        page = Page(self, rel)
        lines = self.pages[rel]
        if not lines[0].startswith('# '):
            raise ValueError(f'{rel}: no title line')
        title_md, body = lines[0][2:].strip(), lines[1:]
        crumbs, index = [], None
        for k, line in enumerate(body[:3]):
            if line.startswith('[Archive index]('):
                for label, target in re.findall(r'\[([^\]]+)\]\(([^)]+)\)', line):
                    if label in ('Archive index', 'Source'):
                        continue
                    index = posixpath.normpath(posixpath.join(posixpath.dirname(rel), target))
                    crumbs.append((label, page.href(target)))
                body = body[:k] + body[k + 1:]
                break
        lede = ''
        if rel == 'README.md':
            title_md = "Jon's Arm Reference"
            body = [line for line in body if not line.startswith('Offline Markdown archive of ')]
            lede = (f'<p class="lede">Every Armv8-A and Armv9-A instruction and system register, '
                    f'version {VERSION}, kept offline.</p>')
        content = page.resolve_fields(page.blocks(body))
        title = page.inline(title_md)
        h2 = [(sid, text) for _, _, sid, level, text in page.heads if level == 2]
        toc = ''
        if len(h2) >= 3:
            toc = '<ul class="toc">' + ''.join(f'<li><a href="#{sid}">{page.inline(t)}</a></li>' for sid, t in h2) + '</ul>'
        depth = rel.count('/')
        root = '../' * depth
        bar = f'<a class="site" href="{root}index.html">Arm reference</a>'
        bar += ''.join(f'<a href="{html.escape(href)}">{esc(label)}</a>' for label, href in crumbs if href)
        bar += '<span class="grow"></span>'
        before, after = self.neighbours(rel, index) if index else (None, None)
        pager = ''
        if before or after:
            def go(target, text):
                return f'<a href="{html.escape(page.href(posixpath.relpath(target, posixpath.dirname(rel))))}">{text}</a>'
            bar += (go(before, '← previous') if before else '') + (go(after, 'next →') if after else '')
            pager = ('<nav class="pager">' +
                     (go(before, '← ' + page.inline(self.titles[before])) if before else '<span></span>') +
                     (go(after, page.inline(self.titles[after]) + ' →') if after else '<span></span>') + '</nav>')
        csp = ("default-src 'none'; style-src 'unsafe-inline'; " + ("img-src data:; " if page.images else '') +
               "base-uri 'none'; form-action 'none'")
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
<h1>{title}</h1>
{lede}{toc}
{content}
{pager}
<footer>Armv8-A and Armv9-A reference, version {VERSION}. {COPYRIGHT} Offline copy of Jon's Arm Reference.</footer>
</main>
</body>
</html>
'''


def main(argv):
    check = argv[1:] == ['--check']
    if argv[1:] and not check:
        print(__doc__.strip().split('\n\n')[1])
        return 2
    book = Book()
    built = {out_name(rel): book.render(rel) for rel in sorted(book.pages)}
    if book.broken:
        print('broken links:', *book.broken[:20], sep='\n  ')
        return 1
    existing = set()
    for folder, _, files in os.walk(OUT):
        for name in files:
            if name.endswith('.html'):
                existing.add(os.path.relpath(os.path.join(folder, name), OUT).replace(os.sep, '/'))
    if check:
        differ = [rel for rel, text in built.items()
                  if rel not in existing or open(os.path.join(OUT, rel), encoding='utf-8').read() != text]
        stale = sorted(existing - set(built))
        for rel in differ[:20] + stale[:20]:
            print('differs:' if rel in built else 'stale:', rel)
        print(f'{len(built)} pages; {len(differ)} differ; {len(stale)} stale')
        return 1 if differ or stale else 0
    for rel, text in built.items():
        path = os.path.join(OUT, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w', encoding='utf-8') as handle:
            handle.write(text)
    for rel in sorted(existing - set(built)):
        os.remove(os.path.join(OUT, rel))
    print(f'{len(built)} pages written to {OUT}; {book.external} links off the machine dropped')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
