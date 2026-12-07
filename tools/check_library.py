#!/usr/bin/env python3
"""Library content floor gate (Decision 0024): no shelf, page, listing, figure or assembly source may get shorter or disappear."""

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
UNITS = {"words", "bytes"}
WORD_SHELF_MAX = 32 << 20
TAG = re.compile(r"<[^>]+>")
SCRIPT = re.compile(r"(?is)<(script|style)\b.*?</\1>")
HREF = re.compile(r'href="([^"#?]+)')
NOTES = "library/notes-src/topics"


class FloorError(ValueError):
    pass


def tracked(root: Path) -> list[str]:
    out = subprocess.run(["git", "-C", str(root), "ls-files", "-z", "library"], capture_output=True, check=True).stdout
    return sorted(p for p in out.decode().split("\0") if p and not p.startswith(SKIP) and "__pycache__" not in p)


def shelf_of(path: str) -> str:
    parts = path.split("/")
    return parts[1] if len(parts) > 2 else "(top)"


def is_builder(path: str) -> bool:
    parts = path.split("/")
    return path.endswith(".lock") or (len(parts) == 3 and path.endswith(".py"))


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
        shelf = shelves.setdefault(shelf_of(rel), {"files": 0, "bytes": 0, "pages": {}, "sized": {}})
        shelf["files"] += 1
        shelf["bytes"] += size
        if Path(rel).suffix in WORDED:
            shelf["pages"][rel] = size
        elif not is_builder(rel):
            shelf["sized"][rel] = size
    for name, shelf in shelves.items():
        unit = units.get(name) or ("words" if sum(shelf["pages"].values()) <= WORD_SHELF_MAX else "bytes")
        shelf["unit"] = unit
        if unit == "bytes":
            shelf["pages"], shelf["sized"] = {}, {}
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


def check_floor(floor: Any, label: str) -> dict[str, Any]:
    if not isinstance(floor, dict) or not isinstance(floor.get("shelves"), dict) or not floor["shelves"]:
        raise FloorError(f"{label}: not a floor with shelves")
    for name, entry in floor["shelves"].items():
        if not isinstance(entry, dict) or entry.get("unit") not in UNITS:
            raise FloorError(f"{label}: shelf {name} has no valid unit")
        for key in ("files", "bytes", "total"):
            if not isinstance(entry.get(key), int) or entry[key] < 0:
                raise FloorError(f"{label}: shelf {name} {key} is not a count")
        for key in ("pages", "sized"):
            table = entry.setdefault(key, {})
            if not isinstance(table, dict) or not all(isinstance(v, int) and v >= 0 for v in table.values()):
                raise FloorError(f"{label}: shelf {name} {key} is not a table of counts")
    return floor


def load_moves(root: Path) -> list[dict[str, Any]]:
    path = root / MOVES_REL
    if not path.exists():
        return []
    data = json.loads(path.read_text())
    moves = data.get("moves") if isinstance(data, dict) else None
    if not isinstance(moves, list):
        raise FloorError(f"{MOVES_REL}: needs a moves list")
    for move in moves:
        ok = isinstance(move, dict) and isinstance(move.get("why"), str) and move["why"].strip()
        for key in ("from", "to"):
            ok = ok and isinstance(move.get(key), list) and move[key] and all(isinstance(p, str) and p for p in move[key])
        if not ok or set(move["from"]) == set(move["to"]):
            raise FloorError(f"{MOVES_REL}: every move needs non-empty from and to path lists that differ, and a why")
    return moves


def groups(moves: list[dict[str, Any]]) -> list[set[str]]:
    merged: list[set[str]] = []
    for move in moves:
        group = set(move["from"]) | set(move["to"])
        for other in [g for g in merged if g & group]:
            group |= other
            merged.remove(other)
        merged.append(group)
    return merged


def flat(floor: dict[str, Any], key: str) -> dict[str, int]:
    return {p: n for shelf in floor.get("shelves", {}).values() for p, n in shelf.get(key, {}).items()}


