#!/usr/bin/env python3
"""Generate static Go reference pages from the pinned Go distribution."""
import argparse
import collections
import concurrent.futures
import html
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

VERSION = 'go1.27.4'
LIBRARY = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LIBRARY))
from reference_layout import CSS, document
OUT = LIBRARY / 'go-reference'
esc = html.escape
EXAMPLE = re.compile(r'^func Example(?:[A-Z_][\w]*)?\s*\(', re.M)
MANUALS = {'go_spec.html': ('spec.html', 'The Go Programming Language Specification'),
           'go_mem.html': ('memory.html', 'The Go Memory Model'),
           'asm.html': ('assembler.html', 'A Quick Guide to Go’s Assembler')}


def page(path, title, body):
    root = '../' * path.count('/')
    bar = (f'<a class="site" href="{root}index.html">Go reference</a>'
           f'<a href="{root}../index.html">Library</a><span class="grow"></span>')
    footer = f'The Go Authors · {VERSION[2:]} · <a href="{root}LICENSE.txt">License</a>'
    return document(esc(title), bar, f'<h1>{esc(title)}</h1>\n{body}', footer,
                    stylesheet=f'{root}style.css',
                    csp="default-src 'none'; style-src 'self' file:; img-src 'self' file:; "
                        "base-uri 'none'; form-action 'none'")


def listing(links):
    return '<ul class="toc">' + ''.join(f'<li><a href="{esc(path)}">{esc(label)}</a></li>'
                                        for path, label in links) + '</ul>'


def api_body(text):
    """Keep the exact go doc text and give public declarations link targets."""
    symbols = []
    seen = set()
    lines = []
    for line in text.splitlines():
        match = re.match(r'^(?:type|const|var|func) (\w+)', line)
        method = re.match(r'^func \(\w+ \*?(\w+)(?:\[.*?\])?\) (\w+)\(', line)
        symbol = '.'.join(method.groups()) if method else match[1] if match else ''
        if symbol and symbol not in seen:
            seen.add(symbol)
            symbols.append(('#'+symbol, symbol))
            lines.append(f'<span id="{symbol}">{esc(line)}</span>')
        else:
            lines.append(esc(line))
    toc = '<details><summary>Declarations</summary>' + listing(symbols) + '</details>' if symbols else ''
    return toc + '<pre>' + '\n'.join(lines) + '</pre>'


def manual_html(text, packages, tools):
    text = re.sub(r'<!--.*?-->|<style>.*?</style>', '', text, flags=re.S)
    # The Go website anchors grammar productions as part of its own renderer.
    for name in ('ConstSpec', 'MethodName'):
        text = re.sub(rf'(?m)^({name})(\s+=)', rf'<span id="{name}">\1</span>\2', text, count=1)
    known = {'/ref/spec': 'spec.html', '/ref/mem': 'memory.html', '/doc/asm': 'assembler.html', '/ref/mod': 'modules.html'}
    for pkg in packages:
        known['/pkg/' + pkg] = f'pkg/{pkg}/index.html'
    for tool in tools:
        known['/pkg/' + tool] = f'{tool}.html'
    def relink(match):
        address, label = match.groups()
        path, separator, fragment = address.partition('#')
        if not path:
            return match[0]
        if path.rstrip('/') in known:
            return f'<a href="{known[path.rstrip("/")]}{separator}{fragment}">{label}</a>'
        url = 'https://go.dev' + address if address.startswith('/') else address
        return f'{label} <small>({esc(html.unescape(url))})</small>'
    text = re.sub(r'<a href="([^"]+)"[^>]*>(.*?)</a>', relink, text, flags=re.S)
    headings = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', text, flags=re.S)
    contents = listing([('#'+sid, html.unescape(re.sub(r'<[^>]+>', '', heading))) for sid, heading in headings])
    return contents + text


