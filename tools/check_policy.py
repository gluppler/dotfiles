#!/usr/bin/env python3
"""Deterministic policy gate: no-comments, compositor, spec, KH discovery, worktrees."""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import re
import subprocess
import sys
import tokenize
from pathlib import Path
from typing import Any

DEPLOYMENT_DIRS = (
    "modules",
    "hosts",
    "config",
    "templates",
    "profiles",
    "theme",
    "desktop",
    "pkgs",
    "overlays",
    "lib",
    "scripts",
    "home",
    "quickshell",
)
IMPL_DIRS = ("dev", "tools", "tests", *DEPLOYMENT_DIRS)
NIX_ACTIVE_DIRS = (
    *DEPLOYMENT_DIRS,
    "tests/fixtures",
    "dev/tests/fixtures",
    "dev/nixos-checks.nix",
    "dev/shells.nix",
    "tools",
)
VALID_ONLY = {"comments", "compositor", "spec", "kingdom-hearts", "worktrees", "local-state"}
LOCAL_HARNESS_DIRS = (".agents", ".claude", ".codex", ".gemini", ".herdr")
HYPRLAND_RE = re.compile(
    r"\b(hyprland|hyprpaper|hyprlock|hypridle|hyprpolkitagent|xdg-desktop-portal-hyprland|hyprctl|hyprpm|hyprcursor|HYPRLAND_INSTANCE_SIGNATURE)\b",
    re.IGNORECASE,
)
RETIRED_MANGO_RE = re.compile(r"\b(mangowm|mangowc|mmsg)\b", re.IGNORECASE)
PROTOTYPE_SHELL_RE = re.compile(r"\bkh-(native-shell|shell(?:-ctl)?|greeter)\b")
ACTIVE_DESKTOP_SPECS = (
    "docs/proposal/architecture-proposal.md",
    "docs/proposal/kingdom-hearts-interaction-architecture.md",
    "docs/proposal/kingdom-hearts-visual-design.md",
    "docs/engineering/resources.md",
)
LICENSE_PREFIXES = (
    "SPDX-License-Identifier:",
    "Copyright",
)
ALLOWED_DIRECTIVES = LICENSE_PREFIXES + (
    "noqa",
    "type:",
    "pylint:",
    "pyright:",
    "fmt:",
    "shellcheck",
    "nixfmt",
)
QUICKSHELL_RENDER_HEADER = re.compile(
    r"//@ pragma DefaultEnv QSG_ATLAS_WIDTH = ([1-9][0-9]{0,3})\n"
    r"//@ pragma DefaultEnv QSG_ATLAS_HEIGHT = \1\n"
    r"//@ pragma DefaultEnv QSG_NO_DEPTH_BUFFER = 1\n"
    r"//@ pragma DefaultEnv QSG_NO_STENCIL_BUFFER = 1\n"
)
LUA_FORMAT_DIRECTIVES = {"stylua: ignore", "stylua: ignore start", "stylua: ignore end"}
LUA_TOKEN_RE = re.compile(
    r"""
    \A\ufeff?\#![^\n]*
    | (?P<block_comment>--)?\[(?P<level>=*)\[
    | (?P<line_comment>--[^\n]*)
    | '(?:\\[\s\S]|[^'\\])*'
    | "(?:\\[\s\S]|[^"\\])*"
    """,
    re.VERBOSE,
)


def _is_allowed_comment(text: str, line_no: int) -> bool:
    stripped = text.strip()
    if line_no == 1 and stripped.startswith("#!"):
        return True
    body = stripped
    if body.startswith("//"):
        body = body[2:].lstrip()
    elif body.startswith("/*"):
        body = body[2:].lstrip()
    elif body.startswith("#"):
        body = body[1:].lstrip()
    return any(body.startswith(tok) for tok in ALLOWED_DIRECTIVES)


def _check_python_comments(path: Path, rel: str) -> list[str]:
    violations: list[str] = []
    src = path.read_text(encoding="utf-8")
    try:
        tokens = tokenize.generate_tokens(io.StringIO(src).readline)
        for tok_type, tok_str, start, _, _ in tokens:
            if tok_type == tokenize.COMMENT:
                if not _is_allowed_comment(tok_str, start[0]):
                    violations.append(f"{rel}:{start[0]}: prohibited comment: {tok_str.strip()}")
    except tokenize.TokenError as exc:
        violations.append(f"{rel}: tokenize error: {exc}")
    return violations


