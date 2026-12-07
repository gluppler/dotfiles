#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import math
import os
import re
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "docs/engineering/design-quality.json"

HTML_COMMENT_RE = re.compile(r"<!--.*?-->", re.S)
TEMPLATE_RE = re.compile(r"<template\b.*?</template\s*>", re.S | re.I)
BLOCK_COMMENT_RE = re.compile(r"/\*.*?\*/", re.S)
STYLE_RE = re.compile(r"<style\b[^>]*>(.*?)</style\s*>", re.S | re.I)
SCRIPT_RE = re.compile(r"<script\b([^>]*)>(.*?)</script\s*>", re.S | re.I)
SCRIPT_TYPE_RE = re.compile(r"""\btype\s*=\s*["']?([^"'\s>]+)""", re.I)
JS_TYPES = {"", "module", "text/javascript", "application/javascript"}
STYLE_ATTR_RE = re.compile(r"""\sstyle\s*=\s*("[^"]*"|'[^']*')""", re.I)
DECL_RE = re.compile(r"(?<![\w-])(transition|animation)(-duration)?\s*:\s*([^;{}]*)", re.I)
JS_DECL_RE = re.compile(r"""\.style\.(transition|animation)(Duration)?\s*=\s*["'`]([^"'`]*)""")
VAR_RE = re.compile(r"var\(\s*(--[\w-]+)")
TIME_RE = re.compile(r"(?<![\w.-])(\d*\.?\d+)(ms|s)\b", re.I)
SCRIPT_MOTION_RE = re.compile(r"requestAnimationFrame|\.animate\(")
REDUCED_RE = re.compile(r"prefers-reduced-motion")
VISIBILITY_RE = re.compile(r"visibilitychange|document\.hidden|IntersectionObserver")
URL = r"(?:https?:)?//"
NETWORK_RE = re.compile(
    rf"""\b(?:src|srcset)\s*=\s*(?:["'][^"'>\n]*?{URL}|{URL})|<link\b[^>]*\bhref\s*=\s*["']?{URL}|<image\b[^>]*\bhref\s*=\s*["']?{URL}|"""
    rf"""url\(\s*["']?{URL}|@import\s+(?:url\()?["']?{URL}|\bfetch\(\s*["'`]{URL}|\bimportScripts\(""",
    re.I,
)
LINK_TAG_RE = re.compile(r"<link\b([^>]*)>", re.I)
THREE_D_RE = re.compile(
    r"webgl|webgpu|navigator\.gpu|preserve-3d|\bperspective\s*[:(]|\brotate[XY]\s*\(|\brotate3d\b|\btranslateZ\b|"
    r"\btranslate3d\b|\bscale3d\b|\bscaleZ\b|\bmatrix3d\b|\bTHREE\.|"
    r"(?<![\w-])rotate\s*:\s*(?:[xyz]\b|[-\d.]+\s+[-\d.]+\s+[-\d.]+)|"
    r"(?<![\w-])(?:scale|translate)\s*:\s*[^\s;{}]+\s+[^\s;{}]+\s+[^\s;{}]+",
    re.I,
)
QML_MOTION_RE = re.compile(
    r"\b(NumberAnimation|ColorAnimation|SpringAnimation|SmoothedAnimation|PropertyAnimation|"
    r"RotationAnimation|SequentialAnimation|ParallelAnimation|Behavior\s+on)\b"
)
TAG = r"""(?:"[^"]*"|'[^']*'|[^'">])*"""
FIGURE_TAG_RE = re.compile(rf"<figure\b{TAG}>|</figure\s*>", re.I)
ATTR_RE = re.compile(r"""([\w:-]+)(?:\s*=\s*("[^"]*"|'[^']*'|[^\s"'>]+))?""")
ELEMENT_RE = re.compile(rf"<([a-zA-Z][\w-]*)\b({TAG})>")
RULE_RE = re.compile(r"([^{}]+)\{([^{}]*)\}")
KEYFRAMES_RE = re.compile(r"@keyframes\s+([\w-]+)", re.I)
USER_PSEUDO_RE = re.compile(r":(?:hover|focus|focus-visible|focus-within|active|target|checked)\b")
NOT_RE = re.compile(r":not\([^)]*\)")
SMIL_RE = re.compile(rf"<animate(?:Transform|Motion)?\b({TAG})>", re.I)
HIDDEN_STYLE_RE = re.compile(r"display\s*:\s*none|visibility\s*:\s*hidden", re.I)
DRAWN_RE = re.compile(rf"<(path|polygon|polyline|line|circle|ellipse|rect)\b({TAG})>", re.I)
NEVER_MEDIA_RE = re.compile(
    r"@media[^{]*(?:\bprint\b|prefers-reduced-motion\s*:\s*reduce|max-(?:width|height)\s*:\s*0(?:px)?\s*\))[^{]*\{", re.I
)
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


