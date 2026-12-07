#!/usr/bin/env python3
"""Build HTML pages in Jon's Arm Reference layout from library/notes-src/topics/* and secret-knowledge/*.md.

Reads topics/<topic>/{topic.json,*.md} -> ../<topic>-reference/{index.html,<page>.html},
reads ../secret-knowledge/*.md -> ../secret-knowledge/*.html, and writes ../index.html.
Pages carry no scripts and load nothing from the network; web addresses appear as text.

    python3 build.py           write the pages and remove stale generated HTML
    python3 build.py --check   rebuild in memory; exit 1 if any page differs, is stale, or library/reference exists
"""
import html
import json
import os
import posixpath
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TOPICS_DIR = os.path.join(HERE, 'topics')
LIBRARY = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import figures
from related import RELATED
sys.path.insert(0, LIBRARY)
from reference_layout import CSS, document

NOTE_CSS = CSS + '.url { overflow-wrap: anywhere; }\n'

HEAD = re.compile(r'^(#{1,6}) (.*)$')
LIST = re.compile(r'^([-*]|\d+\.) (.*)$')
RULE = re.compile(r'^\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?\s*$')
ESCAPE = re.compile(r'\\([!-/:-@\[-`{-~])')
AUTOLINK = re.compile(r'<((?:https?|ftp)://[^>\s]+)>')


def esc(text):
    return html.escape(text, quote=False)


def attr(text):
    return html.escape(text, quote=True)


def slug(text):
    return re.sub(r'[^a-z0-9]+', '-', text.lower()).strip('-') or 'section'


def plain(markdown):
    text = ESCAPE.sub(r'\1', markdown.replace('`', ''))
    text = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', text)
    return re.sub(r'\*+', '', text).strip()


def starts_block(lines, i):
    line = lines[i]
    return bool(line.startswith(('```', '>', '::figure ')) or HEAD.match(line) or LIST.match(line)
                or (line.startswith('|') and i + 1 < len(lines) and RULE.match(lines[i + 1])))


def cells(row):
    row = row.strip()
    row = row[1:] if row.startswith('|') else row
    row = row[:-1] if row.endswith('|') and not row.endswith('\\|') else row
    return [part.strip().replace('\\|', '|') for part in re.split(r'(?<!\\)\|', row)]


