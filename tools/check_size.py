#!/usr/bin/env python3
"""Deterministic 64 KiB functional module size and manifest gate."""

from __future__ import annotations

import argparse
import gzip
import json
import os
import re
import stat
import subprocess
import sys
import zipfile
from pathlib import Path
from typing import Any

MAX_BYTES = 65536
MODULE_ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")
EXEMPT_CATEGORIES = {
    "reference_library",
    "documentation",
    "lockfile",
    "reference_metadata",
    "repository_metadata",
    "upstream",
}
CODE_EXTS = {
    ".py",
    ".sh",
    ".bash",
    ".zsh",
    ".nix",
    ".qml",
    ".js",
    ".ts",
    ".c",
    ".h",
    ".cpp",
    ".hpp",
    ".rs",
    ".go",
    ".glsl",
    ".frag",
    ".vert",
    ".comp",
}


def _match_prefix(rel: str, pattern: str) -> bool:
    if pattern.endswith("/"):
        return rel.startswith(pattern)
    return rel == pattern


def _git_files(root: Path, mode: str) -> dict[str, int] | None:
    if not (root / ".git").exists():
        return None
    if mode == "head":
        proc = subprocess.run(
            ["git", "-C", str(root), "ls-tree", "-rlz", "HEAD"],
            capture_output=True,
            check=False,
        )
        if proc.returncode != 0:
            raise RuntimeError(proc.stderr.decode("utf-8", errors="replace"))
        entries: dict[str, int] = {}
        for rec in proc.stdout.split(b"\0"):
            if not rec:
                continue
            meta, path_b = rec.split(b"\t", 1)
            parts = meta.decode("utf-8").split()
            entries[path_b.decode("utf-8")] = int(parts[3])
        return entries

    proc = subprocess.run(
        ["git", "-C", str(root), "ls-files", "-co", "--exclude-standard", "-z"],
        capture_output=True,
        check=False,
    )
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr.decode("utf-8", errors="replace"))
    entries = {}
    for path_b in proc.stdout.split(b"\0"):
        if not path_b:
            continue
        rel = path_b.decode("utf-8")
        full = root / rel
        if full.exists() or full.is_symlink():
            entries[rel] = full.lstat().st_size if full.is_symlink() else full.stat().st_size
    return entries


def _walk_files(root: Path) -> dict[str, int]:
    entries: dict[str, int] = {}
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d != ".git"]
        for name in filenames:
            full = Path(dirpath) / name
            rel = full.relative_to(root).as_posix()
            entries[rel] = full.lstat().st_size if full.is_symlink() else full.stat().st_size
    return entries


def _resolve_payload_size(root: Path, rel: str, mode: str, head_sizes: dict[str, int]) -> int:
    if mode == "head":
        return head_sizes[rel]
    target = root / rel
    if target.is_symlink():
        resolved = target.resolve(strict=True)
        root_real = root.resolve(strict=True)
        try:
            resolved.relative_to(root_real)
        except ValueError as exc:
            raise ValueError(f"Symlink escapes checkout: {rel} -> {resolved}") from exc
        if resolved.is_dir():
            raise ValueError(f"Symlink points to directory: {rel}")
        return resolved.stat().st_size
    return target.stat().st_size


