#!/usr/bin/env python3
"""Library content floor gate (Decision 0024): no page, listing, figure or assembly source may get shorter or disappear."""

from __future__ import annotations

import argparse
from collections import Counter
import html
import json
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
FLOOR_REL = "library/content-floor.json"
MOVES_REL = "library/content-moves.json"
SKIP = ("library/mirror/",)
DATA = {FLOOR_REL, MOVES_REL}
WORDED = {".html", ".md", ".txt", ".s", ".S", ".asm"}
UNITS = {"words", "bytes"}
TABLES = ("pages", "figures", "sized")
WORD_SHELF_MAX = 32 << 20
NOTES = "library/notes-src/topics"
CHROME_CAP = 150
KEPT_CAP = 20
CHROME = {"title": None, "footer": None, "header": {"bar"}, "nav": {"pager", "related", "contents"}, "ul": {"toc"}}
RAW = {"script", "style", "textarea", "title", "xmp", "plaintext", "iframe", "noembed", "noframes", "noscript"}
FOREIGN = {"svg", "math"}
POINTS = {"foreignobject", "desc", "title", "mi", "mo", "mn", "ms", "mtext", "annotation-xml"}
BREAKOUT = set("b big blockquote body br center code dd div dl dt em embed h1 h2 h3 h4 h5 h6 head hr i img li listing "
               "menu meta nobr ol p pre ruby s small span strong strike sub sup table tt u ul var".split())
MEDIA = {"img", "image", "video", "audio", "object", "embed", "iframe", "source", "track"}
CHARSET = re.compile(r"(?i)charset\s*=\s*[\"']?([^\s;\"']*)")
WHITE = "\t\n\f\r "
TAGNAME = re.compile(r"<(/?)([A-Za-z][^\t\n\f\r />]*)")
COMMENT_END = re.compile(r"--!?>")


class Page:
    def __init__(self) -> None:
        self.tokens: list[str] = []
        self.chrome: list[str] = []
        self.figure = 0
        self.hrefs: list[str] = []
        self.ambiguous: list[str] = []


def tag_end(text: str, i: int) -> tuple[int, dict[str, str], bool]:
    n, found, state, name, value, quote = len(text), {}, "before", "", "", ""
    while i < n:
        c = text[i]
        if state == "before":
            if c in WHITE:
                pass
            elif c == "/" and text.startswith("/>", i):
                return i + 2, found, True
            elif c == ">":
                return i + 1, found, False
            elif c != "/":
                state, name = "name", c
        elif state == "name":
            if c in WHITE or c in "/>":
                found.setdefault(name.lower(), "")
                state = "after"
                continue
            if c == "=":
                state = "value"
            else:
                name += c
        elif state == "after":
            if c in WHITE:
                pass
            elif c == "=":
                state = "value"
            else:
                state = "before"
                continue
        elif state == "value":
            if c in WHITE:
                pass
            elif c in "\"'":
                state, quote, value = "quoted", c, ""
            elif c == ">":
                found.setdefault(name.lower(), "")
                return i + 1, found, False
            else:
                state, value = "bare", c
        elif state == "quoted":
            if c == quote:
                found.setdefault(name.lower(), value)
                state = "before"
            else:
                value += c
        elif c in WHITE or c == ">":
            found.setdefault(name.lower(), value)
            state = "before"
            continue
        else:
            value += c
        i += 1
    return n, found, False


