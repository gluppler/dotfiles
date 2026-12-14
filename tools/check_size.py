#!/usr/bin/env python3
"""Deterministic 64 KiB functional module size and manifest gate."""

from __future__ import annotations

import argparse
import bz2
import gzip
import hashlib
import io
import json
import lzma
import os
import posixpath
import re
import stat
import subprocess
import sys
import zipfile
import zlib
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


def _git_files(root: Path, mode: str, tree: str = "HEAD") -> dict[str, dict[str, Any]] | None:
    if not (root / ".git").exists():
        return None
    if mode == "head":
        proc = subprocess.run(
            ["git", "-C", str(root), "ls-tree", "-rlz", tree],
            capture_output=True,
            check=False,
        )
        if proc.returncode != 0:
            raise RuntimeError(proc.stderr.decode("utf-8", errors="replace"))
        entries: dict[str, dict[str, Any]] = {}
        for rec in proc.stdout.split(b"\0"):
            if not rec:
                continue
            meta, path_b = rec.split(b"\t", 1)
            parts = meta.decode("utf-8").split()
            git_mode, git_type, oid, size_str = parts[0], parts[1], parts[2], parts[3]
            entries[path_b.decode("utf-8")] = {
                "mode": git_mode,
                "type": git_type,
                "oid": oid,
                "size": None if size_str == "-" else int(size_str),
            }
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
            st = full.lstat() if full.is_symlink() else full.stat()
            entries[rel] = {
                "mode": "120000" if full.is_symlink() else ("100755" if (st.st_mode & stat.S_IXUSR) else "100644"),
                "type": "blob",
                "oid": None,
                "size": st.st_size,
            }
    return entries


def _matches_reference_blob(
    path: Path, entry: dict[str, Any], baseline: dict[str, Any]
) -> bool:
    if entry["mode"] != baseline["mode"] or entry["size"] != baseline["size"]:
        return False
    oid = baseline["oid"]
    if entry["oid"] is not None:
        return entry["oid"] == oid
    payload = os.fsencode(os.readlink(path)) if path.is_symlink() else path.read_bytes()
    digest = hashlib.new("sha1" if len(oid) == 40 else "sha256")
    digest.update(f"blob {len(payload)}\0".encode())
    digest.update(payload)
    return digest.hexdigest() == oid


def _walk_files(root: Path) -> dict[str, dict[str, Any]]:
    entries: dict[str, dict[str, Any]] = {}
    for dirpath, dirnames, filenames in os.walk(root):
        kept_dirs: list[str] = []
        for d in dirnames:
            if d == ".git":
                continue
            full_d = Path(dirpath) / d
            if full_d.is_symlink():
                rel_d = full_d.relative_to(root).as_posix()
                entries[rel_d] = {
                    "mode": "120000",
                    "type": "blob",
                    "oid": None,
                    "size": full_d.lstat().st_size,
                }
            else:
                kept_dirs.append(d)
        dirnames[:] = kept_dirs
        for name in filenames:
            full = Path(dirpath) / name
            rel = full.relative_to(root).as_posix()
            st = full.lstat() if full.is_symlink() else full.stat()
            entries[rel] = {
                "mode": "120000" if full.is_symlink() else ("100755" if (st.st_mode & stat.S_IXUSR) else "100644"),
                "type": "blob",
                "oid": None,
                "size": st.st_size,
            }
    return entries


def _bounded_read(stream: io.BufferedIOBase, limit: int = MAX_BYTES + 1) -> int:
    total = 0
    while total < limit:
        chunk = stream.read(min(16384, limit - total))
        if not chunk:
            break
        total += len(chunk)
    return total


def _measure_uncompressed_bytes(raw: bytes, suffix: str) -> int:
    if suffix == ".gz":
        with gzip.GzipFile(fileobj=io.BytesIO(raw), mode="rb") as fh:
            return _bounded_read(fh)
    if suffix == ".bz2":
        with bz2.BZ2File(io.BytesIO(raw), mode="rb") as fh:
            return _bounded_read(fh)
    if suffix in {".xz", ".lzma"}:
        with lzma.LZMAFile(io.BytesIO(raw), mode="rb") as fh:
            return _bounded_read(fh)
    if suffix == ".zip":
        total = 0
        with zipfile.ZipFile(io.BytesIO(raw), "r") as zf:
            for info in zf.infolist():
                with zf.open(info, "r") as member:
                    total += _bounded_read(member, MAX_BYTES + 1 - total)
                    if total > MAX_BYTES:
                        return total
        return total
    return len(raw)


def _measure_uncompressed_path(path: Path) -> int:
    if not path.exists():
        raise FileNotFoundError(f"Declared output path missing: {path}")
    suffix = path.suffix.lower()
    if suffix in {".gz", ".bz2", ".xz", ".lzma", ".zip"}:
        return _measure_uncompressed_bytes(path.read_bytes(), suffix)
    return path.stat().st_size


def _git_cat_file(root: Path, oid: str) -> bytes:
    proc = subprocess.run(
        ["git", "-C", str(root), "cat-file", "-p", oid],
        capture_output=True,
        check=False,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"git cat-file failed for {oid}")
    return proc.stdout


