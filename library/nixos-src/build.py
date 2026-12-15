#!/usr/bin/env python3
"""Import the NixOS manual into library/nixos-reference/manual in the Arm Reference layout.

    python3 -B library/nixos-src/build.py [archive]          write the pages
    python3 -B library/nixos-src/build.py [archive] --check  exit 1 if any page differs or is stale
"""
import argparse
import importlib.util
import json
import posixpath
import re
import sys
import tarfile
import textwrap
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).resolve().parent
LIBRARY = HERE.parent
SHELF = 'nixos-reference'
OUT = LIBRARY / SHELF / 'manual'
RECORD = 'doc-nixos-manual'
REVISION = 'c555305170f8bdcc9d420912c04cdf3d6d61d08c'
PREFIX = f'nixpkgs-{REVISION}/'
MANUAL = 'nixos/doc/manual/'
NIXPKGS_NOTES = MANUAL + 'release-notes-nixpkgs/'
RELEASE_NOTES = MANUAL + 'release-notes/release-notes.md'
TITLE = 'NixOS Manual'
KEEP = (MANUAL, 'nixos/modules/', 'doc/release-notes/')
INCLUDE = re.compile(r'^```\{=include=\} (\w+)[^\n]*\n(.*?)^```[ \t]*$', re.M | re.S)
CODE = re.compile(r'^[ \t]*```.*?^[ \t]*```[ \t]*$', re.M | re.S)
ATTRS = re.compile(r'\s*\{([#.][^}]*)\}\s*$')
HEAD_ID = re.compile(r'^#{1,6} (.*?)\s*\{#([^}\s]+)[^}]*\}\s*$', re.M)
ANY_ID = re.compile(r'\{(?:[.#][^}\s]*\s+)*#([^}\s]+)[^}]*\}')
SPAN = re.compile(r'\[([^\]]*)\]\{#([^}\s]+)\}')
CLASSED = re.compile(r'\[([^\]]+)\]\{\.[^}]*\}')
ROLE = re.compile(r'\{(?:option|command|file|manpage|env|envvar|var)\}`([^`]+)`')
BARE = re.compile(r'\[\]\(#([^)\s]+)\)')
FENCE = re.compile(r'^:{3,}\s*(?:\{([^}]*)\}|([A-Za-z][\w-]*))?\s*$')
MODULE_DOC = re.compile(r'\bdoc\s*=\s*\./([^;\s]+\.md)\s*;')
GENERATED_IDS = re.compile(r'^(?:opt-|service-opt-|systemd-service-opt-|test-opt-)')


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


notes = load('notes_build', LIBRARY / 'notes-src' / 'build.py')
esc, attr, slug, document, NOTE_CSS = notes.esc, notes.attr, notes.slug, notes.document, notes.NOTE_CSS


def credit(file):
    licence = posixpath.relpath('manual/license.html', posixpath.dirname(file))
    return (f'{TITLE} by Eelco Dolstra and the Nixpkgs/NixOS contributors, licensed under the <a href="{licence}">MIT License</a>, '
            f'from github.com/NixOS/nixpkgs (<code>nixos/doc/manual</code>). Adapted for offline reading from revision '
            f'<code>{REVISION[:9]}</code>, the nixpkgs revision pinned in <code>flake.lock</code>, by '
            f'<code>library/nixos-src/build.py</code>; see its NOTICE.md for the changes.')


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
        for member in tar:
            name = member.name[len(PREFIX):]
            if member.isfile() and member.name.startswith(PREFIX) and (
                    name == 'COPYING' or (name.startswith(KEEP) and name.endswith(('.md', '.json', '.nix')))):
                files[name] = tar.extractfile(member).read()
    return files


def resolve(source, rel):
    path = posixpath.normpath(posixpath.join(posixpath.dirname(source), rel))
    return 'doc/release-notes/' + path[len(NIXPKGS_NOTES):] if path.startswith(NIXPKGS_NOTES) else path


def module_chapters(files):
    found, used = [], {}
    for name in sorted(files):
        if name.startswith('nixos/modules/') and name.endswith('.nix'):
            for doc in MODULE_DOC.findall(files[name].decode('utf-8', 'replace')):
                source = resolve(name, doc)
                if source in files:
                    stem = posixpath.basename(name)[:-4]
                    ident = posixpath.basename(posixpath.dirname(name)) if stem == 'default' else stem
                    used[ident] = used.get(ident, 0) + 1
                    found.append((ident if used[ident] == 1 else f'{ident}-{used[ident]}', source))
    return found


def generated(what):
    return f'\n> {what} is generated from the nixpkgs sources when the manual is built, so it is not part of this import.\n'


def deepen(text, by):
    out, fence = [], False
    for line in text.split('\n'):
        if line.lstrip().startswith('```'):
            fence = not fence
        elif not fence and (m := notes.HEAD.match(line)):
            line = '#' * min(len(m.group(1)) + by, 6) + ' ' + m.group(2)
        out.append(line)
    return '\n'.join(out)


