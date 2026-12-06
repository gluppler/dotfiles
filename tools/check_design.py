#!/usr/bin/env python3
from __future__ import annotations

import argparse
import fnmatch
import json
import math
import re
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "docs/engineering/design-quality.json"

HTML_COMMENT_RE = re.compile(r"<!--.*?-->", re.S)
BLOCK_COMMENT_RE = re.compile(r"/\*.*?\*/", re.S)
CODE_RE = re.compile(r"<(style|script)\b[^>]*>(.*?)</\1>", re.S | re.I)
STYLE_ATTR_RE = re.compile(r"""\sstyle\s*=\s*("[^"]*"|'[^']*')""", re.I)
MOTION_RE = re.compile(
    r"@keyframes\s+[\w-]+|\btransition\s*:\s*(?!\s*(?:none|0m?s)\b)|"
    r"\banimation(?:-name)?\s*:\s*(?!\s*none\b)|requestAnimationFrame|\.animate\("
)
REDUCED_RE = re.compile(r"prefers-reduced-motion")
VISIBILITY_RE = re.compile(r"visibilitychange|document\.hidden|IntersectionObserver")
NETWORK_RE = re.compile(
    r"""\bsrc\s*=\s*["']https?:|<link\b[^>]*\bhref\s*=\s*["']https?:|url\(\s*["']?https?:|@import\s+["']?https?:""", re.I
)
THREE_D_RE = re.compile(
    r"webgl|preserve-3d|\bperspective\s*[:(]|\brotate[XY]\s*\(|\brotate3d\b|\btranslateZ\b|"
    r"\btranslate3d\b|\bscale3d\b|\bscaleZ\b|\bmatrix3d\b|\bTHREE\.",
    re.I,
)
QML_MOTION_RE = re.compile(
    r"\b(NumberAnimation|ColorAnimation|SpringAnimation|SmoothedAnimation|PropertyAnimation|"
    r"RotationAnimation|SequentialAnimation|ParallelAnimation|Behavior\s+on)\b"
)
FIGURE_TAG_RE = re.compile(r"<figure\b[^>]*>|</figure\s*>", re.I)
ATTR_RE = re.compile(r"""([\w-]+)\s*=\s*("[^"]*"|'[^']*')""")
ANIMATED_RULE_RE = re.compile(r"([^{}]+)\{[^{}]*?\banimation(?:-name)?\s*:\s*(?!\s*none\b)[^{}]*\}")
CLASS_ATTR_RE = re.compile(r"""\sclass\s*=\s*("[^"]*"|'[^']*')""", re.I)
SMIL_RE = re.compile(r"<animate(?:Transform|Motion)?\b(?![^>]*\bbegin\s*=\s*[\"']indefinite)", re.I)
DRAWN_RE = re.compile(r"<(?:path|polygon|polyline|line|circle|ellipse|rect)\b", re.I)
GLOB_CHARS = set("*?[")


def _rel(path: Path, root: Path) -> str:
    return path.relative_to(root).as_posix()


def _expand(root: Path, patterns: list[str]) -> list[Path]:
    found: dict[str, Path] = {}
    for pattern in patterns:
        for path in sorted(root.glob(pattern)):
            if path.is_file():
                found[_rel(path, root)] = path
    return [found[k] for k in sorted(found)]


def _closing_brace(text: str, open_index: int) -> int:
    depth = 0
    for pos in range(open_index, len(text)):
        if text[pos] == "{":
            depth += 1
        elif text[pos] == "}":
            depth -= 1
            if depth == 0:
                return pos
    return len(text) - 1


def strip_reduced_motion(css: str) -> str:
    out, pos = [], 0
    for match in re.finditer(r"@media[^{]*prefers-reduced-motion[^{]*\{", css):
        if match.start() < pos:
            continue
        out.append(css[pos:match.start()])
        pos = _closing_brace(css, match.end() - 1) + 1
    out.append(css[pos:])
    return "".join(out)