def strip_inactive_media(css: str) -> str:
    out, pos = [], 0
    for match in NEVER_MEDIA_RE.finditer(css):
        if match.start() < pos:
            continue
        out.append(css[pos:match.start()])
        pos = _closing_brace(css, match.end() - 1) + 1
    out.append(css[pos:])
    return "".join(out)


def _markup(html: str) -> str:
    return TEMPLATE_RE.sub("", HTML_COMMENT_RE.sub("", html))


def _attrs(tag: str) -> dict[str, str]:
    return {name.lower(): value.strip("\"'") for name, value in ATTR_RE.findall(tag)}


def _linked_stylesheets(html: str, base_dir: Path | None) -> list[Path]:
    if base_dir is None or "<link" not in html.lower():
        return []
    paths: list[Path] = []
    for raw in LINK_TAG_RE.findall(html):
        attrs = _attrs(raw)
        rel = attrs.get("rel", "").lower().split()
        href = attrs.get("href", "").strip()
        if "stylesheet" not in rel or not href:
            continue
        if href.startswith(("http://", "https://", "//", "data:")):
            continue
        target = (base_dir / href.split("#", 1)[0].split("?", 1)[0]).resolve()
        if target.is_file():
            paths.append(target)
    return paths


def _read_css_file(path: Path, css_cache: dict[Path, str] | None) -> str:
    if css_cache is not None and path in css_cache:
        return css_cache[path]
    text = BLOCK_COMMENT_RE.sub("", path.read_text("utf-8"))
    if css_cache is not None:
        css_cache[path] = text
    return text


def css_of(html: str, base_dir: Path | None = None, css_cache: dict[Path, str] | None = None) -> str:
    html = _markup(html)
    parts = STYLE_RE.findall(html) + ["[style] {" + value[1:-1] + "}" for value in STYLE_ATTR_RE.findall(html)]
    for css_path in _linked_stylesheets(html, base_dir):
        parts.append(_read_css_file(css_path, css_cache))
    return BLOCK_COMMENT_RE.sub("", "\n".join(parts))


def script_of(html: str) -> str:
    parts = []
    for attrs, body in SCRIPT_RE.findall(_markup(html)):
        kind = SCRIPT_TYPE_RE.search(attrs)
        if (kind.group(1).lower() if kind else "") in JS_TYPES:
            parts.append(body)
    return "\n".join(parts)


def code_of(html: str) -> str:
    return css_of(html) + "\n" + script_of(html)


def _resolve(value: str, css: str, depth: int = 0) -> str:
    if depth > 4:
        return value
    def sub(match: re.Match) -> str:
        found = re.findall(rf"(?<![\w-]){re.escape(match.group(1))}\s*:\s*([^;{{}}]*)", css)
        return " ".join(_resolve(v, css, depth + 1) for v in found)
    return VAR_RE.sub(sub, value)


def _moving(value: str, css: str = "") -> bool:
    value = _resolve(value, css)
    if re.match(r"\s*(?:none|inherit|initial|unset|revert)\b", value, re.I) or re.search(r"\bpaused\b", value, re.I):
        return False
    return any(float(number) > 0 for number, _ in TIME_RE.findall(value))


def _defined_animation(value: str, defined: set[str]) -> bool:
    return any(name in defined for name in re.findall(r"[A-Za-z_][\w-]*", value))


def css_motion(css: str, script: str = "") -> bool:
    live = strip_inactive_media(css)
    defined = set(KEYFRAMES_RE.findall(live))
    decls = list(JS_DECL_RE.findall(script))
    for _, body in RULE_RE.findall(live):
        if not re.search(r"\banimation-play-state\s*:\s*paused", body, re.I):
            decls += DECL_RE.findall(body)
    for prop, suffix, value in decls:
        if not _moving(value, live):
            continue
        if prop.lower() == "transition" or suffix or _defined_animation(value, defined):
            return True
    return False