def expand(source, text, files):
    def include(match):
        kind, body = match.group(1), match.group(2)
        if kind == 'options':
            fields = dict(line.split(':', 1) for line in body.strip().split('\n') if ':' in line)
            return generated(f'The option list `{fields.get("list-id", "options").strip()}`')
        parts = []
        for name in body.split():
            target = resolve(source, name)
            parts.append(deepen(expand(target, files[target].decode('utf-8'), files), 1))
        return '\n\n'.join(parts)
    text = INCLUDE.sub(include, text)
    return text.replace('@PYTHON_MACHINE_METHODS@', generated('The reference of `Machine` methods'))


MARKER = re.compile(r'^([-*+]|\d+[.)])( {1,4}|$)')
COMMENT = re.compile(rf'(?P<code>{CODE.pattern})|(?P<lead>^)?[ \t]*<!--(?P<body>.*?)-->[ \t]*(?P<end>\n|\Z)?', re.M | re.S)


def uncomment(text):
    def keep(m):
        if m.group('code'):
            return m.group('code')
        if not m.group('body').strip():
            return ''
        if m.group('lead') is None or m.group('end') is None:
            return f" *(source comment: {' '.join(m.group('body').split())})*" + (m.group('end') or '')
        body = textwrap.dedent(m.group('body').strip('\n')).strip()
        return f'\n::: {{.comment}}\n{body}\n:::\n\n'
    return COMMENT.sub(keep, text)


def relist(text):
    out, stack, fence, code, prev = [], [], None, False, ''
    for line in text.split('\n'):
        body = line.lstrip(' ')
        ind = len(line) - len(body)
        if not body:
            out.append('')
            prev = ''
            continue
        if fence is not None:
            base = stack[-1] if stack else 0
            out.append(' ' * (2 * len(stack)) + line[min(ind, base):])
            if body.startswith(fence):
                fence = None
            prev = body
            continue
        if code:
            base = (stack[-1] if stack else 0) + 4
            if ind >= base:
                out.append(' ' * (2 * len(stack)) + line[base:])
                continue
            out.append(' ' * (2 * len(stack)) + '```')
            code = False
        lazy = prev and not MARKER.match(body) and not body.startswith(('#', '```', ':::', '|'))
        while stack and ind < stack[-1] and not lazy:
            stack.pop()
        base = stack[-1] if stack else 0
        rel = max(ind - base, 0)
        if not prev and rel >= 4:
            out += [' ' * (2 * len(stack)) + '```', ' ' * (2 * len(stack)) + line[base + 4:]]
            code = True
            continue
        m = MARKER.match(body)
        if m and rel < 4:
            gap = len(m.group(2)) if m.group(2) else 1
            out.append(' ' * (2 * len(stack)) + (m.group(1).replace('+', '-').replace(')', '.')) + ' ' + body[m.end():])
            stack.append(ind + len(m.group(1)) + (gap if gap <= 4 else 1))
        else:
            out.append(' ' * (2 * len(stack)) + body)
            if body.startswith('```'):
                fence = body[:len(body) - len(body.lstrip('`'))]
        prev = body
    if code:
        out.append(' ' * (2 * len(stack)) + '```')
    return '\n'.join(out)


def deflists(text):
    lines, out, i, fence = text.split('\n'), [], 0, False
    while i < len(lines):
        line = lines[i]
        if line.lstrip().startswith('```'):
            fence = not fence
        step = 2 if i + 2 < len(lines) and not lines[i + 1].strip() else 1
        pad = ' ' * (len(line) - len(line.lstrip(' ')))
        term = line.strip()
        if (not fence and term and not MARKER.match(term) and not term.startswith((':', '#', '|', '>', '```'))
                and i + step < len(lines) and lines[i + step].startswith(pad + ':   ')):
            out += [f'{pad}-   **{term}**', '']
            i += step
            definition, inner, block = pad + ':   ', pad + '    ', []
            while i < len(lines):
                if not lines[i].strip():
                    k = i
                    while k < len(lines) and not lines[k].strip():
                        k += 1
                    if k >= len(lines) or not lines[k].startswith((definition, inner)):
                        break
                    block.append('')
                elif lines[i].startswith((definition, inner)):
                    block.append(lines[i][len(inner):])
                else:
                    break
                i += 1
            out += [inner + part if part else '' for part in deflists('\n'.join(block)).split('\n')] + ['']
            continue
        out.append(line)
        i += 1
    return '\n'.join(out)


def split_title(text):
    lines = text.split('\n')
    k = next(k for k, line in enumerate(lines) if line.startswith('# '))
    head = lines[k][2:]
    found = ATTRS.search(head)
    ident = next((p[1:] for p in found.group(1).split() if p.startswith('#')), None) if found else None
    return ATTRS.sub('', head).strip(), ident, '\n'.join(lines[:k] + lines[k + 1:])