class Page:
    def __init__(self, folder, name, known_rel, output):
        self.folder, self.name, self.known_rel, self.output = folder, name, known_rel, output
        self.ids, self.heads, self.addresses, self.missing = set(), [], 0, []

    def anchor(self, text):
        base = slug(text)
        sid, n = base, 2
        while sid in self.ids:
            sid, n = f'{base}-{n}', n + 1
        self.ids.add(sid)
        return sid

    def target(self, address):
        if re.match(r'[a-zA-Z][a-zA-Z0-9+.-]*:', address):
            return None
        path, _, frag = address.partition('#')
        if not path:
            return address
        resolved = posixpath.normpath(posixpath.join(posixpath.dirname(self.output), path))
        if resolved in self.known_rel:
            target = self.known_rel[resolved]
            return posixpath.relpath(target, posixpath.dirname(self.output)) + (f'#{frag}' if frag else '')
        local_md = posixpath.normpath(posixpath.join(self.folder, path))
        if local_md in self.known_rel:
            target = self.known_rel[local_md]
            return posixpath.relpath(target, posixpath.dirname(self.output)) + (f'#{frag}' if frag else '')
        self.missing.append(address)
        return False

    def inline(self, text, kept=None):
        top = kept is None
        kept = [] if top else kept

        def keep(fragment):
            kept.append(fragment)
            return f'\ue000{len(kept) - 1}\ue001'

        def web(address):
            self.addresses += 1
            return f'<span class="url">{esc(address)}</span>'

        text = re.sub(r'`([^`]+)`', lambda m: keep(f'<code>{esc(m.group(1))}</code>'), text)
        text = ESCAPE.sub(lambda m: keep(esc(m.group(1))), text)
        text = AUTOLINK.sub(lambda m: keep(web(m.group(1))), text)

        def link(match):
            label, addr = match.group(1), match.group(2).strip()
            href = self.target(addr)
            if href is None:
                return keep(f'{self.inline(label, kept)} ({web(addr)})')
            if href is False:
                return keep(self.inline(label, kept))
            return keep(f'<a href="{attr(href)}">{self.inline(label, kept)}</a>')

        text = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', link, text)
        text = esc(text)
        text = re.sub(r'\*\*(?=\S)(.+?)(?<=\S)\*\*', r'<strong>\1</strong>', text)
        text = re.sub(r'(?<![\w*])\*(?=[^\s*])(.+?)(?<=[^\s*])\*(?![\w*])', r'<em>\1</em>', text)
        if top:
            while '\ue000' in text:
                text = re.sub('\ue000(\\d+)\ue001', lambda m: kept[int(m.group(1))], text)
        return text

    def blocks(self, lines, tight=False):
        out, i, n = [], 0, len(lines)
        while i < n:
            line = lines[i]
            if not line.strip():
                i += 1
            elif line.startswith('::figure '):
                key = line[len('::figure '):].strip()
                out.append(figures.render(key))
                i += 1
            elif line.startswith('```'):
                i += 1
                code = []
                while i < n and not lines[i].startswith('```'):
                    code.append(lines[i])
                    i += 1
                i += 1
                out.append(f'<pre><code>{esc(chr(10).join(code))}</code></pre>')
            elif m := HEAD.match(line):
                level = min(len(m.group(1)), 5)
                sid = self.anchor(plain(m.group(2)))
                self.heads.append((level, sid, m.group(2).strip()))
                out.append(f'<h{level} id="{attr(sid)}">{self.inline(m.group(2).strip())}</h{level}>')
                i += 1
            elif line.startswith('>'):
                quote = []
                while i < n and lines[i].startswith('>'):
                    quote.append(lines[i][2:] if lines[i].startswith('> ') else lines[i][1:])
                    i += 1
                out.append(f'<div class="note">{self.blocks(quote)}</div>')
            elif LIST.match(line):
                i = self.listing(lines, i, out)
            elif line.startswith('|') and i + 1 < n and RULE.match(lines[i + 1]):
                rows = []
                while i < n and lines[i].startswith('|'):
                    rows.append(lines[i])
                    i += 1
                out.append(self.table(rows))
            else:
                para = []
                while i < n and lines[i].strip() and not starts_block(lines, i):
                    para.append(lines[i].strip())
                    i += 1
                text = self.inline(' '.join(para))
                out.append(text if tight else f'<p>{text}</p>')
        return '\n'.join(out)

    def listing(self, lines, i, out):
        ordered = lines[i][0].isdigit()
        items, loose, n = [], False, len(lines)
        while i < n and (m := LIST.match(lines[i])) and m.group(1)[0].isdigit() == ordered:
            item = [m.group(2)]
            i += 1
            while True:
                if i < n and lines[i].startswith('  '):
                    item.append(lines[i][2:])
                    i += 1
                elif i < n and not lines[i].strip():
                    k = i
                    while k < n and not lines[k].strip():
                        k += 1
                    if k < n and (m2 := LIST.match(lines[k])) and m2.group(1)[0].isdigit() == ordered:
                        loose, i = True, k
                        break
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


def load_topics():
    topics = []
    for name in sorted(os.listdir(TOPICS_DIR)):
        tdir = os.path.join(TOPICS_DIR, name)
        meta_path = os.path.join(tdir, 'topic.json')
        if os.path.isdir(tdir) and os.path.isfile(meta_path):
            meta = json.loads(open(meta_path, encoding='utf-8').read())
            topics.append((tdir, meta))
    return topics


CORE = [
    ('electronics/00-contents.html', 'Electronics guide', 'Illustrated, animated guide from schematic symbols through circuits, signals, robotics, PCB design, transmission lines, and parts.'),
    ('arm-reference/index.html', "Jon's Arm Reference", 'Every Armv8-A and Armv9-A instruction and system register (version 2026.09).'),
    ('c-reference/index.html', 'C Reference', 'Full offline C standard library and language reference (cppreference snapshot).'),
    ('cpp-reference/index.html', 'C++ Reference', 'Full offline C++ standard library and language reference (cppreference snapshot).'),
    ('go-reference/index.html', 'Go Reference', 'Offline Go 1.27.4 specification, memory model, standard library, and tooling reference.'),
    ('rust-reference/index.html', 'Rust Reference', 'Offline Rust 1.95.0 Book, Standard Library, and reference documentation.'),
]