def code_of(html: str) -> str:
    html = HTML_COMMENT_RE.sub("", html)
    parts = [body for _, body in CODE_RE.findall(html)]
    parts += [value[1:-1] for value in STYLE_ATTR_RE.findall(html)]
    return BLOCK_COMMENT_RE.sub("", "\n".join(parts))


def _attrs(tag: str) -> dict[str, str]:
    return {name.lower(): value[1:-1] for name, value in ATTR_RE.findall(tag)}


def figures(html: str) -> list[dict[str, Any]]:
    html = HTML_COMMENT_RE.sub("", html)
    found, stack = [], []
    for match in FIGURE_TAG_RE.finditer(html):
        if match.group().startswith("</"):
            if stack:
                start, attrs = stack.pop()
                found.append({"html": html[start:match.end()], "attrs": attrs, "top": not stack})
        else:
            stack.append((match.start(), _attrs(match.group())))
    return found


def animated_classes(html: str) -> set[str]:
    css = strip_reduced_motion("\n".join(body for kind, body in CODE_RE.findall(HTML_COMMENT_RE.sub("", html))
                                         if kind.lower() == "style"))
    names: set[str] = set()
    for match in ANIMATED_RULE_RE.finditer(BLOCK_COMMENT_RE.sub("", css)):
        for selector in match.group(1).split(","):
            subject = re.split(r"[\s>+~]+", selector.strip())[-1]
            names.update(re.findall(r"\.([A-Za-z_][\w-]*)", subject))
    return names


def animated_figures(html: str) -> tuple[int, int]:
    moving = animated_classes(html)
    top = [f for f in figures(html) if f["top"]]
    count = 0
    for figure in top:
        classes = {n for value in CLASS_ATTR_RE.findall(figure["html"]) for n in value[1:-1].split()}
        if classes & moving or SMIL_RE.search(figure["html"]):
            count += 1
    return len(top), count


def html_violations(rel: str, html: str) -> list[dict[str, str]]:
    found = []
    code = code_of(html)
    if not MOTION_RE.search(strip_reduced_motion(code)):
        found.append({"path": rel, "rule": "html_motion", "detail": "no transition, keyframes or animation frame"})
    elif not REDUCED_RE.search(code):
        found.append({"path": rel, "rule": "html_motion", "detail": "motion without a prefers-reduced-motion path"})
    if "requestAnimationFrame" in code and not VISIBILITY_RE.search(code):
        found.append({"path": rel, "rule": "html_motion", "detail": "animation frame loop not bound to visibility"})
    if NETWORK_RE.search(HTML_COMMENT_RE.sub("", html)):
        found.append({"path": rel, "rule": "offline", "detail": "fetches a network resource"})
    if THREE_D_RE.search(code):
        found.append({"path": rel, "rule": "three_d", "detail": "3D transform or WebGL outside a listed figure"})
    return found


def needed_animated(total: int, share: float) -> int:
    return max(1, math.ceil(Fraction(str(share)) * total))


def chapter_violations(rel: str, html: str, share: float) -> list[dict[str, str]]:
    found = []
    total, animated = animated_figures(html)
    needed = needed_animated(total, share)
    if animated < needed:
        found.append({
            "path": rel,
            "rule": "chapter_motion",
            "detail": f"{animated} of {total} figures animated; need {needed}",
        })
    if not REDUCED_RE.search(code_of(html)):
        found.append({"path": rel, "rule": "chapter_motion", "detail": "no prefers-reduced-motion path"})
    if THREE_D_RE.search(code_of(html)):
        found.append({"path": rel, "rule": "three_d", "detail": "3D transform or WebGL outside a listed figure"})
    return found


def _block_start(text: str, index: int) -> int:
    depth = 0
    for pos in range(index, -1, -1):
        if text[pos] == "}":
            depth += 1
        elif text[pos] == "{":
            if depth == 0:
                return pos
            depth -= 1
    return 0


def _block_around(text: str, index: int) -> str:
    start = _block_start(text, index)
    return text[start:_closing_brace(text, start) + 1]