def scan(text: str) -> Page:
    page, n, i = Page(), len(text), 0
    stack: list[str] = []
    span: list[int] = []
    region: list[Any] = []

    def say(chunk: str) -> None:
        found = html.unescape(chunk).split()
        page.tokens.extend(found)
        if region:
            region[2].extend(found)
        if span:
            span[1] += len(chunk.encode())

    def odd(why: str, at: int) -> None:
        page.ambiguous.append(f"{why} at character {at}")

    def close_svg(at: int) -> None:
        if span:
            page.figure += max(0, len(text[span[0]:at].encode()) - span[1])
            span.clear()

    while i < n:
        j = text.find("<", i)
        if j < 0:
            say(text[i:])
            break
        say(text[i:j])
        if text.startswith("<!--", j):
            if text.startswith(("<!-->", "<!--->"), j):
                i = j + (5 if text.startswith("<!-->", j) else 6)
            else:
                m = COMMENT_END.search(text, j + 4)
                i = m.end() if m else n
            continue
        if stack and text.startswith("<![CDATA[", j):
            k = text.find("]]>", j + 9)
            say(text[j + 9:k if k >= 0 else n])
            i = k + 3 if k >= 0 else n
            continue
        m = TAGNAME.match(text, j)
        if not m:
            if text.startswith("</>", j):
                i = j + 3
            elif text.startswith(("<!", "<?"), j) or (text.startswith("</", j) and j + 2 < n):
                k = text.find(">", j)
                i = k + 1 if k >= 0 else n
            else:
                say("<")
                i = j + 1
            continue
        end, found, selfclosing = tag_end(text, m.end())
        name, closing = m.group(2).lower(), bool(m.group(1))
        if end >= n and not text.endswith(">"):
            odd("unfinished tag", j)
        if closing:
            if stack:
                if stack[-1] != name:
                    odd(f"</{name}> does not close <{stack[-1]}> inside SVG or MathML", j)
                if name in stack:
                    del stack[len(stack) - 1 - stack[::-1].index(name):]
                if not stack:
                    close_svg(end)
            if region and name == region[0]:
                region[1] -= 1
                if region[1] == 0:
                    page.chrome.extend(region[2])
                    region.clear()
            i = end
            continue
        if name == "a" and found.get("href"):
            page.hrefs.append(found["href"])
        if region and name == region[0]:
            region[1] += 1
        elif not region and name in CHROME and (CHROME[name] is None or set(found.get("class", "").split()) & CHROME[name]):
            region[:] = [name, 1, []]
        if stack:
            if stack[-1] in POINTS:
                odd(f"<{name}> inside <{stack[-1]}> is parsed as HTML", j)
            elif name in BREAKOUT or name == "font":
                odd(f"<{name}> breaks out of SVG or MathML", j)
            if not selfclosing:
                stack.append(name)
            i = end
            continue
        if name in FOREIGN:
            if name == "svg":
                span[:] = [j, 0]
            if selfclosing:
                close_svg(end)
            else:
                stack.append(name)
            i = end
            continue
        declared = [found["charset"]] if "charset" in found else CHARSET.findall(found.get("content", ""))
        if name == "meta" and any(c.strip().lower() not in ("utf-8", "utf8") for c in declared):
            odd("pages must be UTF-8", j)
        if name in MEDIA:
            page.figure += len(text[j:end].encode())
        if name in RAW and end < n:
            close = re.compile(rf"(?i)</{name}(?=[\t\n\f\r />])").search(text, end) if name != "plaintext" else None
            stop = close.start() if close else n
            after = tag_end(text, stop + 2 + len(name))[0] if close else n
            if name == "script":
                page.figure += len(text[j:after].encode())
            elif name != "style":
                say(text[end:stop])
            if region and region[0] == name:
                page.chrome.extend(region[2])
                region.clear()
            i = after
            continue
        i = end
    if stack:
        odd(f"<{stack[0]}> is never closed", n)
    close_svg(n)
    return page


class FloorError(ValueError):
    pass


def tracked(root: Path) -> list[str]:
    out = subprocess.run(["git", "-C", str(root), "ls-files", "-s", "-z", "library"], capture_output=True, check=True).stdout
    found = []
    for line in filter(None, out.decode().split("\0")):
        meta, rel = line.split("\t", 1)
        if not measured(rel):
            continue
        if meta.startswith(("160000", "120000")):
            raise FloorError(f"{rel}: library files must be regular files, not links or submodules")
        found.append(rel)
    return sorted(set(found))


def measured(rel: str) -> bool:
    return rel not in DATA and not rel.startswith(SKIP) and "__pycache__" not in rel.split("/")


