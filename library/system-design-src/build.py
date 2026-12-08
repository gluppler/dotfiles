#!/usr/bin/env python3
"""Import The System Design Primer into library/system-design-reference/primer in the Arm Reference layout.

    python3 -B library/system-design-src/build.py [archive]          write the pages
    python3 -B library/system-design-src/build.py [archive] --check  exit 1 if any page or figure differs or is stale
"""
import argparse
import html
import importlib.util
import json
import posixpath
import re
import sys
import tarfile
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).resolve().parent
LIBRARY = HERE.parent
OUT = LIBRARY / 'system-design-reference' / 'primer'
RECORD = 'doc-system-design'
REVISION = 'ae9bbd7b02d90b9866215de185217d33f39ab733'
PREFIX = f'system-design-primer-{REVISION}/'
TITLE = 'The System Design Primer'
UNIMPORTED = {'CONTRIBUTING.md', 'README-ja.md', 'README-zh-Hans.md', 'README-zh-TW.md', 'TRANSLATIONS.md'}
UPSTREAM = re.compile(r'https?://github\.com/donnemartin/system-design-primer(?:/(?:blob|tree)/master/([^#?]*))?/?(?:#(.*))?$')


def credit(file):
    licence = posixpath.relpath('primer/license.html', posixpath.dirname(file))
    return (f'{TITLE} by Donne Martin, licensed under <a href="{licence}">CC BY 4.0</a> '
            f'(creativecommons.org/licenses/by/4.0), from github.com/donnemartin/system-design-primer. Adapted for offline reading from revision '
            f'<code>{REVISION[:9]}</code> by <code>library/system-design-src/build.py</code>; see its NOTICE.md for the changes.')
SOLUTIONS = ['pastebin', 'twitter', 'web_crawler', 'mint', 'social_graph', 'query_cache', 'sales_rank', 'scaling_aws']
DESIGNS = ['hash_table', 'lru_cache', 'call_center', 'deck_of_cards', 'parking_lot', 'online_chat']
IMAGE = re.compile(r'\.(png|jpe?g|gif)$', re.I)

spec = importlib.util.spec_from_file_location('notes_build', LIBRARY / 'notes-src' / 'build.py')
notes = importlib.util.module_from_spec(spec)
spec.loader.exec_module(notes)
esc, attr, slug, document, NOTE_CSS = notes.esc, notes.attr, notes.slug, notes.document, notes.NOTE_CSS
LIST_ITEM = re.compile(r'^( *)([-*]|\d+\.) ')


def github_slug(text):
    text = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', text).strip().lower()
    return re.sub(r'[^\w\- ]', '', text).replace(' ', '-')


def figure_html(src, caption):
    cap = f'<figcaption>{caption}</figcaption>' if caption else ''
    return f'<figure><img src="{attr(src)}" alt="{attr(re.sub("<[^>]+>", "", caption) or "Diagram")}"/>{cap}</figure>'


def html_blocks(text):
    def figure(match):
        block = match.group(1)
        src = re.search(r'<img src="([^"]+)"', block)
        cap = re.search(r'<i>(.*?)</i>', block, re.S)
        caption = ''
        if cap:
            link = re.match(r'\s*<a href="?([^">\s]+)"?>(.*?)</a>\s*$', cap.group(1), re.S)
            caption = f'{link.group(2).strip()} <{link.group(1)}>' if link else cap.group(1).strip()
        if not src:
            return f'\n<i>{caption}</i>\n' if caption else '\n'
        return f'\n::image {src.group(1)}|{caption}\n'

    text = re.sub(r'<p align="center">(.*?)</p>', figure, text, flags=re.S)
    text = re.sub(r'<i>(.*?) <((?:https?)://[^>\s]+)></i>', r'*\1 <\2>*', text).replace(':+1:', '\U0001F44D')
    text = re.sub(r'<sup><a href="?([^">\s]+)"?>(.*?)</a></sup>', r' [\2](\1)', text)
    text = re.sub(r'!\[([^\]]*)\]\(([^)\s]+)\)', lambda m: f'\n::image {m.group(2)}|{m.group(1)}\n', text)
    return text.replace('<br/>', '').replace('<br>', '')