def build(go, env):
    def run(*args, target=None):
        settings = env
        if target:
            gos, arch, cgo = target
            settings = dict(env, GOOS=gos, GOARCH=arch, CGO_ENABLED=str(cgo))
        return subprocess.check_output([go, *args], env=settings, cwd=LIBRARY, text=True)

    if run('env', 'GOVERSION').strip() != VERSION:
        raise ValueError(f'This reference requires {VERSION}')
    root = Path(run('env', 'GOROOT').strip())
    license_file = next(p for p in (root/'LICENSE', root.parent/'LICENSE') if p.is_file())
    pages = {'LICENSE.txt': license_file.read_text(), 'style.css': CSS +
             '\npre { white-space: pre-wrap; overflow-wrap: anywhere; }\nsummary { cursor: pointer; } img { max-width: 100%; height: auto; background: white; }\n'}
    # A single go doc invocation covers platforms selecting the same sources.
    # Group again by rendered text, since many internal differences leave the API identical.
    targets = [(row['GOOS'], row['GOARCH'], cgo) for row in json.loads(run('tool','dist','list','-json'))
               for cgo in range(1 + int(row['CgoSupported']))]
    targets.sort(key=lambda t: (t != ('linux','amd64',1), t))
    sources = collections.defaultdict(lambda: collections.defaultdict(list))

    def selected(target):
        return run('list','-f','{{.ImportPath}}|{{join .GoFiles ","}}|{{join .CgoFiles ","}}','std',target=target)

    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        for target, selection in zip(targets, pool.map(selected, targets)):
            for row in selection.splitlines():
                pkg, files = row.split('|', 1)
                if not set(pkg.split('/')) & {'internal','vendor','cmd'}:
                    sources[pkg][files].append(target)
        sources['builtin']['builtin.go'] = targets
        jobs = [(pkg, group) for pkg, groups in sorted(sources.items()) for group in groups.values()]
        variants = collections.defaultdict(lambda: collections.defaultdict(list))

        def read_doc(job):
            pkg, group = job
            return run('doc', '-all', pkg, target=group[0])

        for (pkg, group), doc in zip(jobs, pool.map(read_doc, jobs)):
            variants[pkg][doc].extend(group)

    for pkg, docs in variants.items():
        folder = f'pkg/{pkg}'
        examples = []
        for file in sorted((root/'src'/pkg).glob('*_test.go')):
            code = file.read_text()
            if EXAMPLE.search(code):
                path = file.stem + '.html'
                pages[folder+'/'+path] = page(folder+'/'+path, pkg+' · '+file.name,
                        '<p><a href="index.html">Package documentation</a></p><pre>'+esc(code)+'</pre>')
                examples.append((path, file.name))
        choices = []
        by_path = {}
        for i, (doc, group) in enumerate(docs.items()):
            default = group[0]
            path = 'index.html' if i == 0 else f'{default[0]}-{default[1]}-cgo{default[2]}.html'
            # Collapse cgo=on/off when the documentation matches both.
            by_platform = collections.defaultdict(set)
            for gos, arch, cgo in sorted(group):
                by_platform[f'{gos}/{arch}'].add(cgo)
            platforms = ', '.join(name + (f' (cgo={next(iter(flags))})' if len(flags)==1 else '')
                                  for name, flags in by_platform.items())
            choices.append((path, platforms))
            by_path[path] = doc
        nav = '<details><summary>Documentation by build target</summary>'+listing(choices)+'</details>'
        if examples:
            nav += '<h2>Examples</h2>'+listing(examples)
        for path, doc in by_path.items():
            pages[folder+'/'+path] = page(folder+'/'+path,pkg,nav+api_body(doc))

    tools = []
    # Public command docs plus instruction glossaries linked by the assembler manual.
    for command in [p.name for p in sorted((root/'src/cmd').iterdir())]:
        if command in {'internal','vendor','tools','api'} or not (root/'src/cmd'/command).is_dir():
            continue
        tools.append('cmd/'+command)
    tools.extend('cmd/internal/obj/'+arch for arch in ('arm64','ppc64','riscv'))
    for tool in tools:
        path = tool+'.html'
        doc = run('doc','-all',tool,target=('linux','amd64',1))
        pages[path] = page(path,tool,api_body(doc))
    for file,(path,title) in MANUALS.items():
        pages[path] = page(path,title,manual_html((root/'doc'/file).read_text(),variants,tools))
    pages['godebug.html'] = page('godebug.html','Go, Backwards Compatibility, and GODEBUG',
                                  '<pre>'+esc((root/'doc/godebug.md').read_text())+'</pre>')
    website = Path(__file__).with_name('website')
    modules = (website/'modules.inc').read_text().replace('src="/doc/mvs/', 'src="mvs/')
    pages['modules.html'] = page('modules.html','Go Modules Reference', manual_html(modules, variants, tools))
    for svg in website.glob('*.svg'):
        pages['mvs/'+svg.name] = svg.read_text()
    manuals = [(path,title) for path,title in MANUALS.values()]
    manuals.extend([('modules.html','Go Modules Reference'), ('godebug.html','GODEBUG settings')])
    package_links = [(f'pkg/{p}/index.html',p) for p in sorted(variants)]
    body = (f'<p>Go {VERSION[2:]} · language, memory model, standard library and tools.</p>'
            +listing(manuals)+'<h2>Standard library</h2>'
            +f'<p>{len(variants)} public packages and built-in identifiers. Open a package to read its API, '
            'examples and platform variants. Linux/amd64 is shown first where available.</p>'
            +listing(package_links)+'<h2>Commands and tools</h2>'+listing([(p+'.html',p) for p in tools]))
    pages['index.html'] = page('index.html','Go reference',body)
    return pages


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    args = parser.parse_args()
    # Disregard user build flags, module overrides and host-target defaults.
    env = {k:v for k,v in os.environ.items() if not k.startswith(('GO','CGO','CC_FOR_','CXX_FOR_'))}
    env.update(GOENV='off',GOTOOLCHAIN='local',GOPROXY='off',GOWORK='off',GO111MODULE='off',GOTELEMETRY='off')
    with tempfile.TemporaryDirectory() as temp:
        env['GOCACHE'] = temp
        pages = build('go',env)
    expected = {OUT/path for path in pages}
    stale = sorted(p for p in OUT.rglob('*') if p.is_file() and p not in expected)
    if stale:
        raise SystemExit('Unexpected output files: '+', '.join(str(p) for p in stale))
    changed = []
    for path, text in pages.items():
        dest = OUT/path
        if not dest.is_file() or dest.read_text() != text:
            changed.append(path)
            if not args.check:
                dest.parent.mkdir(parents=True,exist_ok=True)
                dest.write_text(text)
    print(f'{len(pages)} files; {len(changed)} differ')
    if args.check and changed:
        raise SystemExit('\n'.join(changed))


if __name__ == '__main__':
    main()