def shelf_of(path: str) -> str:
    parts = path.split("/")
    return parts[1] if len(parts) > 2 else "(top)"


def is_builder(path: str) -> bool:
    parts = path.split("/")
    if len(parts) == 5 and parts[1:3] == ["notes-src", "topics"] and parts[4] == "topic.json":
        return True
    return path.endswith((".py", ".lock")) and (len(parts) == 2 or (len(parts) == 3 and parts[1].endswith("-src")))


def words(text: str, suffix: str) -> int:
    return len(scan(text).tokens) if suffix == ".html" else len(text.split())


def measure(root: Path, units: dict[str, str] | None = None) -> dict[str, Any]:
    sizes = {}
    for rel in tracked(root):
        path = root / rel
        if path.is_symlink():
            raise FloorError(f"{rel}: library files must be regular files, not links")
        if path.is_dir():
            raise FloorError(f"{rel}: submodules are not allowed in the library")
        try:
            sizes[rel] = os.lstat(path).st_size
        except OSError:
            continue
    return tally(sizes, lambda rels: {rel: (root / rel).read_bytes() for rel in rels}, units)


def measure_rev(root: Path, rev: str, units: dict[str, str] | None = None) -> dict[str, Any]:
    out = subprocess.run(["git", "-C", str(root), "ls-tree", "-r", "-l", "-z", rev, "--", "library"],
                         capture_output=True, check=True).stdout.decode()
    sizes, blobs = {}, {}
    for line in filter(None, out.split("\0")):
        meta, rel = line.split("\t", 1)
        _, kind, sha, size = meta.split()
        if kind == "blob" and measured(rel):
            if meta.startswith("120000"):
                raise FloorError(f"{rev}:{rel}: library files must be regular files, not links")
            sizes[rel], blobs[rel] = int(size), sha

    def read(rels: list[str]) -> dict[str, bytes]:
        feed = "".join(blobs[r] + "\n" for r in rels).encode()
        data = subprocess.run(["git", "-C", str(root), "cat-file", "--batch"], input=feed, capture_output=True, check=True).stdout
        found, at = {}, 0
        for rel in rels:
            head_end = data.index(b"\n", at)
            length = int(data[at:head_end].split()[2])
            found[rel] = data[head_end + 1:head_end + 1 + length]
            at = head_end + 2 + length
        return found

    return tally(sizes, read, units)


def tally(sizes: dict[str, int], read: Any, units: dict[str, str] | None) -> dict[str, Any]:
    units = units or {}
    shelves: dict[str, dict[str, Any]] = {}
    for rel, size in sorted(sizes.items()):
        shelf = shelves.setdefault(shelf_of(rel), {"files": 0, "bytes": 0, "pages": {}, "figures": {}, "sized": {}})
        shelf["files"] += 1
        shelf["bytes"] += size
        if Path(rel).suffix in WORDED:
            shelf["pages"][rel] = size
        elif not is_builder(rel):
            shelf["sized"][rel] = size
    for name, shelf in shelves.items():
        shelf["unit"] = units.get(name) or ("words" if sum(shelf["pages"].values()) <= WORD_SHELF_MAX else "bytes")
        if shelf["unit"] == "bytes":
            shelf["pages"], shelf["figures"], shelf["sized"] = {}, {}, {}
            shelf["total"] = shelf["bytes"]
            continue
        counted = {}
        for rel, raw in read(list(shelf["pages"])).items():
            text = raw.decode("utf-8", "replace")
            counted[rel] = words(text, Path(rel).suffix)
            figure = scan(text).figure if rel.endswith(".html") else 0
            if figure:
                shelf["figures"][rel] = figure
        shelf["pages"] = dict(sorted(counted.items()))
        shelf["total"] = sum(counted.values())
    return shelves


def links(page: Path) -> set[Path]:
    hrefs = scan(page.read_text(errors="replace")).hrefs
    return {Path(os.path.normpath(page.parent / h.split("#")[0].split("?")[0])) for h in hrefs
            if h.split("#")[0].split("?")[0] and not re.match(r"[a-zA-Z][\w+.-]*:", h)}


