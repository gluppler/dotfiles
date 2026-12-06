#!/usr/bin/env python3
from __future__ import annotations

import argparse
import fnmatch
import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "docs/engineering/design-quality.json"

HTML_MOTION_RE = re.compile(r"@keyframes|\btransition\s*:|requestAnimationFrame|\.animate\(")
REDUCED_RE = re.compile(r"prefers-reduced-motion")
VISIBILITY_RE = re.compile(r"visibilitychange|document\.hidden|IntersectionObserver")
NETWORK_RE = re.compile(r"""(?:src|href)\s*=\s*["']https?:|url\(\s*["']?https?:|@import\s+["']?https?:""", re.I)
THREE_D_RE = re.compile(r"webgl|preserve-3d|perspective\(|rotate3d|matrix3d|class=\"v3d\"", re.I)
QML_MOTION_RE = re.compile(
    r"\b(NumberAnimation|ColorAnimation|SpringAnimation|SmoothedAnimation|PropertyAnimation|"
    r"RotationAnimation|SequentialAnimation|ParallelAnimation|Behavior\s+on)\b"
)
FIGURE_RE = re.compile(r"<figure\b.*?</figure>", re.S)
STYLE_RE = re.compile(r"<style[^>]*>(.*?)</style>", re.S)
ANIMATED_RULE_RE = re.compile(r"([^{}]+)\{[^{}]*animation(?:-name)?\s*:[^{}]*\}")
CLASS_RE = re.compile(r'class="([^"]*)"')
V3D_RE = re.compile(r'<figure class="v3d" id="([^"]+)"')


def _rel(path: Path, root: Path) -> str:
    return path.relative_to(root).as_posix()


def _expand(root: Path, patterns: list[str]) -> list[Path]:
    found: dict[str, Path] = {}
    for pattern in patterns:
        for path in sorted(root.glob(pattern)):
            if path.is_file():
                found[_rel(path, root)] = path
    return [found[k] for k in sorted(found)]


def animated_figures(html: str) -> tuple[int, int]:
    style = "".join(STYLE_RE.findall(html))
    animated_classes: set[str] = set()
    for match in ANIMATED_RULE_RE.finditer(style):
        animated_classes.update(re.findall(r"\.([A-Za-z][\w-]*)", match.group(1)))
    figures = FIGURE_RE.findall(html)
    count = 0
    for figure in figures:
        classes = {name for group in CLASS_RE.findall(figure) for name in group.split()}
        if classes & animated_classes or "<animate" in figure or 'class="v3d"' in figure:
            count += 1
    return len(figures), count


def html_violations(rel: str, html: str, flat: bool = False) -> list[dict[str, str]]:
    found = []
    if not HTML_MOTION_RE.search(html):
        found.append({"path": rel, "rule": "html_motion", "detail": "no transition, keyframes or animation frame"})
    elif not REDUCED_RE.search(html):
        found.append({"path": rel, "rule": "html_motion", "detail": "motion without a prefers-reduced-motion path"})
    if "requestAnimationFrame" in html and not VISIBILITY_RE.search(html):
        found.append({"path": rel, "rule": "html_motion", "detail": "animation frame loop not bound to visibility"})
    if NETWORK_RE.search(html):
        found.append({"path": rel, "rule": "offline", "detail": "fetches a network resource"})
    if flat and THREE_D_RE.search(html):
        found.append({"path": rel, "rule": "three_d", "detail": "this surface uses no 3D"})
    return found