def _object_type(text: str, index: int) -> str:
    match = re.search(r"([A-Za-z_][\w.]*)\s*$", text[:_block_start(text, index)])
    return match.group(1) if match else ""


def _own_bindings(block: str) -> str:
    inner = block[1:-1]
    out, depth = [], 0
    for char in inner:
        if char == "{":
            depth += 1
        elif char == "}":
            depth -= 1
        elif depth == 0:
            out.append(char)
    return "".join(out)


def strip_qml_comments(qml: str) -> str:
    return re.sub(r"//[^\n]*", "", BLOCK_COMMENT_RE.sub("", qml))


def _bound_running(own: str) -> bool:
    match = re.search(r"(?m)(?:^|;)\s*running\s*:\s*([^;\n]+)", own)
    return bool(match) and match.group(1).strip() not in {"true", "1"}


def qml_violations(rel: str, qml: str) -> list[dict[str, str]]:
    found = []
    code = strip_qml_comments(qml)
    if not QML_MOTION_RE.search(code):
        found.append({"path": rel, "rule": "qml_motion", "detail": "no animation or Behavior on state changes"})
    if not re.search(r"\breducedMotion\b", code):
        found.append({"path": rel, "rule": "qml_motion", "detail": "does not read the shared reducedMotion setting"})
    loops = [m.start() for m in re.finditer(r"\bloops\s*:\s*(?:Animation\.Infinite|-1)\b", code)]
    loops += [m.start() for m in re.finditer(r"\brepeat\s*:\s*true\b", code) if _object_type(code, m.start()) == "Timer"]
    for index in loops:
        if not _bound_running(_own_bindings(_block_around(code, index))):
            found.append({"path": rel, "rule": "qml_motion", "detail": "repeating animation or timer without a bound running:"})
    return found


def v3d_figures(html: str) -> list[dict[str, Any]]:
    return [f for f in figures(html) if "v3d" in f["attrs"].get("class", "").split()]


def three_d_violations(root: Path, pages: list[Path], listed: list[dict[str, Any]]) -> list[dict[str, str]]:
    found = []
    present: set[tuple[str, str]] = set()
    for page in pages:
        rel = _rel(page, root)
        for figure in v3d_figures(page.read_text("utf-8")):
            ident = figure["attrs"].get("id", "")
            present.add((rel, ident))
            if not DRAWN_RE.search(figure["html"]):
                found.append({"path": f"{rel}#{ident}", "rule": "three_d", "detail": "3D figure without a static drawing"})
    allowed = {(entry["page"], entry["id"]) for entry in listed}
    for rel, ident in sorted(present - allowed):
        found.append({"path": f"{rel}#{ident}", "rule": "three_d", "detail": "3D figure without a listed reason"})
    for rel, ident in sorted(allowed - present):
        found.append({"path": f"{rel}#{ident}", "rule": "three_d", "detail": "listed 3D figure is missing"})
    return found


def coverage_violations(root: Path, manifest: dict[str, Any]) -> list[dict[str, str]]:
    found = []
    cover = manifest.get("coverage", {})
    patterns = manifest["html_surfaces"] + [manifest["chapters"]["glob"]]
    excluded = {entry["path"] for entry in cover.get("excluded", [])}
    for parent in cover.get("html_roots", []):
        for directory in sorted(p for p in (root / parent).iterdir() if p.is_dir()):
            rel = _rel(directory, root)
            pages = [_rel(p, root) for p in directory.glob("*.html")]
            if not pages or rel in excluded:
                continue
            for page in pages:
                if not any(fnmatch.fnmatchcase(page, pattern) for pattern in patterns):
                    found.append({"path": page, "rule": "coverage", "detail": "page outside every surface and exclusion"})
    qml = manifest["qml"]
    known = {entry["path"] for entry in qml.get("exempt", [])}
    for path in _expand(root, cover.get("qml_roots", [])):
        rel = _rel(path, root)
        if rel not in known and not fnmatch.fnmatchcase(rel, qml["glob"]):
            found.append({"path": rel, "rule": "coverage", "detail": "QML file outside the checked glob and exemptions"})
    return found