def _validate_manifest_schema(manifest: Any) -> list[str]:
    errors: list[str] = []
    if not isinstance(manifest, dict):
        return ["Manifest root must be a JSON object"]
    required_top = {"version", "modules", "exemptions", "asset_budgets"}
    if set(manifest.keys()) != required_top:
        errors.append(f"Manifest keys must be {sorted(required_top)}")
    if manifest.get("version") != 1:
        errors.append("Manifest version must be 1")
    if not isinstance(manifest.get("modules"), list):
        errors.append("Manifest modules must be a list")
    if not isinstance(manifest.get("exemptions"), list):
        errors.append("Manifest exemptions must be a list")
    if not isinstance(manifest.get("asset_budgets"), list):
        errors.append("Manifest asset_budgets must be a list")
    if errors:
        return errors

    seen_ids: set[str] = set()
    for mod in manifest["modules"]:
        if not isinstance(mod, dict):
            errors.append("Module entry must be an object")
            continue
        req = {"id", "responsibility", "interface", "tests", "source", "dependencies", "outputs"}
        if set(mod.keys()) != req:
            errors.append(f"Module {mod.get('id')} has invalid keys")
            continue
        mid = mod["id"]
        if not isinstance(mid, str) or not MODULE_ID_RE.match(mid):
            errors.append(f"Invalid module id: {mid!r}")
        if mid in seen_ids:
            errors.append(f"Duplicate module id: {mid}")
        seen_ids.add(mid)
        if not isinstance(mod["source"], list) or not mod["source"]:
            errors.append(f"Module {mid} must declare at least one source path")
        if not isinstance(mod["tests"], list) or not mod["tests"]:
            errors.append(f"Module {mid} must declare at least one test path")
        deps = mod["dependencies"]
        if not isinstance(deps, dict) or set(deps.keys()) != {"first_party", "upstream"}:
            errors.append(f"Module {mid} dependencies must have first_party and upstream")

    for ex in manifest["exemptions"]:
        if not isinstance(ex, dict) or set(ex.keys()) != {"path", "category", "reason"}:
            errors.append("Invalid exemption entry")
        elif ex["category"] not in EXEMPT_CATEGORIES:
            errors.append(f"Invalid exemption category: {ex['category']}")

    for ab in manifest["asset_budgets"]:
        if not isinstance(ab, dict) or set(ab.keys()) != {"category", "paths", "maximum_bytes"}:
            errors.append("Invalid asset_budgets entry")
        elif not isinstance(ab["maximum_bytes"], int) or ab["maximum_bytes"] < 0:
            errors.append(f"Invalid maximum_bytes for asset category {ab.get('category')}")
    return errors


def _detect_cycles(modules_by_id: dict[str, dict[str, Any]]) -> list[str]:
    errors: list[str] = []
    state: dict[str, int] = {}

    def dfs(mid: str, stack: list[str]) -> None:
        st = state.get(mid, 0)
        if st == 1:
            errors.append(f"Dependency cycle detected: {' -> '.join(stack + [mid])}")
            return
        if st == 2:
            return
        state[mid] = 1
        for dep in modules_by_id[mid]["dependencies"]["first_party"]:
            if dep not in modules_by_id:
                errors.append(f"Module {mid} references unknown first_party dependency {dep}")
            else:
                dfs(dep, stack + [mid])
        state[mid] = 2

    for mid in modules_by_id:
        if state.get(mid, 0) == 0:
            dfs(mid, [])
    return errors


def _measure_uncompressed_path(path: Path) -> int:
    if not path.exists():
        raise FileNotFoundError(f"Declared output path missing: {path}")
    suffix = path.suffix.lower()
    if suffix == ".gz":
        with gzip.open(path, "rb") as fh:
            return len(fh.read())
    if suffix == ".zip":
        total = 0
        with zipfile.ZipFile(path, "r") as zf:
            for info in zf.infolist():
                with zf.open(info, "r") as member:
                    total += len(member.read())
        return total
    return path.stat().st_size