def link_list(heading, items, output):
    for target, _ in items:
        if not os.path.exists(os.path.join(LIBRARY, target)):
            raise ValueError(f'{output}: related reference {target} does not exist')
    rows = ''.join(f'<li><a href="{attr(posixpath.relpath(t, posixpath.dirname(output)))}">{esc(label)}</a></li>' for t, label in items)
    return f'<nav class="related"><h2 id="{attr(slug(heading))}">{esc(heading)}</h2><ul>{rows}</ul></nav>'


def build():
    topics = load_topics()
    directory = [(href, name) for href, name, _ in CORE]
    directory += [(f"{m['dir_name']}/index.html", m['title']) for _, m in topics]
    directory.append(('secret-knowledge/index.html', 'The Book of Secret Knowledge'))
    known_rel = {
        'arm-reference/index.html': 'arm-reference/index.html',
        'electronics/00-contents.html': 'electronics/00-contents.html',
    }
    for _, meta in topics:
        dname = meta['dir_name']
        known_rel[f'{dname}/index.html'] = f'{dname}/index.html'
        for sec in meta['sections']:
            for p in sec['pages']:
                out = f"{dname}/{p['file'][:-3]}.html"
                known_rel[out] = out
                known_rel[f"{dname}/{p['file']}"] = out

    sk_dir = os.path.join(LIBRARY, 'secret-knowledge')
    sk_names = sorted(n for n in os.listdir(sk_dir) if n.endswith('.md'))
    sk_names = [n for n in sk_names if n != 'LICENSE.md'] + [n for n in sk_names if n == 'LICENSE.md']
    for n in sk_names:
        out = f'secret-knowledge/{n[:-3]}.html'
        known_rel[f'secret-knowledge/{n}'] = out
        known_rel[out] = out

    pages = {}
    missing_links = []

    for tdir, meta in topics:
        dname = meta['dir_name']
        flat_pages = [p for sec in meta['sections'] for p in sec['pages']]
        for idx, pmeta in enumerate(flat_pages):
            md_name = pmeta['file']
            output = f'{dname}/{md_name[:-3]}.html'
            lines = open(os.path.join(tdir, md_name), encoding='utf-8').read().split('\n')
            page = Page(dname, md_name, known_rel, output)
            body = page.blocks(lines[1:] if lines[0].startswith('# ') else lines)
            if page.missing:
                missing_links.extend(f'{output}: {addr}' for addr in page.missing)
            h2 = [(sid, text) for level, sid, text in page.heads if level == 2]
            toc = ''
            if h2:
                toc = '<ul class="toc">' + ''.join(f'<li><a href="#{attr(sid)}">{page.inline(t)}</a></li>' for sid, t in h2) + '</ul>'

            def go(target, label, style=''):
                href = posixpath.relpath(target, posixpath.dirname(output))
                return f'<a{style} href="{attr(href)}">{label}</a>'

            before = flat_pages[idx - 1] if idx > 0 else None
            after = flat_pages[idx + 1] if idx + 1 < len(flat_pages) else None
            bar = go('index.html', 'Library', ' class="site"')
            bar += go(f'{dname}/index.html', esc(meta['short_title'])) + '<span class="grow"></span>'
            bar += (go(f"{dname}/{before['file'][:-3]}.html", '← previous') if before else '')
            bar += (go(f"{dname}/{after['file'][:-3]}.html", 'next →') if after else '')
            pager = ('<nav class="pager">' +
                     (go(f"{dname}/{before['file'][:-3]}.html", f"← {esc(before['title'])}") if before else '<span></span>') +
                     (go(f"{dname}/{after['file'][:-3]}.html", f"{esc(after['title'])} →") if after else '<span></span>') +
                     '</nav>')
            if RELATED.get(meta['id']):
                body += '\n' + link_list('Full references', RELATED[meta['id']], output)
            footer = f"{esc(meta['title'])}. Offline reference built from <code>notes-src/topics/{esc(meta['id'])}/{esc(md_name)}</code>."
            pages[output] = document(pmeta['title'], bar, f"<h1>{esc(pmeta['title'])}</h1>\n{toc}\n{body}\n{pager}", footer, css=NOTE_CSS)

        sec_html = []
        for sec in meta['sections']:
            sid = slug(sec['heading'])
            items = ''.join(f'<li><a href="{attr(p["file"][:-3] + ".html")}">{esc(p["title"])}</a></li>' for p in sec['pages'])
            sec_html.append(f'<h2 id="{attr(sid)}">{esc(sec["heading"])}</h2><ul>{items}</ul>')
        imports = []
        for imp in meta.get('imports', []):
            target = f"{dname}/{imp['dir']}/index.html"
            if not os.path.exists(os.path.join(LIBRARY, target)):
                raise ValueError(f'{dname}/index.html: imported manual {target} does not exist; run {imp["builder"]}')
            imports.append(f'<li><a href="{attr(imp["dir"] + "/index.html")}">{esc(imp["title"])}</a> <span class="lede">{esc(imp["lede"])}</span></li>')
        if imports:
            sec_html.insert(0, f'<h2 id="imported-manuals">Imported manuals</h2><ul>{"".join(imports)}</ul>')
        bar = f'<a class="site" href="../index.html">Library</a><span class="grow"></span>'
        idx_out = f'{dname}/index.html'
        related_html = link_list('Full references', RELATED[meta['id']], idx_out) if RELATED.get(meta['id']) else ''
        others = [(h, n) for h, n in directory if h != idx_out]
        idx_body = (f"<h1>{esc(meta['title'])}</h1>\n<p class=\"lede\">{esc(meta['lede'])}</p>\n<nav class=\"contents\">{''.join(sec_html)}</nav>"
                    f"{related_html}{link_list('Library directory', others, idx_out)}")
        pages[f'{dname}/index.html'] = document(meta['title'], bar, idx_body, f"{esc(meta['title'])}: {len(flat_pages)} pages.")

    sk_titles = []
    for name in sk_names:
        lines = open(os.path.join(sk_dir, name), encoding='utf-8').read().split('\n')
        out = f'secret-knowledge/{name[:-3]}.html'
        title = Page('secret-knowledge', name, known_rel, out).inline(lines[0][2:].strip()) if name != 'LICENSE.md' else 'License'
        sk_titles.append((out, title, lines))
    for k, (output, title, lines) in enumerate(sk_titles):
        name = sk_names[k]
        page = Page('secret-knowledge', name, known_rel, output)
        body = f'<pre>{esc(chr(10).join(lines).strip())}</pre>' if name == 'LICENSE.md' else page.blocks(lines[1:])
        if page.missing:
            missing_links.extend(f'{output}: {addr}' for addr in page.missing)
        h2 = [(sid, text) for level, sid, text in page.heads if level == 2]
        toc = '<ul class="toc">' + ''.join(f'<li><a href="#{attr(sid)}">{page.inline(t)}</a></li>' for sid, t in h2) + '</ul>' if h2 else ''

        def go_sk(target, label, style=''):
            return f'<a{style} href="{attr(posixpath.relpath(target, posixpath.dirname(output)))}">{label}</a>'

        before = sk_titles[k - 1] if k else None
        after = sk_titles[k + 1] if k + 1 < len(sk_titles) else None
        bar = go_sk('index.html', 'Library', ' class="site"') + go_sk('secret-knowledge/index.html', 'The Book of Secret Knowledge') + '<span class="grow"></span>'
        bar += (go_sk(before[0], '← previous') if before else '') + (go_sk(after[0], 'next →') if after else '')
        pager = ('<nav class="pager">' +
                 (go_sk(before[0], f'← {before[1]}') if before else '<span></span>') +
                 (go_sk(after[0], f'{after[1]} →') if after else '<span></span>') + '</nav>')
        pages[output] = document(title, bar, f'<h1>{title}</h1>\n{toc}\n{body}\n{pager}', f'The Book of Secret Knowledge. Built from <code>secret-knowledge/{esc(name)}</code>.', css=NOTE_CSS)

    if missing_links:
        raise ValueError('Broken local links:\n' + '\n'.join(missing_links))

    sk_shelf = ''.join(f'<li><a href="{attr(posixpath.relpath(href, "secret-knowledge"))}">{title}</a></li>' for href, title, _ in sk_titles)
    pages['secret-knowledge/index.html'] = document(
        'The Book of Secret Knowledge', '<a class="site" href="../index.html">Library</a><span class="grow"></span>',
        f'<h1>The Book of Secret Knowledge</h1>\n<p class="lede">Selected chapters by trimstray under the MIT license.</p>\n<ul>{sk_shelf}</ul>',
        f'The Book of Secret Knowledge: {len(sk_titles)} pages.')

    core_items = CORE
    topic_by_cat = {}
    for _, meta in topics:
        topic_by_cat.setdefault(meta['category'], []).append((f"{meta['dir_name']}/index.html", meta['title'], meta['lede']))

    sections_html = [
        '<h2>Core References &amp; Full Language Shelves</h2><ul>' +
        ''.join(f'<li><a href="{attr(href)}">{esc(name)}</a> <span class="lede">{esc(desc)}</span></li>' for href, name, desc in core_items) +
        '</ul>'
    ]
    for cat in ('Languages', 'System & Hardware', 'Desktop & UI', 'Tools & Editors', 'Hardware & Firmware'):
        entries = topic_by_cat.get(cat, [])
        if entries:
            sections_html.append(
                f'<h2>{esc(cat)}</h2><ul>' +
                ''.join(f'<li><a href="{attr(href)}">{esc(name)}</a> <span class="lede">{esc(desc)}</span></li>' for href, name, desc in entries) +
                '</ul>'
            )
    sections_html.append(
        '<h2>Collections</h2><ul><li><a href="secret-knowledge/index.html">The Book of Secret Knowledge</a> '
        '<span class="lede">Systems programming, networking, security, and CLI reference chapters (MIT license).</span></li></ul>'
    )
    pages['index.html'] = document(
        'Offline library', '<a class="site" href="index.html">Library</a><span class="grow"></span>',
        '<h1>Offline library</h1>\n<p class="lede">Everything here reads with the network unplugged: every topic has its own top-level reference directory styled after Jon\'s Arm Reference.</p>\n' + '\n'.join(sections_html),
        'Offline library.')
    return pages, [meta['dir_name'] for _, meta in topics] + ['secret-knowledge']