def chapter_violations(rel: str, html: str, share: float) -> list[dict[str, str]]:
    found = []
    total, animated = animated_figures(html)
    needed = max(1, -(-int(total * share * 1000) // 1000)) if total else 1
    if animated < needed or animated < total * share:
        found.append({
            "path": rel,
            "rule": "chapter_motion",
            "detail": f"{animated} of {total} figures animated; need at least {share:.0%} and one",
        })
    if not REDUCED_RE.search(html):
        found.append({"path": rel, "rule": "chapter_motion", "detail": "no prefers-reduced-motion path"})
    return found


def _block_around(text: str, index: int) -> str:
    depth = 0
    start = 0
    for pos in range(index, -1, -1):
        if text[pos] == "}":
            depth += 1
        elif text[pos] == "{":
            if depth == 0:
                start = pos
                break
            depth -= 1
    depth = 0
    for pos in range(start, len(text)):
        if text[pos] == "{":
            depth += 1
        elif text[pos] == "}":
            depth -= 1
            if depth == 0:
                return text[start:pos + 1]
    return text[start:]


def qml_violations(rel: str, qml: str) -> list[dict[str, str]]:
    found = []
    if not QML_MOTION_RE.search(qml):
        found.append({"path": rel, "rule": "qml_motion", "detail": "no animation or Behavior on state changes"})
    if not re.search(r"\breducedMotion\b", qml):
        found.append({"path": rel, "rule": "qml_motion", "detail": "does not read the shared reducedMotion setting"})
    for match in re.finditer(r"Animation\.Infinite", qml):
        if "running:" not in _block_around(qml, match.start()):
            found.append({"path": rel, "rule": "qml_motion", "detail": "infinite loop without a running: binding"})
    return found


def three_d_violations(root: Path, pages: list[Path], listed: list[dict[str, Any]]) -> list[dict[str, str]]:
    found = []
    present: set[tuple[str, str]] = set()
    for page in pages:
        rel = _rel(page, root)
        for figure_id in V3D_RE.findall(page.read_text("utf-8")):
            present.add((rel, figure_id))
    allowed = {(entry["page"], entry["id"]) for entry in listed}
    for rel, figure_id in sorted(present - allowed):
        found.append({"path": f"{rel}#{figure_id}", "rule": "three_d", "detail": "3D figure without a listed reason"})
    for rel, figure_id in sorted(allowed - present):
        found.append({"path": f"{rel}#{figure_id}", "rule": "three_d", "detail": "listed 3D figure is missing"})
    return found


def validate_manifest(manifest: Any) -> list[str]:
    errors = []
    if not isinstance(manifest, dict) or manifest.get("version") != 1:
        return ["manifest must be an object with version 1"]
    for key in ("html_surfaces", "chapters", "qml", "three_d", "pending"):
        if key not in manifest:
            errors.append(f"manifest missing {key}")
    for entry in manifest.get("three_d", []):
        if not str(entry.get("reason", "")).strip():
            errors.append(f"3D entry {entry.get('id')} has no reason")
    for group in ("chapters", "qml"):
        for entry in manifest.get(group, {}).get("exempt", []):
            if not str(entry.get("reason", "")).strip():
                errors.append(f"exemption {entry.get('path')} has no reason")
    for entry in manifest.get("pending", []):
        if not entry.get("task") or not entry.get("rule") or not entry.get("path"):
            errors.append(f"pending entry needs path, rule and task: {entry}")
    return errors


def collect(root: Path, manifest: dict[str, Any]) -> list[dict[str, str]]:
    found: list[dict[str, str]] = []
    flat = {_rel(path, root) for path in _expand(root, manifest.get("flat_surfaces", []))}
    for path in _expand(root, manifest["html_surfaces"]):
        rel = _rel(path, root)
        found += html_violations(rel, path.read_text("utf-8"), rel in flat)
    chapters = manifest["chapters"]
    chapter_exempt = {entry["path"] for entry in chapters.get("exempt", [])}
    chapter_pages = _expand(root, [chapters["glob"]])
    for path in chapter_pages:
        rel = _rel(path, root)
        if rel not in chapter_exempt:
            found += chapter_violations(rel, path.read_text("utf-8"), float(chapters["min_animated_share"]))
    found += three_d_violations(root, chapter_pages, manifest["three_d"])
    qml = manifest["qml"]
    qml_exempt = {entry["path"] for entry in qml.get("exempt", [])}
    for path in _expand(root, [qml["glob"]]):
        rel = _rel(path, root)
        if rel not in qml_exempt:
            found += qml_violations(rel, path.read_text("utf-8"))
    return found


def _pending_matches(entry: dict[str, Any], violation: dict[str, str]) -> bool:
    return entry["rule"] == violation["rule"] and fnmatch.fnmatchcase(violation["path"], entry["path"])


def check_design(root: Path, manifest_path: Path) -> dict[str, Any]:
    manifest = json.loads(manifest_path.read_text("utf-8"))
    errors = validate_manifest(manifest)
    if errors:
        return {"ok": False, "errors": errors, "violations": [], "pending": [], "stale_pending": []}
    violations = collect(root, manifest)
    pending = manifest["pending"]
    unlisted = [v for v in violations if not any(_pending_matches(e, v) for e in pending)]
    stale = [e for e in pending if not any(_pending_matches(e, v) for v in violations)]
    tracked = [v | {"task": next(e["task"] for e in pending if _pending_matches(e, v))}
               for v in violations if v not in unlisted]
    return {
        "ok": not unlisted and not stale,
        "errors": [],
        "violations": unlisted,
        "pending": tracked,
        "stale_pending": stale,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check motion, 3D and coherence rules for visual surfaces.")
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--manifest", type=Path, default=None)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    root = args.root.resolve()
    result = check_design(root, args.manifest or root / MANIFEST)
    if args.json:
        print(json.dumps(result, indent=2))
        return 0 if result["ok"] else 1
    for message in result["errors"]:
        print(f"manifest: {message}")
    for item in result["violations"]:
        print(f"violation: {item['path']} [{item['rule']}] {item['detail']}")
    for entry in result["stale_pending"]:
        print(f"stale pending entry, remove it: {entry['path']} [{entry['rule']}] {entry['task']}")
    tasks: dict[str, int] = {}
    for item in result["pending"]:
        tasks[item["task"]] = tasks.get(item["task"], 0) + 1
    for task, count in sorted(tasks.items()):
        print(f"pending: {task}: {count} open violations")
    print(f"design-gate: ok={result['ok']}")
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