def _evaluate_outputs(
    root: Path,
    modules: list[dict[str, Any]],
    outputs_data: dict[str, Any],
) -> tuple[dict[str, list[dict[str, Any]]], list[str]]:
    errors: list[str] = []
    report: dict[str, list[dict[str, Any]]] = {}
    for mod in modules:
        mid = mod["id"]
        declared_outputs = mod["outputs"]
        provided = outputs_data.get(mid, [])
        if declared_outputs and not provided:
            errors.append(f"Module {mid} declares outputs but none were measured")
            continue
        if len(provided) != len(declared_outputs) and declared_outputs:
            errors.append(f"Module {mid} output variant count mismatch")
        variants_rep: list[dict[str, Any]] = []
        for idx, item in enumerate(provided):
            variant = item.get("variant", f"variant-{idx}")
            declared_dir = item.get("declared_dir")
            all_paths: list[str] = []
            for key in ("generated_config", "generated_implementation", "executables", "other_deployment"):
                all_paths.extend(item.get(key, []))
            total_bytes = 0
            exec_sizes: dict[str, int] = {}
            for p_str in all_paths:
                p = Path(p_str) if Path(p_str).is_absolute() else (root / p_str)
                try:
                    sz = _measure_uncompressed_path(p)
                except (OSError, zipfile.BadZipFile, EOFError) as exc:
                    errors.append(f"Module {mid} ({variant}) output error: {exc}")
                    sz = 0
                total_bytes += sz
                if p_str in item.get("executables", []):
                    exec_sizes[p_str] = sz
                    if sz > MAX_BYTES:
                        errors.append(
                            f"Module {mid} ({variant}) executable {p_str} exceeds {MAX_BYTES} bytes: {sz}"
                        )
            if total_bytes > MAX_BYTES:
                errors.append(
                    f"Module {mid} ({variant}) total deployment bytes {total_bytes} exceeds {MAX_BYTES}"
                )
            if declared_dir:
                dpath = Path(declared_dir) if Path(declared_dir).is_absolute() else (root / declared_dir)
                if dpath.is_dir():
                    declared_set = {
                        (Path(p_str) if Path(p_str).is_absolute() else (root / p_str)).resolve()
                        for p_str in all_paths
                    }
                    for dp, _, fns in os.walk(dpath):
                        for fn in fns:
                            fp = (Path(dp) / fn).resolve()
                            if fp not in declared_set:
                                errors.append(f"Module {mid} ({variant}) undeclared output file: {fp}")
            variants_rep.append(
                {"variant": variant, "total_bytes": total_bytes, "executables": exec_sizes}
            )
        report[mid] = variants_rep
    return report, errors