def figures(html: str) -> list[dict[str, Any]]:
    html = _markup(html)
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
    css = strip_inactive_media(css_of(html))
    defined = set(KEYFRAMES_RE.findall(css))
    names: set[str] = set()
    for selectors, body in RULE_RE.findall(css):
        if selectors.strip().startswith("@") or re.search(r"\banimation-play-state\s*:\s*paused", body, re.I):
            continue
        values = [value for prop, suffix, value in DECL_RE.findall(body) if prop.lower() == "animation" and not suffix]
        if not any(_moving(v, css) and _defined_animation(v, defined) for v in values):
            continue
        for selector in selectors.split(","):
            if USER_PSEUDO_RE.search(selector):
                continue
            subject = re.split(r"[\s>+~]+", NOT_RE.sub("", selector).strip())[-1]
            names.update(re.findall(r"\.([A-Za-z_][\w-]*)", subject))
    return names


def _runs_alone(tag: str) -> bool:
    attrs = _attrs(tag)
    begin = attrs.get("begin", "0s").strip()
    return re.fullmatch(r"-?\d*\.?\d+(?:ms|s|min|h)?", begin) is not None and _moving(attrs.get("dur", "0s"))


def _hidden(attrs: dict[str, str]) -> bool:
    return "hidden" in attrs or bool(HIDDEN_STYLE_RE.search(attrs.get("style", "")))


def _visible_classes(fragment: str) -> set[str]:
    names: set[str] = set()
    for _, raw in ELEMENT_RE.findall(fragment):
        attrs = _attrs(raw)
        if not _hidden(attrs):
            names.update(attrs.get("class", "").split())
    return names


def animated_figures(html: str) -> tuple[int, int]:
    moving = animated_classes(html)
    top = [f for f in figures(html) if f["top"]]
    count = 0
    for figure in top:
        if "v3d" in figure["attrs"].get("class", "").split():
            continue
        if _visible_classes(figure["html"]) & moving or any(_runs_alone(t) for t in SMIL_RE.findall(figure["html"])):
            count += 1
    return len(top), count


def _eval_css(text: str, css_eval_cache: dict[str, tuple[bool, bool, bool]] | None) -> tuple[bool, bool, bool]:
    if css_eval_cache is not None:
        cached = css_eval_cache.get(text)
        if cached is not None:
            return cached
    res = (css_motion(text, ""), bool(REDUCED_RE.search(text)), bool(THREE_D_RE.search(text)))
    if css_eval_cache is not None:
        css_eval_cache[text] = res
    return res


def html_violations(
    rel: str,
    html: str,
    base_dir: Path | None = None,
    css_cache: dict[Path, str] | None = None,
    css_eval_cache: dict[str, tuple[bool, bool, bool]] | None = None,
) -> list[dict[str, str]]:
    found = []
    low = html.lower()
    markup = _markup(html) if ("<!--" in html or "<template" in low) else html
    motion_ok = False
    reduced_ok = False
    three_d_bad = False

    for lp in _linked_stylesheets(markup, base_dir):
        css_txt = _read_css_file(lp, css_cache)
        m_ok, r_ok, td_bad = _eval_css(css_txt, css_eval_cache)
        motion_ok = motion_ok or m_ok
        reduced_ok = reduced_ok or r_ok
        three_d_bad = three_d_bad or td_bad

    inline_parts: list[str] = []
    if "<style" in low:
        inline_parts.extend(STYLE_RE.findall(markup))
    if "style=" in low:
        inline_parts.extend("[style] {" + v[1:-1] + "}" for v in STYLE_ATTR_RE.findall(markup))
    if inline_parts:
        inline_css = BLOCK_COMMENT_RE.sub("", "\n".join(inline_parts))
        if inline_css:
            m_ok, r_ok, td_bad = _eval_css(inline_css, css_eval_cache)
            motion_ok = motion_ok or m_ok
            reduced_ok = reduced_ok or r_ok
            three_d_bad = three_d_bad or td_bad

    script = script_of(markup) if "<script" in low else ""
    if script:
        if not motion_ok and (SCRIPT_MOTION_RE.search(script) or css_motion("", script)):
            motion_ok = True
        if not reduced_ok and REDUCED_RE.search(script):
            reduced_ok = True
        if "requestAnimationFrame" in script and not VISIBILITY_RE.search(script):
            found.append({"path": rel, "rule": "html_motion", "detail": "animation frame loop not bound to visibility"})
        if THREE_D_RE.search(script):
            three_d_bad = True

    if not motion_ok:
        found.append({"path": rel, "rule": "html_motion", "detail": "no transition, keyframes or animation frame"})
    elif not reduced_ok:
        found.append({"path": rel, "rule": "html_motion", "detail": "motion without a prefers-reduced-motion path"})
    if ("http" in low or "//" in low) and NETWORK_RE.search(markup):
        found.append({"path": rel, "rule": "offline", "detail": "fetches a network resource"})
    if three_d_bad:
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
    qml = re.sub(r"//[^\n]*", "", BLOCK_COMMENT_RE.sub("", qml))
    return re.sub(r'"(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\'', '""', qml)