def connections(root: Path) -> list[str]:
    library = root / "library"
    portal = library / "index.html"
    shelves = sorted({*library.glob("*/index.html"), *(d / "index.html" for d in library.glob("*-reference") if d.is_dir()),
                      *([library / "electronics" / "00-contents.html"] if (library / "electronics").is_dir() else [])} - {portal})
    errors = [f"{p.relative_to(library).as_posix()}: missing" for p in shelves if not p.exists()]
    shelves = [p for p in shelves if p.exists() and not p.parent.name.endswith("-src") and p.parent.name != "mirror"]
    if not portal.exists():
        return errors + (["index.html: the library portal is missing"] if shelves else [])
    listed = links(portal)
    errors += [f"index.html: link to missing {p.relative_to(library).as_posix() if p.is_relative_to(library) else p}"
               for p in sorted(listed) if not p.exists()]
    errors += [f"index.html: no link to {p.relative_to(library).as_posix()}" for p in shelves if p not in listed]
    notes = {json.loads(t.read_text())["dir_name"] for t in (root / NOTES).glob("*/topic.json")}
    for shelf in shelves:
        found = links(shelf)
        rel = shelf.relative_to(library).as_posix()
        if portal not in found:
            errors.append(f"{rel}: no link back to the library index")
        if shelf.parent.name not in notes:
            continue
        missing = [s.relative_to(library).as_posix() for s in shelves if s != shelf and s not in found]
        if missing:
            errors.append(f"{rel}: library directory misses {', '.join(missing)}")
        for page in sorted(shelf.parent.glob("*.html")):
            if 'id="full-references"' not in page.read_text(errors="replace"):
                errors.append(f"{page.relative_to(library).as_posix()}: no Full references section")
    return errors


def check_floor(floor: Any, label: str) -> dict[str, Any]:
    if not isinstance(floor, dict) or not isinstance(floor.get("shelves"), dict) or not floor["shelves"]:
        raise FloorError(f"{label}: not a floor with shelves")
    for name, entry in floor["shelves"].items():
        if not isinstance(entry, dict) or entry.get("unit") not in UNITS:
            raise FloorError(f"{label}: shelf {name} has no valid unit")
        for key in ("files", "bytes", "total"):
            if not isinstance(entry.get(key), int) or entry[key] < 0:
                raise FloorError(f"{label}: shelf {name} {key} is not a count")
        for key in TABLES:
            table = entry.setdefault(key, {})
            if not isinstance(table, dict) or not all(isinstance(v, int) and v >= 0 for v in table.values()):
                raise FloorError(f"{label}: shelf {name} {key} is not a table of counts")
    return floor


def parse_moves(text: str, label: str) -> list[dict[str, Any]]:
    data = json.loads(text)
    moves = data.get("moves") if isinstance(data, dict) else None
    if not isinstance(moves, list):
        raise FloorError(f"{label}: needs a moves list")
    for move in moves:
        ok = isinstance(move, dict) and isinstance(move.get("why"), str) and move["why"].strip()
        for key in ("from", "to"):
            ok = ok and isinstance(move.get(key), list) and move[key] and all(isinstance(p, str) and p for p in move[key])
        ok = ok and all(p.startswith("library/") and ".." not in p.split("/") for p in (*move["from"], *move["to"]))
        if not ok or set(move["from"]) == set(move["to"]):
            raise FloorError(f"{label}: every move needs non-empty from and to path lists that differ, and a why")
    return moves


def git_show(root: Path, rev: str, rel: str) -> bytes | None:
    run = subprocess.run(["git", "-C", str(root), "show", f"{rev}:{rel}"], capture_output=True)
    return run.stdout if run.returncode == 0 else None


