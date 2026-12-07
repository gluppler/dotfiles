#!/usr/bin/env python3
"""Library content floor gate (Decision 0024): no page, listing, figure or assembly source may get shorter or disappear."""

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
TABLES = ("pages", "figures", "sized")
WORD_SHELF_MAX = 32 << 20
TAG = re.compile(r"<[^>]+>")
SCRIPT = re.compile(r"(?is)<(script|style)\b.*?</\1>")
FIGURE = re.compile(r"(?is)<svg\b.*?</svg>|<script[^>]*application/json[^>]*>.*?</script>")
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
    return len(path.split("/")) <= 3 and path.endswith((".py", ".lock"))


def words(text: str, suffix: str) -> int:
    if suffix == ".html":
        text = html.unescape(TAG.sub(" ", SCRIPT.sub(" ", text)))
    return len(text.split())


def measure(root: Path, units: dict[str, str] | None = None) -> dict[str, Any]:
    units = units or {}
    shelves: dict[str, dict[str, Any]] = {}
    for rel in tracked(root):
        path = root / rel
        if path.is_symlink():
            raise FloorError(f"{rel}: library files must be regular files, not links")
        try:
            size = os.lstat(path).st_size
        except OSError:
            continue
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
        for rel in shelf["pages"]:
            text = (root / rel).read_bytes().decode("utf-8", "replace")
            counted[rel] = words(text, Path(rel).suffix)
            figure = sum(len(m.group(0).encode()) for m in FIGURE.finditer(text)) if rel.endswith(".html") else 0
            if figure:
                shelf["figures"][rel] = figure
        shelf["pages"] = counted
        shelf["total"] = sum(counted.values())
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


def group_sums(source: dict[str, Any] | None, group: set[str]) -> tuple[int, int]:
    pages, figures, sized = (table(source, k) for k in TABLES)
    return sum(pages.get(p, 0) for p in group), sum(figures.get(p, 0) + sized.get(p, 0) for p in group)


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


def compare(ref: dict[str, Any], now: dict[str, Any], sets: list[set[str]], group_ref: dict[str, Any] | None) -> list[str]:
    errors = []
    grouped = set().union(*sets) if sets else set()
    for name, old in ref["shelves"].items():
        new = now.get(name)
        if old["unit"] == "bytes":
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
    for group in sets:
        before, after = group_sums(group_ref, group), group_sums({"shelves": now}, group)
        for label, b, a in (("words", before[0], after[0]), ("bytes", before[1], after[1])):
            if a < b:
                errors.append(f"moved group {sorted(group)}: shorter, {b} -> {a} {label}")
    return errors


def lowered(base: dict[str, Any], floor: dict[str, Any], sets: list[set[str]]) -> list[str]:
    errors = []
    grouped = set().union(*sets) if sets else set()
    mine = reference(None, floor)["shelves"]
    for name, entry in base["shelves"].items():
        have = mine.get(name)
        if entry["unit"] == "bytes":
            if have is None or have["files"] < entry["files"] or have["total"] < entry["total"]:
                errors.append(f"{FLOOR_REL}: byte shelf {name} lowered or dropped")
            continue
        for key in TABLES:
            for page, count in entry.get(key, {}).items():
                if page not in grouped and (have or {}).get(key, {}).get(page, 0) < count:
                    errors.append(f"{FLOOR_REL}: {page} {key} lowered {count} -> {(have or {}).get(key, {}).get(page, 0)}")
    for group in sets:
        b, m = group_sums(base, group), group_sums(floor, group)
        if m[0] < b[0] or m[1] < b[1]:
            errors.append(f"{FLOOR_REL}: moved group {sorted(group)} lowered {b} -> {m}")
    return errors


def raised(ref: dict[str, Any], now: dict[str, Any], grouped: set[str]) -> dict[str, Any]:
    shelves = {}
    for name in sorted(set(ref["shelves"]) | set(now)):
        old, new = ref["shelves"].get(name), now.get(name)
        unit = (old or new)["unit"]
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
    units = {n: e["unit"] for f in (base, floor) if f for n, e in f["shelves"].items()}
    now = measure(args.root, units)
    ref = reference(base, floor)
    errors = lowered(base, floor, sets) if base and floor else []
    errors += compare(ref, now, sets, base or floor) + connections(args.root)
    if sets and floor is not None and not args.raise_floor:
        current = {k: table({"shelves": now}, k) for k in TABLES}
        stale = sorted(p for g in sets for p in g for k in TABLES if table(floor, k).get(p) != current[k].get(p))
        if stale:
            errors.append(f"recorded moves are not in {FLOOR_REL}; run --raise-floor in the same commit ({', '.join(stale[:5])})")
    if not errors and (args.raise_floor or floor is None):
        grouped = set().union(*sets) if sets else set()
        floor_path.write_text(json.dumps(raised(ref, now, grouped), indent=1) + "\n")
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