def _is_rust_lifetime(src: str, idx: int) -> bool:
    if idx + 1 >= len(src):
        return False
    nxt = src[idx + 1]
    if not (nxt.isalpha() or nxt == "_"):
        return False
    if idx + 2 < len(src) and src[idx + 2] == "'":
        return False
    return True


def _scan_generic_comments(src: str, rel: str, mode: str) -> list[str]:
    violations: list[str] = []
    i = 0
    n = len(src)
    line = 1
    if rel == "config/quickshell/shell.qml" and (header := QUICKSHELL_RENDER_HEADER.match(src)):
        i = header.end()
        line += header.group().count("\n")
    in_sq = False
    in_dq = False
    in_nix_ml = False
    in_bt = False
    while i < n:
        ch = src[i]
        nxt = src[i : i + 2]
        if ch == "\n":
            line += 1
            i += 1
            continue
        if in_sq:
            if ch == "\\" and mode not in {"nix", "hash"}:
                if i + 1 < n and src[i + 1] == "\n":
                    line += 1
                i += 2
                continue
            if ch == "'":
                in_sq = False
            i += 1
            continue
        if in_dq:
            if ch == "\\":
                if i + 1 < n and src[i + 1] == "\n":
                    line += 1
                i += 2
                continue
            if ch == '"':
                in_dq = False
            i += 1
            continue
        if in_nix_ml:
            if src[i : i + 3] in {"'''", "''$"}:
                i += 3
                continue
            if nxt == "''":
                if i + 2 < n and src[i + 2] == "\\":
                    if i + 3 < n and src[i + 3] == "\n":
                        line += 1
                    i += 4
                    continue
                in_nix_ml = False
                i += 2
                continue
            i += 1
            continue
        if in_bt:
            if ch == "\\":
                if i + 1 < n and src[i + 1] == "\n":
                    line += 1
                i += 2
                continue
            if ch == "`":
                in_bt = False
            i += 1
            continue

        if mode == "hash" and ch == "\\":
            if i + 1 < n and src[i + 1] == "\n":
                line += 1
            i += 2
            continue
        if mode == "nix" and nxt == "''":
            in_nix_ml = True
            i += 2
            continue
        if ch == "'" and mode != "nix":
            if mode == "rust" and _is_rust_lifetime(src, i):
                i += 1
                continue
            in_sq = True
            i += 1
            continue
        if ch == '"':
            in_dq = True
            i += 1
            continue
        if ch == "`" and mode in {"c_like", "rust"}:
            in_bt = True
            i += 1
            continue

        if mode in {"hash", "nix"} and ch == "#":
            if mode == "hash" and i > 0 and src[i - 1] not in " \t\n;|(&":
                i += 1
                continue
            end = src.find("\n", i)
            end = n if end == -1 else end
            comment = src[i:end]
            if not _is_allowed_comment(comment, line):
                violations.append(f"{rel}:{line}: prohibited comment: {comment.strip()}")
            i = end
            continue
        if mode in {"c_like", "rust"} and nxt == "//":
            end = src.find("\n", i)
            end = n if end == -1 else end
            comment = src[i:end]
            if not _is_allowed_comment(comment, line):
                violations.append(f"{rel}:{line}: prohibited comment: {comment.strip()}")
            i = end
            continue
        if mode in {"c_like", "rust", "nix"} and nxt == "/*":
            end = src.find("*/", i + 2)
            end = n if end == -1 else end + 2
            comment = src[i:end]
            if not _is_allowed_comment(comment, line):
                violations.append(f"{rel}:{line}: prohibited block comment")
            line += comment.count("\n")
            i = end
            continue
        i += 1
    return violations