def active_moves(root: Path, base: str) -> list[dict[str, Any]]:
    path = root / MOVES_REL
    if not path.exists():
        return []
    moves = parse_moves(path.read_bytes().decode("utf-8"), MOVES_REL)
    old = git_show(root, base, MOVES_REL)
    settled = {json.dumps(m, sort_keys=True) for m in parse_moves(old.decode("utf-8"), f"{base}:{MOVES_REL}")} if old else set()
    return [m for m in moves if json.dumps(m, sort_keys=True) not in settled]


def groups(moves: list[dict[str, Any]]) -> list[set[str]]:
    merged: list[set[str]] = []
    for move in moves:
        group = set(move["from"]) | set(move["to"])
        for other in [g for g in merged if g & group]:
            group |= other
            merged.remove(other)
        merged.append(group)
    return merged


def table(floor: dict[str, Any] | None, key: str) -> dict[str, int]:
    if not floor:
        return {}
    return {p: n for shelf in floor["shelves"].values() for p, n in shelf.get(key, {}).items()}


def shelf_dir(name: str) -> str:
    return f"library/{name}/"


def group_sums(source: dict[str, Any] | None, group: set[str]) -> tuple[int, int, int, int]:
    pages, figures, sized = (table(source, k) for k in TABLES)
    shelves = (source or {}).get("shelves", {})
    whole = [shelves[p.split("/")[1]] for p in group if p.endswith("/") and p.count("/") == 2 and p.split("/")[1] in shelves]
    whole = [e for e in whole if e["unit"] == "bytes"]
    return (sum(pages.get(p, 0) for p in group), sum(figures.get(p, 0) + sized.get(p, 0) for p in group),
            sum(e["files"] for e in whole), sum(e["total"] for e in whole))


def normal(floor: dict[str, Any]) -> dict[str, Any]:
    return {name: (e["unit"], e["files"], e["total"]) if e["unit"] == "bytes" else (e["unit"], *(e.get(k, {}) for k in TABLES))
            for name, e in floor["shelves"].items()}


def reference(base: dict[str, Any] | None, floor: dict[str, Any] | None) -> dict[str, Any]:
    shelves: dict[str, Any] = {}
    for source in (base, floor):
        for name, entry in (source or {}).get("shelves", {}).items():
            cur = shelves.setdefault(name, {"unit": entry["unit"], "files": 0, "bytes": 0, "total": 0, **{k: {} for k in TABLES}})
            if cur["unit"] != entry["unit"]:
                raise FloorError(f"{name}: floor unit changed from {cur['unit']} to {entry['unit']}")
            for key in ("files", "bytes", "total"):
                cur[key] = max(cur[key], entry[key])
            for key in TABLES:
                for page, count in entry.get(key, {}).items():
                    cur[key][page] = max(count, cur[key].get(page, 0))
    return {"shelves": shelves}


def compare(ref: dict[str, Any], now: dict[str, Any], sets: list[set[str]], group_ref: dict[str, Any] | None,
            allow: list[int] | None = None) -> list[str]:
    allow = allow or [0] * len(sets)
    errors = []
    grouped = set().union(*sets) if sets else set()
    for name, old in ref["shelves"].items():
        new = now.get(name)
        if old["unit"] == "bytes":
            if shelf_dir(name) in grouped:
                continue
            if new is None:
                errors.append(f"{name}: shelf removed")
            elif new["files"] < old["files"] or new["total"] < old["total"]:
                errors.append(f"{name}: shorter, {old['files']} files {old['total']} bytes -> {new['files']} files {new['total']} bytes")
            continue
        for key, unit in (("pages", "words"), ("figures", "figure bytes"), ("sized", "bytes")):
            for page, count in old.get(key, {}).items():
                if page in grouped:
                    continue
                got = (new or {}).get(key, {}).get(page)
                if got is None:
                    errors.append(f"{page}: {'figures removed' if key == 'figures' else 'removed'}")
                elif got < count:
                    errors.append(f"{page}: shorter, {count} -> {got} {unit}")
    for group, slack in zip(sets, allow):
        before, after = group_sums(group_ref, group), group_sums({"shelves": now}, group)
        before = (before[0] - slack, *before[1:])
        for label, b, a in zip(("words", "bytes", "files of whole shelves", "bytes of whole shelves"), before, after):
            if a < b:
                errors.append(f"moved group {sorted(group)}: shorter, {b} -> {a} {label}")
    return errors


