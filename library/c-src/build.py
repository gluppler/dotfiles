#!/usr/bin/env python3
"""Render the pinned English cppreference C and C++ articles for offline reading."""

import argparse
from collections import defaultdict
from hashlib import sha256
from html import escape, unescape
from pathlib import Path
import posixpath
import re
import tarfile
from urllib.parse import quote, unquote, urljoin, urlsplit

LIBRARY = Path(__file__).resolve().parents[1]
SHELVES = {"c": "C", "cpp": "C++"}
POS = "reference/en/"
LANG_PAGE = re.compile(r"reference/en/(c|cpp)(?:\.html|/(.+\.html))$")
DIV = re.compile(r"</?div\b[^>]*>", re.I)
NAV = re.compile(r'<div class="t-navbar"[^>]*>')
ATTR = re.compile(r' (?P<key>href|src)="(?P<url>[^"]*)"')
IDS = re.compile(r'\b(?:id|name)="([^"]+)"')
COMMENT = re.compile(r'<!--.*?-->', re.S)
TITLE = re.compile(r'<h1 id="firstHeading"[^>]*>(.*?)</h1>', re.S)
ORIGINAL = re.compile(r'<div class="printfooter">\s*Retrieved from ".*?href="([^"]+)"', re.S)
DECORATIVE = re.compile(r'<img alt="" src="[^"]*/Imbox_notice\.png"[^>]*>')


def without_navigation(body):
    # The archived dropdown repeats hundreds of wiki navigation entries per
    # article. Keep article tables and diagrams after its outermost </div>.
    for nav in reversed(list(NAV.finditer(body))):
        depth = 0
        for tag in DIV.finditer(body, nav.start()):
            depth += -1 if tag[0].startswith("</") else 1
            if depth == 0:
                body = body[:nav.start()] + body[tag.end():]
                break
        else:
            raise ValueError("Unclosed wiki navigation menu")
    return body


def output_path(name):
    m = LANG_PAGE.fullmatch(name)
    if not m:
        return None
    lang, suffix = m.groups()
    if suffix == "index.html":
        suffix = "topic-index.html"
    return f"{lang}-reference/{suffix or 'index.html'}"


def short_title(heading):
    return unescape(re.sub(r'<[^>]+>', '', heading)).strip()


def local_link(source, target):
    return quote(posixpath.relpath(target, posixpath.dirname(source)), safe='/()!$+,=~@')


def local_figure(asset, data):
    if not asset.endswith('.svg'):
        return data
    # The type-category diagram is also readable as a standalone SVG.
    def type_link(match):
        topic = output_path(POS + match[1] + '.html')
        return f'xlink:href="{local_link(asset, topic)}"'
    return re.sub(r'xlink:href="https://en\.cppreference\.com/w/([^"]+)"',
                  type_link, data.decode()).encode()