def _resolve_head_target(rel: str, target: str) -> str:
    if target.startswith("/"):
        raise ValueError(f"Symlink escapes checkout (absolute): {rel} -> {target}")
    parent = posixpath.dirname(rel)
    joined = posixpath.normpath(posixpath.join(parent, target)) if parent else posixpath.normpath(target)
    if joined == ".." or joined.startswith("../"):
        raise ValueError(f"Symlink escapes checkout: {rel} -> {target}")
    return joined


def _resolve_payload_size(
    root: Path,
    rel: str,
    mode: str,
    files: dict[str, dict[str, Any]],
    inflate_compressed: bool = False,
) -> int:
    entry = files[rel]
    if entry["mode"] == "160000":
        raise ValueError(f"Unsupported gitlink/submodule entry: {rel}")

    if mode == "head":
        cur_rel = rel
        seen: set[str] = set()
        while files[cur_rel]["mode"] == "120000":
            if cur_rel in seen:
                raise ValueError(f"Symlink loop in HEAD: {rel}")
            seen.add(cur_rel)
            target_str = _git_cat_file(root, files[cur_rel]["oid"]).decode("utf-8", errors="replace").strip()
            nxt = _resolve_head_target(cur_rel, target_str)
            if nxt not in files:
                raise ValueError(f"Symlink target missing or escapes tree: {rel} -> {nxt}")
            cur_rel = nxt
        cur_entry = files[cur_rel]
        suffix = Path(cur_rel).suffix.lower()
        if inflate_compressed and suffix in {".gz", ".bz2", ".xz", ".lzma", ".zip"}:
            return _measure_uncompressed_bytes(_git_cat_file(root, cur_entry["oid"]), suffix)
        return int(cur_entry["size"])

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
        if inflate_compressed:
            return _measure_uncompressed_path(resolved)
        return resolved.stat().st_size

    if inflate_compressed:
        return _measure_uncompressed_path(target)
    return target.stat().st_size