def _bound_running(own: str) -> bool:
    match = re.search(r"(?m)(?:^|;)\s*running\s*:\s*([^;\n]+)", own)
    if not match:
        return False
    expression = match.group(1)
    if re.search(r"\btrue\b|\|\||!\s*false\b|\?", expression):
        return False
    return bool(re.search(r"\bvisible\b|\bVisible\b", expression))


def qml_violations(rel: str, qml: str) -> list[dict[str, str]]:
    found = []
    code = strip_qml_comments(qml)
    if not QML_MOTION_RE.search(code):
        found.append({"path": rel, "rule": "qml_motion", "detail": "no animation or Behavior on state changes"})
    if not re.search(r"\breducedMotion\b", code):
        found.append({"path": rel, "rule": "qml_motion", "detail": "does not read the shared reducedMotion setting"})
    loops = [m.start() for m in re.finditer(r"\bloops\s*:\s*(?!\s*1\s*(?:[;\n}]|$))", code)]
    loops += [m.start() for m in re.finditer(r"\brepeat\s*:\s*(?!\s*false\s*(?:[;\n}]|$))", code)
              if _object_type(code, m.start()).split(".")[-1] == "Timer"]
    loops += [m.end() for m in re.finditer(r"\bFrameAnimation\s*\{", code)]
    for index in loops:
        if not _bound_running(_own_bindings(_block_around(code, index))):
            found.append({"path": rel, "rule": "qml_motion", "detail": "repeating animation or timer without a bound running:"})
    return found


def v3d_figures(html: str) -> list[dict[str, Any]]:
    return [f for f in figures(html) if "v3d" in f["attrs"].get("class", "").split()]


def _drawn(fragment: str) -> bool:
    for kind, raw in DRAWN_RE.findall(fragment):
        attrs = _attrs(raw)
        if _hidden(attrs):
            continue
        if kind.lower() == "rect" and any(attrs.get(k, "1").strip() in {"0", "0px"} for k in ("width", "height")):
            continue
        return True
    return False


def three_d_violations(root: Path, pages: list[Path], listed: list[dict[str, Any]]) -> list[dict[str, str]]:
    found = []
    present: set[tuple[str, str]] = set()
    for page in pages:
        rel = _rel(page, root)
        txt = page.read_text("utf-8")
        if "v3d" not in txt:
            continue
        for figure in v3d_figures(txt):
            ident = figure["attrs"].get("id", "")
            present.add((rel, ident))
            if not _drawn(figure["html"]):
                found.append({"path": f"{rel}#{ident}", "rule": "three_d", "detail": "3D figure without a static drawing"})
    allowed = {(entry["page"], entry["id"]) for entry in listed}
    for rel, ident in sorted(present - allowed):
        found.append({"path": f"{rel}#{ident}", "rule": "three_d", "detail": "3D figure without a listed reason"})
    for rel, ident in sorted(allowed - present):
        found.append({"path": f"{rel}#{ident}", "rule": "three_d", "detail": "listed 3D figure is missing"})
    return found


def coverage_violations(root: Path, manifest: dict[str, Any], checked: set[str] | None = None) -> list[dict[str, str]]:
    found = []
    cover = manifest["coverage"]
    if checked is None:
        checked = {_rel(p, root) for p in _expand(root, manifest["html_surfaces"] + [manifest["chapters"]["glob"]])}
    excluded = [entry["path"].rstrip("/") for entry in cover.get("excluded", [])]
    for parent in cover["html_roots"]:
        for directory, subdirs, files in os.walk(root / parent):
            rel_dir = Path(directory).relative_to(root).as_posix()
            if any(rel_dir == e or rel_dir.startswith(e + "/") for e in excluded):
                subdirs[:] = []
                continue
            subdirs[:] = sorted(d for d in subdirs if not d.startswith("."))
            for name in sorted(files):
                rel = name if rel_dir == "." else f"{rel_dir}/{name}"
                if name.endswith(".html") and rel not in excluded and rel not in checked:
                    found.append({"path": rel, "rule": "coverage", "detail": "page outside every surface and exclusion"})
    qml = manifest["qml"]
    known = {entry["path"] for entry in qml.get("exempt", [])}
    qml_checked = {_rel(p, root) for p in _expand(root, [qml["glob"]])}
    for path in _expand(root, cover["qml_roots"]):
        rel = _rel(path, root)
        if rel not in known and rel not in qml_checked:
            found.append({"path": rel, "rule": "coverage", "detail": "QML file outside the checked glob and exemptions"})
    return found


