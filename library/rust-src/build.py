#!/usr/bin/env python3
"""Import or check the documentation component pinned as doc-rust-docs in sources.lock."""

import argparse
import hashlib
import html
import os
from pathlib import Path
import posixpath
import re
import sys
import tarfile
from urllib.parse import unquote, urlsplit

LIBRARY = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LIBRARY))
from reference_layout import CSS
OUTPUT = LIBRARY / "rust-reference"
LICENSES = {"COPYRIGHT", "LICENSE-APACHE", "LICENSE-MIT"}
CSP = """<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'self' file: 'unsafe-inline'; style-src 'self' file: 'unsafe-inline'; img-src 'self' file: data:; font-src 'self' file: data:; connect-src 'self' file:; frame-src 'self' file:; form-action 'self' file:; base-uri 'none'">"""

# Match external attributes in the pinned HTML without parsing and reserializing
# compiler-rendered examples, inline SVG, MathML or scripts.
EXTERNAL = re.compile(
    r"""(?P<space>\s)(?P<attribute>href|src)\s*=\s*(?P<value>"(?:https?:)?//[^"]+"|'(?:https?:)?//[^']+')""",
    re.I,
)
WEB_REDIRECT = re.compile(r'<meta http-equiv="refresh" content="[^"]*?url=https?://[^"]+"\s*/?>', re.I)
WEB_SCRIPT = re.compile(r'<script\b[^>]*?src="https?://[^"]+"[^>]*>\s*</script>', re.I)
TRAIT_SCRIPT = re.compile(r'<script\b[^>]*?\ssrc="([^"]*/trait\.impl/[^"]+\.js)"[^>]*>\s*</script>', re.I)


def local_article(url, member, names):
    parts = urlsplit(html.unescape(url))
    if parts.netloc.lower() != "doc.rust-lang.org":
        return None
    rel = unquote(parts.path).lstrip("/")
    for prefix in ("stable/", "1.95.0/"):
        if rel.startswith(prefix):
            rel = rel[len(prefix):]
            break
    if rel.endswith("/") or not rel:
        rel += "index.html"
    elif rel not in names and rel + "/index.html" in names:
        rel += "/index.html"
    if rel not in names:
        return None
    path = posixpath.relpath(rel, posixpath.dirname(member) or ".")
    if parts.query:
        path += "?" + parts.query
    if parts.fragment:
        path += "#" + parts.fragment
    return html.escape(path, quote=True)


def offline_page(data, member, names):
    page = data.decode()
    page = re.sub(r"<head>", "<head>" + CSP, page, count=1, flags=re.I)
    if WEB_REDIRECT.search(page):
        page = WEB_REDIRECT.sub("", page)
        page = page.replace("Redirecting to...", "External reference:")
    page = WEB_SCRIPT.sub("", page)
    page = TRAIT_SCRIPT.sub(
        lambda match: match[0] if posixpath.normpath(
            posixpath.join(posixpath.dirname(member), match[1])
        ) in names else "",
        page,
    )

    def offline_attribute(match):
        space, attribute, value = match["space"], match["attribute"].lower(), match["value"]
        url = value[1:-1]
        target = local_article(url, member, names)
        if url == "https://www.rust-lang.org/logos/rust-logo-32x32-blk.png":
            target = posixpath.relpath("favicon-32x32.png", posixpath.dirname(member) or ".")
        if target:
            return f'{space}{attribute}="{target}"'
        return f'{space}data-external-{attribute}={value}'

    page = EXTERNAL.sub(offline_attribute, page)
    if 'href="slice::sort_by_key"' in page and "std/primitive.slice.html" in names:
        slice_doc = posixpath.relpath("std/primitive.slice.html", posixpath.dirname(member) or ".")
        page = page.replace('href="slice::sort_by_key"', f'href="{slice_doc}#method.sort_by_key"')
    root = "../" * member.count("/")
    page = page.replace('class="light sidebar-visible"', 'class="light"')
    page = page.replace("sidebar = sidebar || 'visible';", "sidebar = sidebar || 'hidden';")
    bar = (f'<header class="bar"><a class="site" href="{root}index.html">Rust reference</a>'
           f'<a href="{root}../index.html">Library</a><span class="grow"></span></header>')
    page = re.sub(r"</head>", f'<link rel="stylesheet" href="{root}reference.css"/></head>', page, count=1,
                  flags=re.I)
    has_main = re.search(r"<main(?:>|\s)", page) is not None

    def body_start(match):
        body = match[0]
        if 'class="' in body:
            body = body.replace('class="', 'class="reference-reader ', 1)
        else:
            body = body[:-1] + ' class="reference-reader">'
        return body + bar + ("" if has_main else "<main>")

    page, body_count = re.subn(r"<body\b[^>]*>", body_start, page, count=1, flags=re.I)
    if body_count and not has_main:
        page = re.sub(r"</body>", "</main></body>", page, count=1, flags=re.I)
    return page.encode()