def check_size(
    root: Path,
    manifest_path: Path | None = None,
    mode: str = "working",
    outputs_json: Path | None = None,
    baseline_path: Path | None = None,
) -> dict[str, Any]:
    root = root.resolve()
    mpath = manifest_path or (root / "docs" / "engineering" / "functional-modules.json")
    manifest = json.loads(mpath.read_text(encoding="utf-8"))
    errors = _validate_manifest_schema(manifest)
    if errors:
        return {"ok": False, "errors": errors}

    files = _git_files(root, mode)
    if files is None:
        files = _walk_files(root)

    modules = manifest["modules"]
    exemptions = manifest["exemptions"]
    asset_budgets = manifest["asset_budgets"]
    modules_by_id = {m["id"]: m for m in modules}
    errors.extend(_detect_cycles(modules_by_id))

    ref_prefixes = [ex["path"] for ex in exemptions if ex["category"] == "reference_library"]
    non_ref_exemptions = [ex for ex in exemptions if ex["category"] != "reference_library"]

    path_owners: dict[str, list[str]] = {}
    for mod in modules:
        mid = mod["id"]
        for p in mod["source"] + mod["tests"]:
            if p not in files:
                errors.append(f"Module {mid} declares missing path: {p}")
            else:
                path_owners.setdefault(p, []).append(mid)

    for p, owners in path_owners.items():
        if len(owners) > 1:
            errors.append(f"Multiply owned path {p}: {owners}")

    asset_matched: dict[str, int] = {ab["category"]: 0 for ab in asset_budgets}
    ref_library_bytes = 0
    ref_library_count = 0

    for rel, raw_sz in files.items():
        if any(_match_prefix(rel, pref) for pref in ref_prefixes):
            ref_library_bytes += raw_sz
            ref_library_count += 1
            continue

        if rel in path_owners:
            continue

        matched_assets = [ab for ab in asset_budgets if any(_match_prefix(rel, p) for p in ab["paths"])]
        if matched_assets:
            sz = _resolve_payload_size(root, rel, mode, files)
            for ab in matched_assets:
                asset_matched[ab["category"]] += sz
            continue

        matched_ex = [ex for ex in non_ref_exemptions if _match_prefix(rel, ex["path"])]
        if matched_ex:
            ex_cat = matched_ex[0]["category"]
            if ex_cat in {"documentation", "repository_metadata"}:
                ext = Path(rel).suffix.lower()
                is_exec = False
                if mode == "working" and (root / rel).is_file():
                    is_exec = bool((root / rel).stat().st_mode & (stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH))
                if ext in CODE_EXTS or is_exec:
                    errors.append(
                        f"Disguised implementation/executable under {ex_cat} exemption: {rel}"
                    )
            continue

        errors.append(f"Unclassified file in checkout: {rel}")

    module_results: dict[str, dict[str, Any]] = {}
    for mod in modules:
        mid = mod["id"]
        src_bytes = 0
        test_bytes = 0
        for p in mod["source"]:
            if p in files:
                try:
                    src_bytes += _resolve_payload_size(root, p, mode, files)
                except (OSError, ValueError) as exc:
                    errors.append(str(exc))
        for p in mod["tests"]:
            if p in files:
                try:
                    test_bytes += _resolve_payload_size(root, p, mode, files)
                except (OSError, ValueError) as exc:
                    errors.append(str(exc))
        if src_bytes > MAX_BYTES:
            errors.append(f"Module {mid} authored source {src_bytes} exceeds {MAX_BYTES} bytes")
        module_results[mid] = {
            "source_bytes": src_bytes,
            "test_bytes": test_bytes,
            "source_files": len(mod["source"]),
        }

    for mid in module_results:
        visited: set[str] = set()
        stack = [mid]
        while stack:
            cur = stack.pop()
            if cur in visited or cur not in modules_by_id:
                continue
            visited.add(cur)
            stack.extend(modules_by_id[cur]["dependencies"]["first_party"])
        closure_bytes = sum(module_results[d]["source_bytes"] for d in visited if d in module_results)
        module_results[mid]["transitive_closure_bytes"] = closure_bytes
        module_results[mid]["transitive_modules"] = sorted(visited)
        for dep in visited:
            if dep != mid and dep in module_results and module_results[dep]["source_bytes"] > MAX_BYTES:
                errors.append(f"Module {mid} depends on oversized module {dep}")

    for ab in asset_budgets:
        cat = ab["category"]
        used = asset_matched[cat]
        if used > ab["maximum_bytes"]:
            errors.append(f"Asset category {cat} uses {used} bytes > budget {ab['maximum_bytes']}")

    outputs_report: dict[str, Any] = {}
    if outputs_json:
        odata = json.loads(outputs_json.read_text(encoding="utf-8"))
        outputs_report, out_errs = _evaluate_outputs(root, modules, odata)
        errors.extend(out_errs)

    aggregate_source = sum(v["source_bytes"] for v in module_results.values())
    aggregate_tests = sum(v["test_bytes"] for v in module_results.values())
    delta: dict[str, Any] | None = None
    if baseline_path and baseline_path.exists():
        bdata = json.loads(baseline_path.read_text(encoding="utf-8"))
        delta = {
            "aggregate_source_delta": aggregate_source - int(bdata.get("aggregate_source_bytes", 0)),
            "module_count_delta": len(modules) - int(bdata.get("module_count", 0)),
        }

    return {
        "ok": not errors,
        "mode": mode,
        "max_bytes": MAX_BYTES,
        "aggregate_source_bytes": aggregate_source,
        "aggregate_test_bytes": aggregate_tests,
        "module_count": len(modules),
        "modules": module_results,
        "outputs": outputs_report,
        "asset_budgets": asset_matched,
        "exempt_reference_library": {"files": ref_library_count, "bytes": ref_library_bytes},
        "baseline_delta": delta,
        "errors": errors,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate 64 KiB functional module size constraints.")
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--manifest", type=Path, default=None)
    parser.add_argument("--mode", choices=["working", "head"], default="working")
    parser.add_argument("--outputs-json", type=Path, default=None)
    parser.add_argument("--baseline", type=Path, default=None)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    result = check_size(
        root=args.root,
        manifest_path=args.manifest,
        mode=args.mode,
        outputs_json=args.outputs_json,
        baseline_path=args.baseline,
    )
    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
    else:
        print(
            f"size-gate: ok={result['ok']} modules={result.get('module_count', 0)} "
            f"aggregate_source={result.get('aggregate_source_bytes', 0)}B"
        )
        for mid, info in sorted(result.get("modules", {}).items()):
            print(
                f"  {mid}: source={info['source_bytes']}B "
                f"tests={info['test_bytes']}B closure={info['transitive_closure_bytes']}B"
            )
        for err in result.get("errors", []):
            print(f"ERROR: {err}", file=sys.stderr)
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