def normalize(text):
    lines, out, fence, in_list, i = text.split('\n'), [], False, False, 0
    while i < len(lines):
        line = lines[i]
        if line.lstrip().startswith('```'):
            fence = not fence
            if in_list:
                indent = len(line) - len(line.lstrip())
                out.append(' ' * (indent // 2) + line.lstrip())
            else:
                out.append(line.lstrip())
            i += 1
            continue
        if fence:
            if in_list:
                indent = len(line) - len(line.lstrip())
                out.append(' ' * (indent // 2) + line.lstrip() if line.strip() else '')
            else:
                out.append(line)
            i += 1
            continue
        if LIST_ITEM.match(line) and (not line.startswith(' ') or in_list):
            in_list = True
            indent = len(LIST_ITEM.match(line).group(1))
            out.append(' ' * (indent // 2) + line.lstrip())
        elif in_list and line.startswith('  ') and line.strip():
            indent = len(line) - len(line.lstrip())
            out.append(' ' * (indent // 2) + line.lstrip())
        elif not line.strip():
            k = i + 1
            while k < len(lines) and not lines[k].strip():
                k += 1
            if in_list and k < len(lines) and not (lines[k].startswith('  ') or LIST_ITEM.match(lines[k])):
                in_list = False
            out.append('')
        elif line.startswith('    ') and not in_list and (not out or not out[-1].strip()):
            block = []
            while i < len(lines) and (lines[i].startswith('    ') or not lines[i].strip()):
                block.append(lines[i][4:])
                i += 1
            while block and not block[-1].strip():
                block.pop()
            out += ['```', *block, '```', '']
            continue
        else:
            in_list = False
            out.append(line)
        i += 1
    return '\n'.join(out)


class PrimerPage(notes.Page):
    def __init__(self, source, output, anchors, files, images):
        super().__init__('', source, {}, output)
        self.source, self.anchors, self.files, self.images = source, anchors, files, images
        self.dropped = []

    def relative(self, target):
        return posixpath.relpath(target, posixpath.dirname(self.output))

    def target(self, address):
        upstream = UPSTREAM.match(address)
        if upstream and (upstream.group(1) or upstream.group(2)):
            path, frag = (upstream.group(1) or 'README.md').rstrip('/'), upstream.group(2) or ''
            if (path, frag.lower()) in self.anchors or (not frag and path in self.files):
                return self.local(path, frag, address)
        if re.match(r'[a-zA-Z][a-zA-Z0-9+.-]*:', address):
            return None
        path, _, frag = address.partition('#')
        if not path and frag:
            path = self.source
        return self.local(posixpath.normpath(posixpath.join(posixpath.dirname(self.source), path)), frag, address)

    def local(self, resolved, frag, address):
        if frag and (resolved, frag.lower()) in self.anchors:
            page, sid = self.anchors[(resolved, frag.lower())]
            return self.relative(page) + (f'#{sid}' if sid else '')
        if frag and resolved in self.files and resolved != self.source:
            self.dropped.append(address)
            return False
        if resolved in self.files:
            return self.relative(self.files[resolved])
        if resolved in self.images:
            return self.relative(self.images[resolved])
        self.dropped.append(address)
        return False

    def image(self, src, caption):
        name = src.rsplit('/', 1)[-1]
        resolved = posixpath.normpath(posixpath.join(posixpath.dirname(self.source), src))
        local = self.images.get(resolved) or next((v for k, v in self.images.items() if k.rsplit('/', 1)[-1] == name), None)
        text = self.inline(caption) if caption else ''
        if local:
            return figure_html(self.relative(local), text)
        note = f'Diagram not included in the source archive: <span class="url">{esc(src)}</span>'
        return f'<div class="note"><p>{text + ". " if text else ""}{note}</p></div>'

    def blocks(self, lines, tight=False):
        out, chunk = [], []
        for line in lines:
            if line.startswith('::image '):
                if chunk:
                    out.append(super().blocks(chunk, tight))
                    chunk = []
                src, _, caption = line[len('::image '):].partition('|')
                out.append(self.image(src.strip(), caption.strip()))
            else:
                chunk.append(line)
        if chunk:
            out.append(super().blocks(chunk, tight))
        return '\n'.join(part for part in out if part).replace('', '<br/>')


def read_archive(archive):
    record = next(line for line in (LIBRARY / 'sources.lock').read_text().splitlines() if line.startswith(RECORD + '|'))
    if not archive.is_file():
        raise SystemExit(f'{archive} is missing. Download {record.split("|")[3]} '
                         f'(sources.lock record {RECORD}) to that path, or pass the archive path.')
    data = archive.read_bytes()
    if sha256(data).hexdigest() != record.split('|')[2]:
        raise ValueError(f'{archive} does not match {RECORD} in sources.lock')
    files = {}
    with tarfile.open(archive, 'r:gz') as tar:
        for member in tar.getmembers():
            if member.isfile() and member.name.startswith(PREFIX):
                files[member.name[len(PREFIX):]] = tar.extractfile(member).read()
    return files


def split_sections(text):
    intro, sections, current = [], [], None
    for line in text.split('\n'):
        if line.startswith('## '):
            current = (line[3:].strip(), [])
            sections.append(current)
        elif current:
            current[1].append(line)
        else:
            intro.append(line)
    return intro, sections


def notebook(raw):
    cells = json.loads(raw)['cells']
    parts = []
    for cell in cells:
        source = ''.join(cell['source'])
        if cell['cell_type'] == 'markdown':
            parts.append(source)
        elif source.strip():
            parts.append(f'```\n{source.rstrip()}\n```')
    return '\n\n'.join(parts)


def build(archive):
    files = read_archive(archive)
    readme = files['README.md'].decode('utf-8')
    intro, sections = split_sections(readme)
    pages, order, anchors, targets, images = {}, [], {}, {}, {}

    for name in sorted(files):
        if IMAGE.search(name):
            out = f"primer/{'solutions/' if name.startswith('solutions/') else ''}images/{name.rsplit('/', 1)[-1]}"
            images[name] = out

    used = {}
    for heading, _ in sections:
        stem = slug(heading)
        used[stem] = used.get(stem, 0) + 1
        file = f'primer/{stem}.html' if used[stem] == 1 else f'primer/{stem}-{used[stem]}.html'
        order.append((file, heading, None))
    for name in SOLUTIONS:
        source = f'solutions/system_design/{name}/README.md'
        title = files[source].decode('utf-8').split('\n', 1)[0].lstrip('# ').strip()
        order.append((f'primer/solutions/{name.replace("_", "-")}.html', title, source))
        targets[source] = f'primer/solutions/{name.replace("_", "-")}.html'
        targets[f'solutions/system_design/{name}'] = targets[source]
    for name in DESIGNS:
        source = next(n for n in files if n.startswith(f'solutions/object_oriented_design/{name}/') and n.endswith('.ipynb'))
        order.append((f'primer/object-oriented/{name.replace("_", "-")}.html', None, source))
        targets[source] = f'primer/object-oriented/{name.replace("_", "-")}.html'
        targets[f'solutions/object_oriented_design/{name}'] = targets[source]
    targets['README.md'] = 'primer/index.html'
    targets[''] = 'primer/index.html'
    targets['.'] = 'primer/index.html'

    page_text = {}
    for (file, heading, source), (_, body) in zip(order, sections):
        page_text[file] = ('README.md', heading, '\n'.join(body))
    for file, heading, source in order[len(sections):]:
        raw = files[source]
        text = notebook(raw) if source.endswith('.ipynb') else raw.decode('utf-8')
        lines = text.split('\n')
        if heading is None:
            heading = next((l.lstrip('# ').strip() for l in lines if l.startswith('#')), source.rsplit('/', 2)[-2])
        title = next((k for k, l in enumerate(lines) if l.startswith('# ')), None)
        if title is not None:
            text = '\n'.join(lines[:title] + lines[title + 1:])
        page_text[file] = (source, heading, text)

    anchors_raw = {}
    seen_readme = {}
    for file, (source, heading, text) in page_text.items():
        if source == 'README.md':
            for line in [f'## {heading}'] + normalize(html_blocks(text)).split('\n'):
                if m := notes.HEAD.match(line):
                    base = github_slug(m.group(2))
                    key = base if base not in seen_readme else f'{base}-{seen_readme[base]}'
                    seen_readme[base] = seen_readme.get(base, 0) + 1
                    anchors_raw[('README.md', key)] = (file, m.group(2).strip())
        else:
            seen = {}
            for line in normalize(html_blocks(text)).split('\n'):
                if m := notes.HEAD.match(line):
                    base = github_slug(m.group(2))
                    key = base if base not in seen else f'{base}-{seen[base]}'
                    seen[base] = seen.get(base, 0) + 1
                    anchors_raw[(source, key)] = (file, m.group(2).strip())

    rendered = {}
    for file, (source, heading, text) in page_text.items():
        page = PrimerPage(source, file, {}, targets, images)
        page.blocks(normalize(html_blocks(text)).split('\n'))
        rendered[file] = (page, '')

    for key, (file, text) in anchors_raw.items():
        page = rendered[file][0]
        sid = next((s for _, s, t in page.heads if t == text), None)
        anchors[key] = (file, sid or '')
    for file, (source, heading, text) in page_text.items():
        page = PrimerPage(source, file, anchors, targets, images)
        body = page.blocks(normalize(html_blocks(text)).split('\n'))
        rendered[file] = (page, body)
    missing = [f'{file}: {addr}' for file, (page, _) in rendered.items() for addr in page.dropped
               if addr.partition('#')[0].rsplit('/', 1)[-1] not in UNIMPORTED]
    if missing:
        raise ValueError('Broken local links:\n' + '\n'.join(missing))

    for source in sorted(files):
        if source.startswith('solutions/') and source.endswith('.py') and not source.endswith('__init__.py'):
            folder = '/'.join(source.split('/')[:3])
            file = targets[folder]
            page, body = rendered[file]
            rendered[file] = (page, body + f'\n<h2 id="{attr(slug(source.rsplit("/", 1)[-1]))}">Source file: <code>{esc(source.rsplit("/", 1)[-1])}</code></h2>'
                              f'\n<pre><code>{esc(files[source].decode("utf-8").rstrip())}</code></pre>')
    for name in SOLUTIONS:
        file = targets[f'solutions/system_design/{name}']
        page, body = rendered[file]
        diagrams = [n for n in sorted(files) if n.startswith(f'solutions/system_design/{name}/') and IMAGE.search(n)]
        figs = ''.join(figure_html(posixpath.relpath(images[n], posixpath.dirname(file)), esc(n.rsplit('/', 1)[-1])) for n in diagrams)
        rendered[file] = (page, body + f'\n<h2 id="diagrams-in-the-source">Diagrams in the source</h2>\n{figs}')

    guide = next(f for f, h, s in order if h == 'Study guide')
    page, body = rendered[guide]
    rendered[guide] = (page, body + '\n' + figure_html(posixpath.relpath(images['resources/study_guide.png'], posixpath.dirname(guide)),
                                                      'Study guide diagram from <code>resources/study_guide.png</code>'))

    titles = {file: (heading if source is None else page_text[file][1]) for file, heading, source in order}
    for k, (file, _, _) in enumerate(order):
        page, body = rendered[file]
        title = titles[file]
        before = order[k - 1][0] if k else None
        after = order[k + 1][0] if k + 1 < len(order) else None

        def go(target, label, style=''):
            return f'<a{style} href="{attr(posixpath.relpath(target, posixpath.dirname(file)))}">{label}</a>'

        h2 = [(sid, text) for level, sid, text in page.heads if level == 2]
        toc = '<ul class="toc">' + ''.join(f'<li><a href="#{attr(sid)}">{page.inline(t)}</a></li>' for sid, t in h2) + '</ul>' if h2 else ''
        bar = (go('../index.html', 'Library', ' class="site"') + go('index.html', 'System Design')
               + go('primer/index.html', 'Primer') + '<span class="grow"></span>')
        bar += (go(before, '← previous') if before else '') + (go(after, 'next →') if after else '')
        pager = ('<nav class="pager">' + (go(before, f'← {esc(titles[before])}') if before else '<span></span>')
                 + (go(after, f'{esc(titles[after])} →') if after else '<span></span>') + '</nav>')
        pages[file] = document(title, bar, f'<h1>{page.inline(title)}</h1>\n{toc}\n{body}\n{pager}', credit(file), css=NOTE_CSS)

    index = PrimerPage('README.md', 'primer/index.html', anchors, targets, images)
    intro_body = index.blocks(normalize(html_blocks('\n'.join(l for l in intro if not l.startswith('# ')))).split('\n'))
    groups = [('Primer', [f for f, _, s in order if s is None]),
              ('System design interview solutions', [f for f, _, s in order if s and 'system_design' in s]),
              ('Object-oriented design solutions', [f for f, _, s in order if s and 'object_oriented' in s])]
    contents = ''.join(f'<h2 id="{attr(slug(head))}">{esc(head)}</h2><ul>'
                       + ''.join(f'<li><a href="{attr(posixpath.relpath(f, "primer"))}">{index.inline(titles[f])}</a></li>' for f in items)
                       + '</ul>' for head, items in groups)
    pages['primer/index.html'] = document(
        TITLE, '<a class="site" href="../../index.html">Library</a><a href="../index.html">System Design</a><span class="grow"></span>',
        f'<h1>{TITLE}</h1>\n{intro_body}\n<nav class="contents">{contents}</nav>', credit('primer/index.html') + f' {len(order)} pages.', css=NOTE_CSS)

    result = {}
    for file, text in pages.items():
        result['system-design-reference/' + file] = text.encode('utf-8')
    for source, out in images.items():
        result['system-design-reference/' + out] = files[source]
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path, nargs='?',
                        default=LIBRARY / 'mirror' / RECORD / REVISION)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args(argv)
    built = build(args.archive)
    present = {str(p.relative_to(LIBRARY)) for p in OUT.rglob('*') if p.is_file()} if OUT.exists() else set()
    differ = [rel for rel, data in built.items() if not (LIBRARY / rel).is_file() or (LIBRARY / rel).read_bytes() != data]
    stale = sorted(present - set(built))
    if args.check:
        print(f'{len(built)} files; {len(differ)} differ; {len(stale)} stale')
        return 1 if differ or stale else 0
    for rel, data in built.items():
        (LIBRARY / rel).parent.mkdir(parents=True, exist_ok=True)
        (LIBRARY / rel).write_bytes(data)
    for rel in stale:
        (LIBRARY / rel).unlink()
    print(f'{len(built)} files written; {len(stale)} stale removed')
    return 0


if __name__ == '__main__':
    sys.exit(main())