def validate_manifest(manifest: Any, root: Path | None = None) -> list[str]:
    errors = []
    if not isinstance(manifest, dict) or manifest.get("version") != 2:
        return ["manifest must be an object with version 2"]
    for key in ("html_surfaces", "chapters", "qml", "three_d", "pending", "coverage"):
        if key not in manifest:
            errors.append(f"manifest missing {key}")
    cover = manifest.get("coverage", {})
    for key in ("html_roots", "qml_roots"):
        if not cover.get(key):
            errors.append(f"coverage needs a non-empty {key}")
    for parent in cover.get("html_roots", []) if root is not None else []:
        if not (root / parent).is_dir():
            errors.append(f"coverage root does not exist: {parent}")
    for entry in manifest.get("three_d", []):
        if not str(entry.get("reason", "")).strip():
            errors.append(f"3D entry {entry.get('id')} has no reason")
    exempts = manifest.get("chapters", {}).get("exempt", []) + manifest.get("qml", {}).get("exempt", [])
    for entry in exempts + cover.get("excluded", []):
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
    css_cache: dict[Path, str] = {}
    css_eval_cache: dict[str, tuple[bool, bool, bool]] = {}
    excluded_exact = {entry["path"] for entry in manifest["coverage"].get("excluded", [])}
    surfaces = [p for p in _expand(root, manifest["html_surfaces"]) if _rel(p, root) not in excluded_exact]
    chapters = manifest["chapters"]
    chapter_exempt = {entry["path"] for entry in chapters.get("exempt", [])}
    chapter_pages = _expand(root, [chapters["glob"]])
    chapter_set = set(chapter_pages)

    v3d_texts: dict[Path, str] = {}

    def _scan_surface(path: Path) -> tuple[list[dict[str, str]], Path | None]:
        txt = path.read_text("utf-8")
        vios = html_violations(
            _rel(path, root),
            txt,
            base_dir=path.parent,
            css_cache=css_cache,
            css_eval_cache=css_eval_cache,
        )
        return vios, (path if "v3d" in txt else None)

    for lp in {
        p
        for pat in ("library/c-reference/reference.css", "library/cpp-reference/reference.css", "library/go-reference/style.css", "library/rust-reference/reference.css")
        if (p := (root / pat).resolve()).is_file()
    }:
        _eval_css(_read_css_file(lp, css_cache), css_eval_cache)

    with ThreadPoolExecutor(max_workers=8) as pool:
        for vios, v3d_path in pool.map(_scan_surface, surfaces, chunksize=128):
            found += vios
            if v3d_path is not None and v3d_path not in chapter_set:
                v3d_texts[v3d_path] = ""

    for path in chapter_pages:
        rel = _rel(path, root)
        if rel not in chapter_exempt:
            found += chapter_violations(rel, path.read_text("utf-8"), float(chapters["min_animated_share"]))
    v3d_pages = sorted(chapter_set | set(v3d_texts))
    found += three_d_violations(root, v3d_pages, manifest["three_d"])
    qml = manifest["qml"]
    qml_exempt = {entry["path"] for entry in qml.get("exempt", [])}
    for path in _expand(root, [qml["glob"]]):
        rel = _rel(path, root)
        if rel not in qml_exempt:
            found += qml_violations(rel, path.read_text("utf-8"))
    checked_rel = {_rel(p, root) for p in surfaces} | {_rel(p, root) for p in chapter_pages}
    return found + coverage_violations(root, manifest, checked_rel)


def check_design(root: Path, manifest_path: Path) -> dict[str, Any]:
    manifest = json.loads(manifest_path.read_text("utf-8"))
    errors = validate_manifest(manifest, root)
    if errors:
        return {"ok": False, "errors": errors, "violations": [], "pending": [], "stale_pending": []}
    violations = collect(root, manifest)
    allowance = Counter((e["path"], e["rule"], d) for e in manifest["pending"] for d in e["details"])
    tasks = {(e["path"], e["rule"]): e["task"] for e in manifest["pending"]}
    used: Counter = Counter()
    unlisted, tracked = [], []
    for item in violations:
        key = (item["path"], item["rule"], item["detail"])
        if used[key] < allowance[key]:
            used[key] += 1
            tracked.append(item | {"task": tasks[key[:2]]})
        else:
            unlisted.append(item)
    stale = [
        {"path": p, "rule": r, "task": tasks[(p, r)], "detail": d}
        for (p, r, d), n in sorted(allowance.items()) for _ in range(n - used[(p, r, d)])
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