def find_stale(managed_dirs, pages):
    imported = tuple(f"{m['dir_name']}/{imp['dir']}/" for _, m in load_topics() for imp in m.get('imports', []))
    stale = []
    for d in managed_dirs:
        dpath = os.path.join(LIBRARY, d)
        if not os.path.isdir(dpath):
            continue
        for root_dir, _, fns in os.walk(dpath):
            for fn in fns:
                if fn.endswith('.html'):
                    rel = os.path.relpath(os.path.join(root_dir, fn), LIBRARY).replace(os.sep, '/')
                    if rel not in pages and not rel.startswith(imported):
                        stale.append(rel)
    return sorted(stale)


def main(argv):
    check = argv[1:] == ['--check']
    if argv[1:] and not check:
        print(__doc__.strip().split('\n\n')[2])
        return 2
    if check and os.path.exists(os.path.join(LIBRARY, 'reference')):
        print('Legacy library/reference/ directory must be removed', file=sys.stderr)
        return 1
    pages, managed_dirs = build()
    stale = find_stale(managed_dirs, pages)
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
        for rel in stale:
            print('Stale:', rel, file=sys.stderr)
        return 1 if (differ or stale) else 0
    for rel in stale:
        os.remove(os.path.join(LIBRARY, rel))
    print(f'{len(pages)} pages; {len(differ)} written; {len(stale)} stale removed')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