def compare(floor: dict[str, Any], now: dict[str, Any], moves: list[dict[str, Any]] = (),
            full: dict[str, Any] | None = None) -> list[str]:
    full = full or floor
    errors = []
    sets = groups(list(moves))
    grouped = set().union(*sets) if sets else set()
    known = set(flat(full, "pages")) | set(flat(full, "sized"))
    for move in moves:
        unknown = [p for p in move["from"] if p not in known]
        if unknown:
            errors.append(f"move from {unknown}: not in the floor")
    for name, old in floor.get("shelves", {}).items():
        new = now.get(name)
        if new is None:
            errors.append(f"{name}: shelf removed")
            continue
        moved_out = sum(1 for p in grouped if shelf_of(p) == name and p not in new.get("pages", {}) and p not in new.get("sized", {})
                        and (p in old.get("pages", {}) or p in old.get("sized", {})))
        if new["files"] < old["files"] - moved_out:
            errors.append(f"{name}: {old['files'] - new['files']} files removed ({old['files']} -> {new['files']})")
        if old["unit"] == "bytes" and new["total"] < old["total"]:
            errors.append(f"{name}: shorter, {old['total']} -> {new['total']} bytes")
        for key, unit in (("pages", "words"), ("sized", "bytes")):
            for page, count in old.get(key, {}).items():
                if page in grouped:
                    continue
                got = new.get(key, {}).get(page)
                if got is None:
                    errors.append(f"{page}: removed")
                elif got < count:
                    errors.append(f"{page}: shorter, {count} -> {got} {unit}")
    now_pages = {p: n for s in now.values() for p, n in s.get("pages", {}).items()}
    now_sized = {p: n for s in now.values() for p, n in s.get("sized", {}).items()}
    floor_pages, floor_sized = flat(full, "pages"), flat(full, "sized")
    for group in sets:
        for label, before_t, after_t in (("words", floor_pages, now_pages), ("bytes", floor_sized, now_sized)):
            before = sum(before_t.get(p, 0) for p in group)
            after = sum(after_t.get(p, 0) for p in group)
            if after < before:
                errors.append(f"moved group {sorted(group)}: shorter, {before} -> {after} {label}")
    return errors


def merge(*floors: dict[str, Any], gone: set[str] = frozenset()) -> dict[str, Any]:
    shelves: dict[str, Any] = {}
    for floor in floors:
        for name, entry in floor.get("shelves", {}).items():
            cur = shelves.setdefault(name, {"unit": entry["unit"], "files": 0, "bytes": 0, "total": 0, "pages": {}, "sized": {}})
            if cur["unit"] != entry["unit"]:
                raise FloorError(f"{name}: floor unit changed from {cur['unit']} to {entry['unit']}")
            for key in ("files", "bytes", "total"):
                cur[key] = max(cur[key], entry[key])
            for key in ("pages", "sized"):
                for page, count in entry.get(key, {}).items():
                    if page not in gone:
                        cur[key][page] = max(count, cur[key].get(page, 0))
    for entry in shelves.values():
        entry["pages"] = dict(sorted(entry["pages"].items()))
        entry["sized"] = dict(sorted(entry["sized"].items()))
    return {"version": 2, "rule": "Decision 0024", "shelves": dict(sorted(shelves.items()))}


def lowered(base: dict[str, Any], floor: dict[str, Any], gone: set[str]) -> list[str]:
    errors = []
    for name, entry in base["shelves"].items():
        mine = floor["shelves"].get(name)
        if mine is None:
            errors.append(f"{FLOOR_REL}: shelf {name} dropped from the floor")
            continue
        for key in ("files", "bytes", "total"):
            allowed = sum(1 for p in gone if shelf_of(p) == name) if key == "files" else 0
            if mine[key] < entry[key] - allowed:
                errors.append(f"{FLOOR_REL}: {name} {key} lowered {entry[key]} -> {mine[key]}")
        for key in ("pages", "sized"):
            for page, count in entry.get(key, {}).items():
                if page not in gone and mine[key].get(page, 0) < count:
                    errors.append(f"{FLOOR_REL}: {page} lowered {count} -> {mine[key].get(page, 0)}")
    return errors


def base_floor(root: Path, base: str) -> tuple[bool, Any]:
    ref = subprocess.run(["git", "-C", str(root), "rev-parse", "--verify", "--quiet", f"{base}^{{commit}}"], capture_output=True)
    if ref.returncode:
        return False, None
    run = subprocess.run(["git", "-C", str(root), "show", f"{base}:{FLOOR_REL}"], capture_output=True)
    return True, (json.loads(run.stdout) if run.returncode == 0 else None)


def run(args: argparse.Namespace) -> list[str]:
    floor_path = args.root / FLOOR_REL
    resolved, base = base_floor(args.root, args.base)
    if not resolved:
        return [f"base {args.base} does not resolve; the floor cannot be checked against it"]
    if base is not None:
        check_floor(base, f"{args.base}:{FLOOR_REL}")
    if not floor_path.exists():
        if base is not None or not args.init:
            return [f"{FLOOR_REL} is missing; restore it, never regenerate it"]
        floor = None
    else:
        floor = check_floor(json.loads(floor_path.read_text()), FLOOR_REL)
    moves = load_moves(args.root)
    units = {n: e["unit"] for f in (base, floor) if f for n, e in f["shelves"].items()}
    now = measure(args.root, units)
    present = {p for s in now.values() for p in (*s["pages"], *s["sized"])}
    gone = {p for move in moves for p in move["from"] if p not in present}
    full = merge(*(f for f in (base, floor) if f))
    errors = lowered(base, floor, gone) if base and floor else []
    errors += compare(merge(full, gone=gone), now, moves, full) + connections(args.root)
    if not errors and (args.raise_floor or floor is None):
        floor_path.write_text(json.dumps(merge(full, {"shelves": now}, gone=gone), indent=1) + "\n")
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
    except (FloorError, json.JSONDecodeError) as exc:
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