def _scan_lua_comments(src: str, rel: str) -> list[str]:
    violations: list[str] = []
    offset = 0
    line = 1
    while (token := LUA_TOKEN_RE.search(src, offset)) is not None:
        line += src.count("\n", offset, token.start())
        offset = token.end()
        if (level := token["level"]) is not None:
            closer = f"]{level}]"
            close_at = src.find(closer, offset)
            if close_at == -1:
                close_at = len(src)
            if token["block_comment"] and not src[offset:close_at].lstrip().startswith(LICENSE_PREFIXES):
                violations.append(f"{rel}:{line}: prohibited block comment")
            offset = min(close_at + len(closer), len(src))
        elif (comment := token["line_comment"]) is not None:
            body = comment[2:].strip()
            if not body.startswith(LICENSE_PREFIXES) and body not in LUA_FORMAT_DIRECTIVES:
                violations.append(f"{rel}:{line}: prohibited comment: {comment.strip()}")
        line += src.count("\n", token.start(), offset)
    return violations


def _iter_impl_files(root: Path, paths: tuple[str, ...]) -> list[Path]:
    files: list[Path] = []
    for p in sorted(root.iterdir()):
        if p.is_file() and p.suffix.lower() in {".py", ".sh", ".nix", ".lua"}:
            files.append(p)
    for rel in paths:
        base = root / rel
        if base.is_file():
            files.append(base)
        elif base.is_dir():
            for p in sorted(base.rglob("*")):
                if p.is_file() and "__pycache__" not in p.parts and p.suffix.lower() != ".pyc":
                    files.append(p)
    return files


def check_no_comments(root: Path) -> list[str]:
    violations: list[str] = []
    for p in _iter_impl_files(root, IMPL_DIRS):
        rel = p.relative_to(root).as_posix()
        ext = p.suffix.lower()
        if ext == ".py":
            violations.extend(_check_python_comments(p, rel))
        elif ext in {".sh", ".bash", ".zsh"}:
            violations.extend(_scan_generic_comments(p.read_text(encoding="utf-8"), rel, "hash"))
        elif ext == ".nix":
            violations.extend(_scan_generic_comments(p.read_text(encoding="utf-8"), rel, "nix"))
        elif ext == ".rs":
            violations.extend(_scan_generic_comments(p.read_text(encoding="utf-8"), rel, "rust"))
        elif ext == ".lua":
            violations.extend(_scan_lua_comments(p.read_text(encoding="utf-8"), rel))
        elif ext in {".qml", ".js", ".ts", ".c", ".h", ".cpp", ".hpp", ".go", ".glsl", ".frag", ".vert", ".comp"}:
            violations.extend(_scan_generic_comments(p.read_text(encoding="utf-8"), rel, "c_like"))
    return violations


def check_compositor_compliance(root: Path) -> list[str]:
    violations: list[str] = []
    for p in _iter_impl_files(root, NIX_ACTIVE_DIRS):
        relative = p.relative_to(root)
        rel = relative.as_posix()
        if rel == "tools/check_policy.py":
            continue
        deployment = p.suffix == ".nix" and (p.parent == root or relative.parts[0] in DEPLOYMENT_DIRS)
        for idx, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            if HYPRLAND_RE.search(line):
                violations.append(f"{rel}:{idx}: obsolete Hyprland reference in active code")
            if RETIRED_MANGO_RE.search(line):
                violations.append(f"{rel}:{idx}: retired MangoWM reference in active code")
            if deployment and PROTOTYPE_SHELL_RE.search(line):
                violations.append(f"{rel}:{idx}: use Quickshell and the SDDM greeter in desktop deployment")

    for rel in ACTIVE_DESKTOP_SPECS:
        spec = root / rel
        if spec.is_file():
            for idx, line in enumerate(spec.read_text(encoding="utf-8").splitlines(), 1):
                if RETIRED_MANGO_RE.search(line):
                    violations.append(f"{rel}:{idx}: retired MangoWM reference in active specification")

    prop = root / "docs" / "proposal" / "architecture-proposal.md"
    if prop.is_file():
        for idx, line in enumerate(prop.read_text(encoding="utf-8").splitlines(), 1):
            if line.startswith("|") and HYPRLAND_RE.search(line):
                low = line.lower()
                if "superseded" not in low and "historical" not in low and "ruled out" not in low:
                    violations.append(f"docs/proposal/architecture-proposal.md:{idx}: active Hyprland table row")
    return violations