class ManualPage(notes.Page):
    def __init__(self, source, output, anchors, titles, sources):
        super().__init__('', source, {}, output)
        self.source, self.anchors, self.titles, self.sources = source, anchors, titles, sources
        self.unresolved = []

    def relative(self, target):
        return posixpath.relpath(target, posixpath.dirname(self.output))

    def target(self, address):
        if re.match(r'[a-zA-Z][a-zA-Z0-9+.-]*:', address):
            return None
        path, _, frag = address.partition('#')
        if frag and frag in self.anchors:
            file = self.anchors[frag]
            return ('' if file == self.output else self.relative(file)) + f'#{frag}'
        if path and resolve(self.source, path) in self.sources and not frag:
            return self.relative(self.sources[resolve(self.source, path)])
        self.unresolved.append(address)
        return False

    def bare(self, match):
        frag = match.group(1)
        if frag in self.titles and frag in self.anchors:
            return f'[{self.titles[frag]}](#{frag})'
        return '`' + (frag[4:] if frag.startswith('opt-') else frag) + '`'

    def inline(self, text, kept=None):
        text = ROLE.sub(lambda m: '`' + m.group(1) + '`', CLASSED.sub(lambda m: '`' + m.group(1) + '`', text))
        text = BARE.sub(self.bare, text)
        text = SPAN.sub(lambda m: f'{m.group(2)}{m.group(1)}', text)
        out = super().inline(text, kept)
        return re.sub('([^]*)', lambda m: f'<span id="{attr(m.group(1))}"></span>', out)

    def heading(self, match):
        text = ATTRS.sub('', match.group(2)).strip()
        ident = next((p[1:] for p in ATTRS.search(match.group(2)).group(1).split() if p.startswith('#')), None)
        level = min(len(match.group(1)), 5)
        sid = ident if ident and ident not in self.ids else self.anchor(notes.plain(text))
        self.ids.add(sid)
        self.heads.append((level, sid, text))
        return f'<h{level} id="{attr(sid)}">{self.inline(text)}</h{level}>'

    def admonition(self, spec, body):
        parts = spec.split()
        kind = next((p[1:] for p in parts if p.startswith('.')), 'note')
        ident = next((p[1:] for p in parts if p.startswith('#')), None)
        where = f' id="{attr(ident)}"' if ident else ''
        label = 'Source comment' if kind == 'comment' else kind.capitalize()
        return f'<div class="note"{where}><p><strong>{esc(label)}</strong></p>{self.blocks(body)}</div>'

    def blocks(self, lines, tight=False):
        out, chunk, i, n = [], [], 0, len(lines)

        def flush():
            if chunk:
                out.append(notes.Page.blocks(self, list(chunk), tight))
                chunk.clear()
        while i < n:
            line = lines[i]
            if line.startswith('```'):
                chunk.append(line)
                i += 1
                while i < n and not lines[i].startswith('```'):
                    chunk.append(lines[i])
                    i += 1
                if i < n:
                    chunk.append(lines[i])
            elif (m := FENCE.match(line)) and m.group(m.lastindex or 1) is not None:
                flush()
                depth, body, i = 1, [], i + 1
                while i < n:
                    f = FENCE.match(lines[i])
                    depth += (1 if f.lastindex else -1) if f else 0
                    if depth == 0:
                        break
                    body.append(lines[i])
                    i += 1
                out.append(self.admonition(m.group(1) or '.' + m.group(2), body))
            elif (m := notes.HEAD.match(line)) and ATTRS.search(m.group(2)):
                flush()
                out.append(self.heading(m))
            else:
                chunk.append(line)
            i += 1
        flush()
        return '\n'.join(part for part in out if part)


def outline(nav, modules):
    entries, tree = [], []

    def walk(items, parent, into):
        for item in items:
            if item == '@MODULE_CHAPTERS@':
                for ident, source in modules:
                    entries.append((f'manual/services/{ident}.html', source))
                    into.append((entries[-1][0], None, []))
            elif 'file' in item:
                name = parent if item['id'] == 'index' else item['id']
                entries.append((f'manual/{name}.html', MANUAL + item['file']))
                into.append((entries[-1][0], None, []))
            else:
                group = []
                into.append((None, item['label'], group))
                walk(item['children'], item['id'], group)
    walk(nav['items'], None, tree)
    return entries, tree