def lowered(base: dict[str, Any], floor: dict[str, Any], sets: list[set[str]], allow: list[int] | None = None) -> list[str]:
    allow = allow or [0] * len(sets)
    errors = []
    grouped = set().union(*sets) if sets else set()
    mine = reference(None, floor)["shelves"]
    for name, entry in base["shelves"].items():
        have = mine.get(name)
        if entry["unit"] == "bytes":
            if shelf_dir(name) in grouped:
                continue
            if have is None or have["files"] < entry["files"] or have["total"] < entry["total"]:
                errors.append(f"{FLOOR_REL}: byte shelf {name} lowered or dropped")
            continue
        for key in TABLES:
            for page, count in entry.get(key, {}).items():
                if page not in grouped and (have or {}).get(key, {}).get(page, 0) < count:
                    errors.append(f"{FLOOR_REL}: {page} {key} lowered {count} -> {(have or {}).get(key, {}).get(page, 0)}")
    for group, slack in zip(sets, allow):
        b, m = group_sums(base, group), group_sums(floor, group)
        b = (b[0] - slack, *b[1:])
        if any(x < y for x, y in zip(m, b)):
            errors.append(f"{FLOOR_REL}: moved group {sorted(group)} lowered {b} -> {m}")
    return errors


def raised(ref: dict[str, Any], now: dict[str, Any], grouped: set[str]) -> dict[str, Any]:
    shelves = {}
    for name in sorted(set(ref["shelves"]) | set(now)):
        old, new = ref["shelves"].get(name), now.get(name)
        unit = (old or new)["unit"]
        if unit == "bytes" and shelf_dir(name) in grouped:
            if new is not None:
                shelves[name] = {"unit": unit, **{k: new[k] for k in ("files", "bytes", "total")}, **{k: {} for k in TABLES}}
            continue
        if unit == "bytes":
            shelves[name] = {"unit": unit, **{k: max((old or {}).get(k, 0), (new or {}).get(k, 0)) for k in ("files", "bytes", "total")},
                             **{k: {} for k in TABLES}}
            continue
        entry = {"unit": unit, **{k: (new or {}).get(k, 0) for k in ("files", "bytes", "total")}}
        for key in TABLES:
            current = (new or {}).get(key, {})
            keep = {p: max(n, current.get(p, 0)) for p, n in (old or {}).get(key, {}).items() if p not in grouped}
            keep.update({p: n for p, n in current.items() if p not in keep})
            entry[key] = dict(sorted(keep.items()))
        if any(entry[k] for k in TABLES):
            shelves[name] = entry
    return {"version": 3, "rule": "Decision 0024", "shelves": shelves}


def allowance(root: Path, base: str, group: set[str], floor: dict[str, Any]) -> int:
    before, after, removed, kept, cap, pages = Counter(), Counter(), Counter(), Counter(), 0, 0
    for rel in group:
        entry = floor["shelves"].get(shelf_of(rel), {})
        if not rel.endswith(".html"):
            continue
        floored = measured(rel) and entry.get("unit") == "words" and rel in entry.get("pages", {})
        old = git_show(root, base, rel)
        new = (root / rel).read_bytes() if (root / rel).is_file() else None
        if old == new:
            continue
        page = scan(old.decode("utf-8", "replace")) if old is not None else None
        now = scan(new.decode("utf-8", "replace")) if new is not None else None
        if page and floored:
            before.update(page.tokens)
            if now is None and floored:
                removed.update(page.chrome)
                cap += min(CHROME_CAP, entry["pages"][rel])
                pages += 1
            elif now is not None and floored:
                kept.update(Counter(page.chrome) - Counter(now.chrome))
        if now:
            after.update(now.tokens)
    gone = before - after
    credit = gone & removed
    rest = sum(((gone - credit) & kept).values())
    return min(cap, sum(credit.values()) + min(KEPT_CAP * pages, rest))


