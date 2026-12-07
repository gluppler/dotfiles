#!/usr/bin/env python3
"""Library content floor gate (Decision 0024): no shelf, page or assembly source may get shorter or disappear."""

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
FLOOR_REL = "library/content-floor.json"
MOVES_REL = "library/content-moves.json"
SKIP = ("library/mirror/", FLOOR_REL, MOVES_REL)
WORDED = {".html", ".md", ".txt", ".s", ".S", ".asm"}
WORD_SHELF_MAX = 32 << 20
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


def measure(root: Path, units: dict[str, str] | None = None) -> dict[str, Any]:
    units = units or {}
    shelves: dict[str, dict[str, Any]] = {}
    for rel in tracked(root):
        try:
            size = os.lstat(root / rel).st_size
        except OSError:
            continue
        shelf = shelves.setdefault(shelf_of(rel), {"files": 0, "bytes": 0, "pages": {}})
        shelf["files"] += 1
        shelf["bytes"] += size
        if Path(rel).suffix in WORDED:
            shelf["pages"][rel] = size
    for name, shelf in shelves.items():
        unit = units.get(name) or ("words" if sum(shelf["pages"].values()) <= WORD_SHELF_MAX else "bytes")
        shelf["unit"] = unit
        if unit == "bytes":
            shelf["pages"] = {}
            shelf["total"] = shelf["bytes"]
            continue
        shelf["pages"] = {rel: words((root / rel).read_bytes(), Path(rel).suffix) for rel in shelf["pages"]}
        shelf["total"] = sum(shelf["pages"].values())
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
        if shelf.parent.name not in notes:
            continue
        missing = [s.relative_to(library).as_posix() for s in shelves if s != shelf and s not in found]
        if missing:
            errors.append(f"{rel}: library directory misses {', '.join(missing)}")
        for page in sorted(shelf.parent.glob("*.html")):
            if 'id="full-references"' not in page.read_text(errors="replace"):
                errors.append(f"{page.relative_to(library).as_posix()}: no Full references section")
    return errors


def load_moves(root: Path) -> list[dict[str, Any]]:
    path = root / MOVES_REL
    if not path.exists():
        return []
    moves = json.loads(path.read_text()).get("moves", [])
    for move in moves:
        if not move.get("from") or not move.get("to") or not str(move.get("why", "")).strip():
            raise ValueError(f"{MOVES_REL}: every move needs from, to and why")
    return moves


def compare(floor: dict[str, Any], now: dict[str, Any], moves: list[dict[str, Any]] = ()) -> list[str]:
    errors = []
    grouped = {page for move in moves for page in (*move["from"], *move["to"])}
    pages_now = {page: count for shelf in now.values() for page, count in shelf.get("pages", {}).items()}
    pages_floor = {page: count for shelf in floor.get("shelves", {}).values() for page, count in shelf.get("pages", {}).items()}
    for name, old in floor.get("shelves", {}).items():
        new = now.get(name)
        if new is None:
            errors.append(f"{name}: shelf removed")
            continue
        if new["files"] < old["files"]:
            errors.append(f"{name}: {old['files'] - new['files']} files removed ({old['files']} -> {new['files']})")
        if new["unit"] == old["unit"] and new["total"] < old["total"]:
            errors.append(f"{name}: shorter, {old['total']} -> {new['total']} {old['unit']}")
        for page, count in old.get("pages", {}).items():
            if page in grouped:
                continue
            got = new.get("pages", {}).get(page)
            if got is None:
                errors.append(f"{page}: page or source removed")
            elif got < count:
                errors.append(f"{page}: shorter, {count} -> {got} words")
    for move in moves:
        group = set(move["from"]) | set(move["to"])
        before = sum(pages_floor.get(p, 0) for p in group)
        after = sum(pages_now.get(p, 0) for p in group)
        if after < before:
            errors.append(f"move {sorted(move['from'])} -> {sorted(move['to'])}: shorter, {before} -> {after} words")
    return errors


def merge(*floors: dict[str, Any], gone: set[str] = frozenset()) -> dict[str, Any]:
    shelves: dict[str, Any] = {}
    for floor in floors:
        for name, entry in floor.get("shelves", {}).items():
            cur = shelves.setdefault(name, {"unit": entry["unit"], "files": 0, "bytes": 0, "total": 0, "pages": {}})
            if cur["unit"] != entry["unit"]:
                raise ValueError(f"{name}: floor unit changed from {cur['unit']} to {entry['unit']}")
            for key in ("files", "bytes", "total"):
                cur[key] = max(cur[key], entry[key])
            for page, count in entry.get("pages", {}).items():
                if page not in gone:
                    cur["pages"][page] = max(count, cur["pages"].get(page, 0))
    for entry in shelves.values():
        entry["pages"] = dict(sorted(entry["pages"].items()))
    return {"version": 2, "rule": "Decision 0024", "shelves": dict(sorted(shelves.items()))}


def lowered(base: dict[str, Any], floor: dict[str, Any], gone: set[str]) -> list[str]:
    errors = []
    for name, entry in base.get("shelves", {}).items():
        mine = floor.get("shelves", {}).get(name)
        if mine is None:
            errors.append(f"{FLOOR_REL}: shelf {name} dropped from the floor")
            continue
        for key in ("files", "bytes", "total"):
            if mine.get(key, 0) < entry[key]:
                errors.append(f"{FLOOR_REL}: {name} {key} lowered {entry[key]} -> {mine.get(key, 0)}")
        for page, count in entry.get("pages", {}).items():
            if page not in gone and mine.get("pages", {}).get(page, 0) < count:
                errors.append(f"{FLOOR_REL}: {page} lowered {count} -> {mine.get('pages', {}).get(page, 0)}")
    return errors


def base_floor(root: Path, base: str) -> dict[str, Any] | None:
    run = subprocess.run(["git", "-C", str(root), "show", f"{base}:{FLOOR_REL}"], capture_output=True)
    return json.loads(run.stdout) if run.returncode == 0 else None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--base", default="main", help="revision whose floor may never be lowered")
    parser.add_argument("--raise-floor", action="store_true", help="record growth; never lowers a floor")
    parser.add_argument("--init", action="store_true", help="write the first floor when none exists anywhere")
    args = parser.parse_args(argv)
    floor_path = args.root / FLOOR_REL
    floor = json.loads(floor_path.read_text()) if floor_path.exists() else None
    base = base_floor(args.root, args.base)
    if floor is None and not (args.init and base is None):
        print(f"library-floor: ok=False {FLOOR_REL} is missing; restore it, never regenerate it (Decision 0024)")
        return 1
    moves = load_moves(args.root)
    units = {n: e["unit"] for f in (base or {}, floor or {}) for n, e in f.get("shelves", {}).items()}
    now = measure(args.root, units)
    gone = {p for move in moves for p in move["from"] if not any(p in s["pages"] for s in now.values())}
    errors = lowered(base, floor, gone) if base and floor else []
    effective = merge(*(f for f in (base, floor) if f), gone=gone)
    errors += compare(effective, now, moves) + connections(args.root)
    if errors:
        for line in errors:
            print(f"library-floor: {line}", file=sys.stderr)
        print(f"library-floor: ok=False violations={len(errors)} (Decision 0024)")
        return 1
    if args.raise_floor or floor is None:
        floor_path.write_text(json.dumps(merge(effective, {"shelves": now}, gone=gone), indent=1) + "\n")
    print(f"library-floor: ok=True shelves={len(now)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