def html_page(title, source, content, footer):
    shelf = source.split('/')[0]
    lang = SHELVES[shelf.removesuffix('-reference')]
    def link(target, label):
        return f'<a href="{local_link(source, target)}">{label}</a>'
    nav = ' '.join([link('index.html', 'Library'), link(shelf + '/index.html', lang + ' reference'),
                    link(shelf + '/contents.html', 'All articles')])
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src 'self' file:; style-src 'self' file: 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<title>{escape(title)} · {lang} reference</title><link rel="stylesheet" href="{local_link(source, shelf + '/reference.css')}"></head>
<body id="top"><header><nav>{nav}</nav></header><main>
{content}
</main><footer>{footer}</footer></body></html>
'''


def read_archive(archive):
    articles, figures = {}, {}
    with tarfile.open(archive, 'r|xz') as stream:
        for member in stream:
            if not member.isfile():
                continue
            name = member.name
            dest = output_path(name)
            if dest:
                raw = stream.extractfile(member).read().decode()
                title = TITLE.search(raw)[1]
                start = raw.index('<div id="mw-content-text"')
                end = raw.index('<!-- /bodycontent -->', start)
                body = without_navigation(COMMENT.sub('', raw[start:end]))
                body = DECORATIVE.sub('', body)
                # Wikimedia edit links belong to the online editing interface.
                body = re.sub(r'<span class="editsection">.*?</span>', '', body, flags=re.S)
                original = ORIGINAL.search(raw)
                if not original:
                    raise ValueError(f"Missing upstream revision for {name}")
                articles[name] = (title, body, unescape(original[1]))
            elif name.startswith('reference/common/images/') and name.endswith(('.png', '.svg')):
                figures[name] = stream.extractfile(member).read()
    return articles, figures


def build(archive, check):
    record = next(s for s in (LIBRARY / 'sources.lock').read_text().splitlines()
                  if s.startswith('doc-cppreference|'))
    if sha256(archive.read_bytes()).hexdigest() != record.split('|')[2]:
        raise ValueError("Archive does not match doc-cppreference in sources.lock")
    articles, figures = read_archive(archive)
    anchors = {name: {'top', *map(unescape, IDS.findall(body))} for name, (_, body, _) in articles.items()}
    emitted, different = set(), []
    titles = defaultdict(list)

    def publish(rel, data):
        if rel in emitted:
            return
        emitted.add(rel)
        path = LIBRARY / rel
        if isinstance(data, str):
            data = data.encode()
        if path.is_file() and path.read_bytes() == data:
            return
        if check:
            different.append(rel)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)

    for name, (title, body, original) in articles.items():
        dest = output_path(name)
        shelf = dest.split('/')[0]
        citations = {}
        def rewrite(match):
            kind = match['key']
            url = unescape(match['url'])
            parts = urlsplit(url)
            target = (posixpath.normpath(posixpath.join(posixpath.dirname(name), unquote(parts.path)))
                      if parts.path else name)
            if parts.netloc in ('en.cppreference.com', 'www.cppreference.com') and parts.path.startswith('/w/'):
                target = POS + unquote(parts.path[3:]).removesuffix('.html') + '.html'
            elif parts.scheme or parts.netloc:
                target = None
            if target in articles:
                fragment = unquote(parts.fragment)
                # Some links in the snapshot name sections from a different revision.
                frag = '#' + quote(fragment) if fragment and fragment in anchors[target] else ''
                new_url = local_link(dest, output_path(target)) + frag
            elif target in figures:
                asset = shelf + '/images/' + posixpath.basename(target)
                publish(asset, local_figure(asset, figures[target]))
                new_url = local_link(dest, asset)
            elif kind == 'src':
                raise ValueError(f'Unknown embedded resource: {name}: {url}')
            elif target in (POS + 'index.html', POS + 'Main_Page.html'):
                new_url = local_link(dest, 'index.html')
            else:
                online = urljoin('https://en.cppreference.com/w/' + name.removeprefix(POS), url)
                citations.setdefault(online, len(citations) + 1)
                new_url = f'#source-{citations[online]}'
            return f' {kind}="{escape(new_url, quote=True)}"'

        # Match URL attributes only inside real start tags (example code is escaped).
        body = re.sub(r'<(?:a|area|img)\b[^>]*>', lambda m: ATTR.sub(rewrite, m[0]), body)
        if citations:
            items = ''.join(f'<li id="source-{i}"><code>{escape(u)}</code></li>' for u, i in citations.items())
            body += f'\n<section><h2>External sources</h2><ol>{items}</ol></section>'
        footer = (f'Adapted from cppreference.com contributors · February 2025 · CC BY-SA 3.0. '
                  f'<a href="{local_link(dest, shelf + "/NOTICE.txt")}">Attribution and license</a>'
                  f'<br>Source revision: <code>{escape(original)}</code>')
        # Remove trailing indentation added by MediaWiki outside meaningful lines.
        content = '\n'.join(line.rstrip() for line in body.split('\n')).strip()
        publish(dest, html_page(short_title(title), dest, f'<h1>{title}</h1>\n{content}', footer))
        titles[shelf].append((short_title(title), dest))

    for shelf, entries in titles.items():
        dest = shelf + '/contents.html'
        body = ''.join(f'<li><a href="{local_link(dest, target)}">{escape(title)}</a></li>\n'
                       for title, target in sorted(entries, key=lambda item: (item[0].casefold(), item[1])))
        publish(dest, html_page('All articles', dest, f'<h1>All articles</h1><p>{len(entries):,} articles. '
                                f'Use your browser’s Find command to look up a title.</p><ul>{body}</ul>',
                                '<a href="NOTICE.txt">Attribution and license</a>'))
        for common in ('reference.css', 'NOTICE.txt'):
            publish(shelf + '/' + common, Path(__file__).with_name(common).read_bytes())
        # Report unexpected output without deleting or claiming unrelated files.
        stale = sorted(str(p.relative_to(LIBRARY)) for p in (LIBRARY / shelf).rglob('*')
                       if p.is_file() and str(p.relative_to(LIBRARY)) not in emitted)
        different.extend(stale)
        print(f'{shelf}: {len(entries):,} articles')
    if different:
        print('Stale or different files:', *different[:20], sep='\n')
        return 1
    return 0


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path, nargs='?', default=LIBRARY / 'mirror' / 'doc-cppreference' /
                        'html-book-20250209.tar.xz')
    parser.add_argument('--check', action='store_true', help='compare the rendered files without writing')
    args = parser.parse_args()
    raise SystemExit(build(args.archive, args.check))