def check_spec(root: Path, expect_sha256: str | None = None) -> tuple[str | None, list[str]]:
    errors: list[str] = []
    const = root / "docs" / "CONSTITUTION.md"
    if not const.is_file():
        return None, ["Missing canonical docs/CONSTITUTION.md"]
    digest = hashlib.sha256(const.read_bytes()).hexdigest()
    if expect_sha256 is None:
        canonical = subprocess.run(
            ["git", "-C", str(root), "show", "refs/heads/main:docs/CONSTITUTION.md"],
            capture_output=True,
            check=False,
        )
        if canonical.returncode:
            return digest, ["Cannot resolve docs/CONSTITUTION.md at canonical main"]
        expect_sha256 = hashlib.sha256(canonical.stdout).hexdigest()
    if digest != expect_sha256:
        errors.append(f"Specification drift: expected {expect_sha256}, found {digest}")
    forbidden_lead = re.compile(
        r"\b(Claude leads|lead orchestrator|global lead|acting global lead|master agent|parent orchestrator)\b",
        re.IGNORECASE,
    )
    for name in ("AGENTS.md", "CLAUDE.md", "GEMINI.md"):
        ep = root / "dev/agents" / name
        if not ep.is_file():
            errors.append(f"Missing onboarding file: {name}")
            continue
        local = root / name
        if local.is_symlink():
            if local.readlink() != ep.relative_to(root):
                errors.append(f"{name} must link to dev/agents/{name}")
        elif local.exists():
            errors.append(f"{name} shadows dev/agents/{name}")
        text = ep.read_text(encoding="utf-8")
        if "docs/CONSTITUTION.md" not in text:
            errors.append(f"{name} does not reference docs/CONSTITUTION.md")
        for line in text.splitlines():
            if forbidden_lead.search(line):
                low = line.lower()
                if "no permanent" not in low and "not" not in low:
                    errors.append(f"{name} contains prohibited lead-orchestrator claim")
    return digest, errors


def check_kingdom_hearts(root: Path, allow_missing: bool = False) -> tuple[str | None, list[str]]:
    errors: list[str] = []
    gi = root / ".gitignore"
    has_rule = False
    if gi.is_file():
        for line in gi.read_text(encoding="utf-8").splitlines():
            s = line.strip()
            if s in {"/kingdom-hearts/", "kingdom-hearts/", "/kingdom-hearts", "kingdom-hearts"}:
                has_rule = True
                break
    if not has_rule:
        errors.append(".gitignore must exclude /kingdom-hearts/")

    primary = root
    if (root / ".git").exists():
        ls = subprocess.run(
            ["git", "-C", str(root), "ls-files", "kingdom-hearts"],
            capture_output=True,
            text=True,
            check=False,
        )
        if ls.returncode == 0 and ls.stdout.strip():
            errors.append("kingdom-hearts files must not be tracked in Git")
        wt = subprocess.run(
            ["git", "-C", str(root), "worktree", "list", "--porcelain"],
            capture_output=True,
            text=True,
            check=False,
        )
        if wt.returncode == 0:
            for line in wt.stdout.splitlines():
                if line.startswith("worktree "):
                    primary = Path(line.split(" ", 1)[1].strip())
                    break

    kh_dir = primary / "kingdom-hearts"
    if not kh_dir.is_dir():
        if not allow_missing:
            errors.append(f"kingdom-hearts directory not found at primary worktree: {kh_dir}")
        return str(kh_dir), errors
    return str(kh_dir), errors