def validate_manifest(manifest: Any) -> list[str]:
    errors = []
    if not isinstance(manifest, dict) or manifest.get("version") != 2:
        return ["manifest must be an object with version 2"]
    for key in ("html_surfaces", "chapters", "qml", "three_d", "pending"):
        if key not in manifest:
            errors.append(f"manifest missing {key}")
    for entry in manifest.get("three_d", []):
        if not str(entry.get("reason", "")).strip():
            errors.append(f"3D entry {entry.get('id')} has no reason")
    exempts = manifest.get("chapters", {}).get("exempt", []) + manifest.get("qml", {}).get("exempt", [])
    for entry in exempts + manifest.get("coverage", {}).get("excluded", []):
        if not str(entry.get("reason", "")).strip():
            errors.append(f"exemption {entry.get('path')} has no reason")
    seen: set[tuple[str, str]] = set()
    for entry in manifest.get("pending", []):
        path, rule, task, details = entry.get("path"), entry.get("rule"), entry.get("task"), entry.get("details")
        if not (path and rule and task and isinstance(details, list) and details):
            errors.append(f"pending entry needs path, rule, task and details: {entry}")
            continue
        if GLOB_CHARS & set(path):
            errors.append(f"pending path must be exact, not a pattern: {path}")
        if (path, rule) in seen:
            errors.append(f"duplicate pending entry: {path} [{rule}]")
        seen.add((path, rule))
    return errors


def collect(root: Path, manifest: dict[str, Any]) -> list[dict[str, str]]:
    found: list[dict[str, str]] = []
    surfaces = _expand(root, manifest["html_surfaces"])
    for path in surfaces:
        found += html_violations(_rel(path, root), path.read_text("utf-8"))
    chapters = manifest["chapters"]
    chapter_exempt = {entry["path"] for entry in chapters.get("exempt", [])}
    chapter_pages = _expand(root, [chapters["glob"]])
    for path in chapter_pages:
        rel = _rel(path, root)
        if rel not in chapter_exempt:
            found += chapter_violations(rel, path.read_text("utf-8"), float(chapters["min_animated_share"]))
    found += three_d_violations(root, sorted(set(chapter_pages) | set(surfaces)), manifest["three_d"])
    qml = manifest["qml"]
    qml_exempt = {entry["path"] for entry in qml.get("exempt", [])}
    for path in _expand(root, [qml["glob"]]):
        rel = _rel(path, root)
        if rel not in qml_exempt:
            found += qml_violations(rel, path.read_text("utf-8"))
    return found + coverage_violations(root, manifest)


def check_design(root: Path, manifest_path: Path) -> dict[str, Any]:
    manifest = json.loads(manifest_path.read_text("utf-8"))
    errors = validate_manifest(manifest)
    if errors:
        return {"ok": False, "errors": errors, "violations": [], "pending": [], "stale_pending": []}
    violations = collect(root, manifest)
    pending = {(e["path"], e["rule"]): e for e in manifest["pending"]}
    unlisted, tracked = [], []
    for item in violations:
        entry = pending.get((item["path"], item["rule"]))
        if entry and item["detail"] in entry["details"]:
            tracked.append(item | {"task": entry["task"]})
        else:
            unlisted.append(item)
    present = {(v["path"], v["rule"], v["detail"]) for v in violations}
    stale = [
        {"path": e["path"], "rule": e["rule"], "task": e["task"], "detail": d}
        for e in manifest["pending"] for d in e["details"] if (e["path"], e["rule"], d) not in present
    ]
    return {"ok": not unlisted and not stale, "errors": [], "violations": unlisted, "pending": tracked, "stale_pending": stale}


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
        print(f"fixed, remove from pending: {entry['path']} [{entry['rule']}] {entry['detail']}")
    tasks: dict[str, int] = {}
    for item in result["pending"]:
        tasks[item["task"]] = tasks.get(item["task"], 0) + 1
    for task, count in sorted(tasks.items()):
        print(f"pending: {task}: {count} open violations")
    print(f"design-gate: ok={result['ok']}")
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
