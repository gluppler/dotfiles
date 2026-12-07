#!/usr/bin/env python3
"""Library content floor gate: no shelf, page or assembly source may get shorter or disappear."""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
FLOOR = ROOT / "library" / "content-floor.json"
SKIP = ("library/mirror/", "library/content-floor.json")
WORDED = {".html", ".md", ".txt", ".s", ".S", ".asm"}
WORD_SHELF_MAX = 32 << 20
PAGE_SLACK = 0.98
TAG = re.compile(r"<[^>]+>")
SCRIPT = re.compile(r"(?is)<(script|style)\b.*?</\1>")
HREF = re.compile(r'href="([^"#?]+)')
NOTES = "library/notes-src/topics"


def tracked(root: Path) -> list[str]:
    out = subprocess.run(["git", "-C", str(root), "ls-files", "-z", "library"], capture_output=True, check=True).stdout
    return sorted(p for p in out.decode().split("\0") if p and not p.startswith(SKIP) and "__pycache__" not in p)


def shelf_of(path: str) -> str:
    parts = path.split("/")
    return parts[1] if len(parts) > 2 else "(top)"


def words(data: bytes, suffix: str) -> int:
    text = data.decode("utf-8", "replace")
    if suffix == ".html":
        text = html.unescape(TAG.sub(" ", SCRIPT.sub(" ", text)))
    return len(text.split())


def measure(root: Path) -> dict[str, Any]:
    shelves: dict[str, dict[str, Any]] = {}
    for rel in tracked(root):
        path = root / rel
        try:
            size = os.lstat(path).st_size
        except OSError:
            continue
        shelf = shelves.setdefault(shelf_of(rel), {"files": 0, "bytes": 0, "pages": {}})
        shelf["files"] += 1
        shelf["bytes"] += size
        if Path(rel).suffix in WORDED:
            shelf["pages"][rel] = size
    for shelf in shelves.values():
        if sum(shelf["pages"].values()) > WORD_SHELF_MAX:
            shelf["pages"] = {}
            shelf["words"] = None
            continue
        counted = {rel: words((root / rel).read_bytes(), Path(rel).suffix) for rel in shelf["pages"]}
        shelf["pages"] = counted
        shelf["words"] = sum(counted.values())
    return shelves


def links(page: Path) -> set[Path]:
    text = page.read_text(errors="replace")
    return {Path(os.path.normpath(page.parent / h)) for h in HREF.findall(text) if not re.match(r"[a-zA-Z][\w+.-]*:", h)}


def connections(root: Path) -> list[str]:
    library = root / "library"
    portal = library / "index.html"
    if not portal.exists():
        return []
    shelves = sorted(p for p in links(portal) if p != portal and p.exists())
    notes = {json.loads(t.read_text())["dir_name"] for t in (root / NOTES).glob("*/topic.json")}
    errors = []
    for shelf in shelves:
        found = links(shelf)
        rel = shelf.relative_to(library).as_posix()
        if portal not in found:
            errors.append(f"{rel}: no link back to the library index")
        if shelf.parent.name in notes:
            missing = [s.relative_to(library).as_posix() for s in shelves if s != shelf and s not in found]
            if missing:
                errors.append(f"{rel}: library directory misses {', '.join(missing)}")
            if 'id="full-references"' not in shelf.read_text(errors="replace"):
                errors.append(f"{rel}: no Full references section linking the imported references")
    return errors


def compare(floor: dict[str, Any], now: dict[str, Any]) -> list[str]:
    errors = []
    for name, old in floor.get("shelves", {}).items():
        new = now.get(name)
        if new is None:
            errors.append(f"{name}: shelf removed")
            continue
        if new["files"] < old["files"]:
            errors.append(f"{name}: {old['files'] - new['files']} files removed ({old['files']} -> {new['files']})")
        if old.get("words") is not None and (new.get("words") or 0) < old["words"]:
            errors.append(f"{name}: shorter, {old['words']} -> {new.get('words') or 0} words")
        if old.get("words") is None and new["bytes"] < old["bytes"]:
            errors.append(f"{name}: shorter, {old['bytes']} -> {new['bytes']} bytes")
        for page, count in old.get("pages", {}).items():
            got = new.get("pages", {}).get(page)
            if got is None:
                errors.append(f"{page}: page or source removed")
            elif got < count * PAGE_SLACK:
                errors.append(f"{page}: shorter, {count} -> {got} words")
    return errors


def raise_floor(floor: dict[str, Any], now: dict[str, Any]) -> dict[str, Any]:
    shelves = dict(floor.get("shelves", {}))
    for name, new in now.items():
        old = shelves.get(name, {"files": 0, "bytes": 0, "words": 0, "pages": {}})
        pages = dict(old.get("pages", {}))
        for page, count in new.get("pages", {}).items():
            pages[page] = max(count, pages.get(page, 0))
        words_now = new.get("words")
        shelves[name] = {
            "files": max(new["files"], old["files"]),
            "bytes": max(new["bytes"], old["bytes"]),
            "words": None if words_now is None else max(words_now, old.get("words") or 0),
            "pages": dict(sorted(pages.items())),
        }
    return {"version": 1, "rule": "Decision 0024", "shelves": dict(sorted(shelves.items()))}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--raise-floor", action="store_true", help="record growth; never lowers a floor")
    args = parser.parse_args(argv)
    floor_path = args.root / "library" / "content-floor.json"
    floor = json.loads(floor_path.read_text()) if floor_path.exists() else {}
    now = measure(args.root)
    errors = compare(floor, now) + connections(args.root)
    if errors:
        for line in errors:
            print(f"library-floor: {line}", file=sys.stderr)
        print(f"library-floor: ok=False violations={len(errors)} (Decision 0024)")
        return 1
    if args.raise_floor or not floor:
        floor_path.write_text(json.dumps(raise_floor(floor, now), indent=1) + "\n")
    print(f"library-floor: ok=True shelves={len(now)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