def check_worktrees(root: Path) -> tuple[list[dict[str, Any]], list[str]]:
    errors: list[str] = []
    info: list[dict[str, Any]] = []
    if not (root / ".git").exists():
        return info, ["Not a Git repository; cannot check worktrees"]
    main_ref = subprocess.run(
        ["git", "-C", str(root), "rev-parse", "--verify", "main"],
        capture_output=True,
        text=True,
        check=False,
    )
    if main_ref.returncode != 0:
        return info, ["Missing canonical 'main' branch ref"]
    wt = subprocess.run(
        ["git", "-C", str(root), "worktree", "list", "--porcelain"],
        capture_output=True,
        text=True,
        check=False,
    )
    if wt.returncode != 0:
        return info, [f"git worktree list failed: {wt.stderr.strip()}"]
    current: dict[str, Any] = {}
    for line in wt.stdout.splitlines() + [""]:
        if not line:
            if current:
                head = current.get("head")
                if head:
                    anc = subprocess.run(
                        ["git", "-C", str(root), "merge-base", "--is-ancestor", head, "main"],
                        capture_output=True,
                        check=False,
                    )
                    current["integrated_in_main"] = anc.returncode == 0
                    if anc.returncode != 0:
                        errors.append(
                            f"Worktree {current.get('worktree')} ({current.get('branch')}) has unintegrated commit {head}"
                        )
                info.append(current)
                current = {}
        elif line.startswith("worktree "):
            current["worktree"] = line.split(" ", 1)[1].strip()
        elif line.startswith("HEAD "):
            current["head"] = line.split(" ", 1)[1].strip()
        elif line.startswith("branch "):
            current["branch"] = line.split(" ", 1)[1].strip()
    return info, errors


def check_local_harness_state(root: Path) -> list[str]:
    if not (root / ".git").exists():
        return []
    result = subprocess.run(
        ["git", "-C", str(root), "ls-files", "-z", "--", *LOCAL_HARNESS_DIRS],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode:
        return ["Cannot check whether local harness settings are tracked"]
    return [
        f"{path}: keep harness settings local and remove this path from Git"
        for path in result.stdout.split("\0") if path
    ]


def run_policy_checks(
    root: Path,
    only: set[str] | None = None,
    expect_spec_sha256: str | None = None,
    allow_missing_local_assets: bool = False,
    check_wt: bool = False,
) -> dict[str, Any]:
    root = root.resolve()
    selected = only or {"comments", "compositor", "spec", "kingdom-hearts", "local-state"}
    unknown = selected - VALID_ONLY
    if unknown:
        return {
            "ok": False,
            "spec_sha256": None,
            "kingdom_hearts_path": None,
            "worktrees": [],
            "errors": [f"Unknown --only checks: {sorted(unknown)}"],
        }
    errors: list[str] = []
    spec_sha256: str | None = None
    kh_path: str | None = None
    wt_info: list[dict[str, Any]] = []

    if "comments" in selected:
        errors.extend(check_no_comments(root))
    if "compositor" in selected:
        errors.extend(check_compositor_compliance(root))
    if "spec" in selected:
        spec_sha256, spec_errs = check_spec(root, expect_spec_sha256)
        errors.extend(spec_errs)
    if "kingdom-hearts" in selected:
        kh_path, kh_errs = check_kingdom_hearts(root, allow_missing_local_assets)
        errors.extend(kh_errs)
    if "local-state" in selected:
        errors.extend(check_local_harness_state(root))
    if check_wt or "worktrees" in selected:
        wt_info, wt_errs = check_worktrees(root)
        errors.extend(wt_errs)

    return {
        "ok": not errors,
        "spec_sha256": spec_sha256,
        "kingdom_hearts_path": kh_path,
        "worktrees": wt_info,
        "errors": errors,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate repository policy gates.")
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--only", type=str, default=None)
    parser.add_argument("--expect-spec-sha256", type=str, default=None)
    parser.add_argument("--allow-missing-local-assets", action="store_true")
    parser.add_argument("--check-worktrees", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    only = {s.strip() for s in args.only.split(",") if s.strip()} if args.only else None
    result = run_policy_checks(
        root=args.root,
        only=only,
        expect_spec_sha256=args.expect_spec_sha256,
        allow_missing_local_assets=args.allow_missing_local_assets,
        check_wt=args.check_worktrees,
    )
    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
    else:
        print(
            f"policy-gate: ok={result['ok']} spec_sha256={result.get('spec_sha256')} "
            f"kh={result.get('kingdom_hearts_path')}"
        )
        for err in result["errors"]:
            print(f"ERROR: {err}", file=sys.stderr)
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