def ambiguous(root: Path, now: dict[str, Any]) -> list[str]:
    errors = []
    for entry in now.values():
        for rel in entry["pages"] if entry["unit"] == "words" else ():
            if rel.endswith(".html"):
                raw = (root / rel).read_bytes()
                try:
                    text = raw.decode("utf-8")
                except UnicodeDecodeError:
                    errors.append(f"{rel}: pages must be valid UTF-8")
                    continue
                if raw.startswith((b"\xff\xfe", b"\xfe\xff", b"\xef\xbb\xbf")):
                    errors.append(f"{rel}: pages must not start with a byte-order mark")
                if any(c.lower() not in ("utf-8", "utf8") for c in CHARSET.findall(text[:1024])):
                    errors.append(f"{rel}: a charset other than UTF-8 is declared in the first 1024 bytes")
                errors += [f"{rel}: {why}" for why in scan(text).ambiguous]
    return errors


def run(args: argparse.Namespace) -> list[str]:
    ref_ok = subprocess.run(["git", "-C", str(args.root), "rev-parse", "--verify", "--quiet", f"{args.base}^{{commit}}"], capture_output=True)
    if ref_ok.returncode:
        return [f"base {args.base} does not resolve; the floor cannot be checked against it"]
    raw = git_show(args.root, args.base, FLOOR_REL)
    base = check_floor(json.loads(raw), f"{args.base}:{FLOOR_REL}") if raw is not None else None
    floor_path = args.root / FLOOR_REL
    if not floor_path.exists():
        if base is not None or not args.init:
            return [f"{FLOOR_REL} is missing; restore it, never regenerate it"]
        floor = None
    else:
        floor = check_floor(json.loads(floor_path.read_bytes().decode("utf-8")), FLOOR_REL)
    sets = groups(active_moves(args.root, args.base))
    grouped = set().union(*sets) if sets else set()
    if base is None:
        base = raised({"shelves": {}}, measure_rev(args.root, args.base), set())
    units = {n: e["unit"] for n, e in base["shelves"].items()}
    now = measure(args.root, units)
    for name, entry in list((floor or {}).get("shelves", {}).items()):
        if name in now and now[name]["unit"] != entry["unit"]:
            if name in base["shelves"]:
                raise FloorError(f"{FLOOR_REL}: shelf {name} is recorded as {entry['unit']} but must be {now[name]['unit']}")
            del floor["shelves"][name]
    ref = reference(base, floor)
    allow = [allowance(args.root, args.base, group, base) for group in sets]
    errors = lowered(base, floor, sets, allow) if floor else []
    errors += compare(ref, now, sets, base, allow) + connections(args.root) + ambiguous(args.root, now)
    expected = raised(ref, now, grouped)
    if floor is not None and not args.raise_floor and normal(expected) != normal(floor):
        changed = sorted(n for n in set(normal(expected)) | set(normal(floor)) if normal(expected).get(n) != normal(floor).get(n))
        errors.append(f"library changed but {FLOOR_REL} was not raised; run --raise-floor in the same commit ({', '.join(changed[:6])})")
    if not errors and (args.raise_floor or floor is None):
        floor_path.write_text(json.dumps(expected, indent=1) + "\n")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--base", default="main", help="revision whose floor may never be lowered; must resolve")
    parser.add_argument("--raise-floor", action="store_true", help="record growth; never lowers a floor")
    parser.add_argument("--init", action="store_true", help="write the first floor when the base has none")
    args = parser.parse_args(argv)
    try:
        errors = run(args)
    except (FloorError, ValueError, UnicodeDecodeError) as exc:
        errors = [str(exc)]
    if errors:
        for line in errors:
            print(f"library-floor: {line}", file=sys.stderr)
        print(f"library-floor: ok=False violations={len(errors)} (Decision 0024)")
        return 1
    print("library-floor: ok=True")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