def _is_str_list(val: Any) -> bool:
    return isinstance(val, list) and all(isinstance(x, str) and bool(x) for x in val)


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
        if not _is_str_list(mod["source"]) or not mod["source"]:
            errors.append(f"Module {mid} must declare non-empty string list for source")
        if not _is_str_list(mod["tests"]) or not mod["tests"]:
            errors.append(f"Module {mid} must declare non-empty string list for tests")
        if not isinstance(mod["outputs"], list):
            errors.append(f"Module {mid} outputs must be a list")
        deps = mod["dependencies"]
        if (
            not isinstance(deps, dict)
            or set(deps.keys()) != {"first_party", "upstream"}
            or not _is_str_list(deps["first_party"])
            or not _is_str_list(deps["upstream"])
        ):
            errors.append(f"Module {mid} dependencies must have string lists first_party and upstream")

    for ex in manifest["exemptions"]:
        if not isinstance(ex, dict) or set(ex.keys()) - {"baseline"} != {"path", "category", "reason"}:
            errors.append("Invalid exemption entry")
        elif not isinstance(ex["path"], str) or not ex["path"]:
            errors.append("Exemption path must be a non-empty string")
        elif ex["category"] not in EXEMPT_CATEGORIES:
            errors.append(f"Invalid exemption category: {ex['category']}")
        elif "baseline" in ex and (
            ex["category"] != "reference_library"
            or not isinstance(ex["baseline"], str)
            or not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", ex["baseline"])
        ):
            errors.append("Exemption baseline must pin a Git commit for a reference library")

    for ab in manifest["asset_budgets"]:
        if not isinstance(ab, dict) or set(ab.keys()) != {"category", "paths", "maximum_bytes"}:
            errors.append("Invalid asset_budgets entry")
        elif not _is_str_list(ab["paths"]) or not ab["paths"]:
            errors.append(f"Asset category {ab.get('category')} paths must be non-empty string list")
        elif not isinstance(ab["maximum_bytes"], int) or isinstance(ab["maximum_bytes"], bool) or ab["maximum_bytes"] < 0:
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
        if declared_outputs:
            decl_variants = [d.get("variant") for d in declared_outputs]
            prov_variants = [p.get("variant") for p in provided]
            if decl_variants != prov_variants:
                errors.append(f"Module {mid} output variants {prov_variants} != declared {decl_variants}")

        variants_rep: list[dict[str, Any]] = []
        for idx, item in enumerate(provided):
            variant = item.get("variant", f"variant-{idx}")
            declared_dir = item.get("declared_dir")
            raw_paths: list[str] = []
            for key in ("generated_config", "generated_implementation", "executables", "other_deployment"):
                raw_paths.extend(item.get(key, []))
            unique_paths = list(dict.fromkeys(raw_paths))
            total_bytes = 0
            exec_sizes: dict[str, int] = {}
            exec_set = set(item.get("executables", []))
            for p_str in unique_paths:
                p = root / Path(p_str)
                try:
                    sz = _measure_uncompressed_path(p)
                except (OSError, zipfile.BadZipFile, EOFError, lzma.LZMAError, zlib.error) as exc:
                    errors.append(f"Module {mid} ({variant}) output error: {exc}")
                    sz = 0
                total_bytes += sz
                if p_str in exec_set:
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
                dpath = root / Path(declared_dir)
                if not dpath.is_dir():
                    errors.append(f"Module {mid} ({variant}) declared_dir missing: {declared_dir}")
                else:
                    declared_set = {(root / Path(p_str)).resolve() for p_str in unique_paths}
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

    reference_exemptions = [ex for ex in exemptions if ex["category"] == "reference_library"]
    reference_trees = {}
    for revision in {ex["baseline"] for ex in reference_exemptions if "baseline" in ex}:
        try:
            tree = _git_files(root, "head", revision)
            if tree is None:
                errors.append(f"Cannot verify reference baseline outside Git: {revision}")
            reference_trees[revision] = tree or {}
        except RuntimeError as exc:
            errors.append(f"Cannot verify reference baseline {revision}: {exc}")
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

    for rel, fmeta in files.items():
        if rel in path_owners:
            continue

        references = [ex for ex in reference_exemptions if _match_prefix(rel, ex["path"])]
        if references:
            if Path(rel).suffix.lower() in CODE_EXTS or fmeta["mode"] in {"100755", "120000"}:
                approved = [reference_trees.get(ex.get("baseline"), {}).get(rel) for ex in references]
                try:
                    if not any(entry and _matches_reference_blob(root / rel, fmeta, entry) for entry in approved):
                        errors.append(f"Unowned implementation under reference library exemption: {rel}")
                        continue
                    if fmeta["mode"] == "120000":
                        _resolve_payload_size(root, rel, mode, files)
                except (OSError, ValueError) as exc:
                    errors.append(str(exc))
                    continue
            ref_library_bytes += int(fmeta["size"] or 0)
            ref_library_count += 1
            continue

        matched_assets = [ab for ab in asset_budgets if any(_match_prefix(rel, p) for p in ab["paths"])]
        if matched_assets:
            try:
                sz = _resolve_payload_size(root, rel, mode, files)
                for ab in matched_assets:
                    asset_matched[ab["category"]] += sz
            except (OSError, ValueError) as exc:
                errors.append(str(exc))
            continue

        matched_ex = [ex for ex in non_ref_exemptions if _match_prefix(rel, ex["path"])]
        if matched_ex:
            ex_cat = matched_ex[0]["category"]
            ext = Path(rel).suffix.lower()
            is_exec = fmeta["mode"] == "100755"
            if fmeta["mode"] == "120000":
                try:
                    _resolve_payload_size(root, rel, mode, files)
                except (OSError, ValueError) as exc:
                    errors.append(str(exc))
            if ex_cat in {"documentation", "repository_metadata", "lockfile", "reference_metadata"}:
                if ext in CODE_EXTS or is_exec:
                    errors.append(
                        f"Disguised implementation/executable under {ex_cat} exemption: {rel}"
                    )
            continue

        errors.append(f"Unclassified file in checkout: {rel}")

    nix_text = "\n".join(
        (_git_cat_file(root, files[rel]["oid"]) if mode == "head" else (root / rel).read_bytes()).decode(
            "utf-8", errors="replace"
        )
        for rel in sorted(f for f in files if f.endswith(".nix"))
    )
    root_reference = {
        "tools": r"(?<![\w.-])tools\b",
        "docs": r'(?:(?<![\w.-])\.{1,2}|\}|")/docs\b',
    }
    unreferenced_roots = {top for top, pattern in root_reference.items() if re.search(pattern, nix_text) is None}

    def checkout_only(mod: dict[str, Any]) -> bool:
        return any(p.startswith("tools/") for p in mod["source"]) and all(
            p.split("/", 1)[0] in unreferenced_roots and Path(p).name not in nix_text for p in mod["source"]
        )

    module_results: dict[str, dict[str, Any]] = {}
    for mod in modules:
        mid = mod["id"]
        src_bytes = 0
        test_bytes = 0
        for p in mod["source"]:
            if p in files:
                try:
                    src_bytes += _resolve_payload_size(root, p, mode, files, inflate_compressed=True)
                except (OSError, ValueError, zipfile.BadZipFile, EOFError, lzma.LZMAError, zlib.error) as exc:
                    errors.append(str(exc))
        for p in mod["tests"]:
            if p in files:
                try:
                    test_bytes += _resolve_payload_size(root, p, mode, files)
                except (OSError, ValueError) as exc:
                    errors.append(str(exc))
        exempt = checkout_only(mod)
        if src_bytes > MAX_BYTES and not exempt:
            errors.append(f"Module {mid} authored source {src_bytes} exceeds {MAX_BYTES} bytes")
        module_results[mid] = {
            "checkout_only": exempt,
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
            if (
                dep != mid
                and dep in module_results
                and module_results[dep]["source_bytes"] > MAX_BYTES
                and not (module_results[mid]["checkout_only"] and module_results[dep]["checkout_only"])
            ):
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
    else:
        for mod in modules:
            if mod["outputs"]:
                errors.append(f"Module {mod['id']} declares outputs but --outputs-json was not provided")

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