def build(archive):
    files = read_archive(archive)
    nav = json.loads(files[MANUAL + 'nav.json'])
    entries, tree = outline(nav, module_chapters(files))
    release = INCLUDE.search(files[RELEASE_NOTES].decode('utf-8')).group(2).split()
    appendix = [('manual/options.html', MANUAL + 'nixos-options.md'), ('manual/release-notes/index.html', RELEASE_NOTES)]
    appendix += [(f'manual/release-notes/{name.split(".")[0]}.html', MANUAL + 'release-notes/' + name) for name in release]
    entries += appendix
    sources = {source: out for out, source in entries}

    pages, anchors, titles = {}, {}, {}
    for out, source in entries:
        raw = files[source].decode('utf-8')
        if source == RELEASE_NOTES:
            listing = '\n'.join(f'-   [{split_title(files[MANUAL + "release-notes/" + name].decode("utf-8"))[0]}]({name})'
                                for name in release)
            raw = INCLUDE.sub(lambda m: listing, raw)
        else:
            raw = expand(source, raw, files)
        title, ident, body = split_title(uncomment(raw))
        pages[out] = (source, title, ident, body)
        scan = CODE.sub('', raw)
        for found in ANY_ID.findall(scan) + [m.group(2) for m in SPAN.finditer(scan)]:
            anchors.setdefault(found, out)
        for head, found in HEAD_ID.findall(scan):
            titles.setdefault(found, notes.plain(ATTRS.sub('', head)))
        if ident:
            titles.setdefault(ident, title)

    rendered, unresolved = {}, []
    for out, (source, title, ident, body) in pages.items():
        page = ManualPage(source, out, anchors, titles, sources)
        html_body = page.blocks(relist(deflists(body)).split('\n'))
        rendered[out] = (page, html_body)
        unresolved += [f'{out}: {address}' for address in page.unresolved
                       if (address.startswith('#') or '.md' in address) and not GENERATED_IDS.match(address.partition('#')[2])]
    if unresolved:
        raise ValueError('Broken local links:\n' + '\n'.join(unresolved))

    order = [out for out, _ in entries]
    result = {}
    for k, out in enumerate(order):
        page, body = rendered[out]
        source, title, ident, _ = pages[out]
        before = order[k - 1] if k else None
        after = order[k + 1] if k + 1 < len(order) else None

        def go(target, label, style=''):
            return f'<a{style} href="{attr(posixpath.relpath(target, posixpath.dirname(out)))}">{label}</a>'
        h2 = [(sid, text) for level, sid, text in page.heads if level == 2]
        toc = '<ul class="toc">' + ''.join(f'<li><a href="#{attr(sid)}">{page.inline(t)}</a></li>' for sid, t in h2) + '</ul>' if h2 else ''
        bar = (go('../index.html', 'Library', ' class="site"') + go('index.html', 'NixOS')
               + go('manual/index.html', 'Manual') + '<span class="grow"></span>')
        bar += (go(before, '← previous') if before else '') + (go(after, 'next →') if after else '')
        pager = ('<nav class="pager">' + (go(before, f'← {esc(pages[before][1])}') if before else '<span></span>')
                 + (go(after, f'{esc(pages[after][1])} →') if after else '<span></span>') + '</nav>')
        h1 = f'<h1 id="{attr(ident)}">' if ident else '<h1>'
        text = document(title, bar, f'{h1}{page.inline(title)}</h1>\n{toc}\n{body}\n{pager}', credit(out), css=NOTE_CSS)
        result[f'{SHELF}/{out}'] = text.encode('utf-8')

    def contents(nodes):
        items = []
        for out, label, children in nodes:
            if out:
                items.append(f'<li><a href="{attr(posixpath.relpath(out, "manual"))}">{esc(pages[out][1])}</a></li>')
            else:
                items.append(f'<li>{esc(label)}{contents(children)}</li>')
        return '<ul>' + ''.join(items) + '</ul>'
    index_bar = '<a class="site" href="../../index.html">Library</a><a href="../index.html">NixOS</a><span class="grow"></span>'
    listing = contents(tree) + '<h2 id="appendices">Appendices</h2>' + contents([(out, None, []) for out, _ in appendix[:2]])
    lede = (f'<p class="lede">The complete NixOS manual from nixpkgs revision <code>{REVISION[:9]}</code>, the revision this '
            f'configuration builds: {len(order)} pages, including every module chapter and the release notes.</p>')
    result[f'{SHELF}/manual/index.html'] = document(
        TITLE, index_bar, f'<h1>{TITLE}</h1>\n{lede}\n<nav class="contents">{listing}</nav>', credit('manual/index.html'),
        css=NOTE_CSS).encode('utf-8')
    licence = files['COPYING'].decode('utf-8').strip()
    result[f'{SHELF}/manual/license.html'] = document(
        'NixOS Manual licence', index_bar, f'<h1>MIT License</h1>\n<pre><code>{esc(licence)}</code></pre>',
        credit('manual/license.html'), css=NOTE_CSS).encode('utf-8')
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path, nargs='?', default=LIBRARY / 'mirror' / RECORD / REVISION)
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