def component_path(file, root):
    if not file.isfile():
        return None
    prefix = root + "/"
    if file.name.startswith(prefix):
        path = file.name[len(prefix):]
        if path.startswith("/") or ".." in path.split("/"):
            raise ValueError(f"invalid documentation path: {path}")
        return path
    directory, basename = file.name.rsplit("/", 1)
    if directory == root.split("/")[0] and basename in LICENSES:
        return basename
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, help="path to the pinned rust-docs tar.xz")
    parser.add_argument("--check", action="store_true", help="compare all expected files and detect extras")
    args = parser.parse_args()
    lock = (LIBRARY / "sources.lock").read_text().splitlines()
    record, = [line.split("|") for line in lock if line.startswith("doc-rust-docs|")]
    name, root, digest, url = record
    archive = args.archive or LIBRARY / "mirror" / name / url.split("/")[-1]
    with archive.open("rb") as handle:
        actual_digest = hashlib.file_digest(handle, "sha256").hexdigest()
    if actual_digest != digest:
        sys.exit(f"SHA-256 mismatch for {archive}")

    with tarfile.open(archive, "r|xz") as tar:
        names = {path for member in tar if (path := component_path(member, root))}
    if "reference.css" in names or not {"index.html", "std/index.html", "reference/index.html", *LICENSES} <= names:
        sys.exit("archive missing expected Rust documentation or license files")
    stylesheet = "reference.css"
    style = CSS + Path(__file__).with_name(stylesheet).read_text()
    style_path = OUTPUT / stylesheet
    stale = []
    if not style_path.is_file() or style_path.read_text() != style:
        if args.check:
            stale.append(stylesheet)
        else:
            OUTPUT.mkdir(parents=True, exist_ok=True)
            style_path.write_text(style)
    names.add(stylesheet)
    with tarfile.open(archive, "r|xz") as tar:
        for member in tar:
            rel = component_path(member, root)
            if not rel:
                continue
            data = tar.extractfile(member).read()
            if rel.endswith(".html"):
                data = offline_page(data, rel, names)
            elif re.fullmatch(r"static\.files/storage-[\da-f]+\.js", rel):
                data = data.replace(b'getSettingValue("preferred-light-theme")||"light"',
                                    b'getSettingValue("preferred-light-theme")||"dark"')
            elif re.search(r"/book-[\da-f]+\.js$", rel):
                # mdBook probes the online Playground even before the reader clicks.
                data = data.replace(b"Array.from(document.querySelectorAll('.playground'))", b"[]")
            dest = OUTPUT / rel
            if dest.is_file() and dest.read_bytes() == data:
                continue
            if args.check:
                stale.append(rel)
            else:
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(data)
    # Leave unexpected files untouched for the owner to inspect.
    extra = sorted(str(path.relative_to(OUTPUT)) for path in OUTPUT.rglob("*")
                   if path.is_file() and path.relative_to(OUTPUT).as_posix() not in names)
    for path in (stale + extra)[:15]:
        print(path, file=sys.stderr)
    print(f"{sum(n.endswith('.html') for n in names):,} HTML pages, {len(names):,} files, "
          f"{len(stale)} differ, {len(extra)} extra")
    return bool(stale or extra)


if __name__ == "__main__":
    sys.exit(main())
