#!/usr/bin/env python3
"""Unit tests for the 64 KiB functional module size gate."""

from __future__ import annotations

import gzip
import json
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import check_size


def _write_manifest(root: Path, modules: list, exemptions: list | None = None, asset_budgets: list | None = None) -> Path:
    ex = list(exemptions or [])
    ex.append({"path": "manifest.json", "category": "repository_metadata", "reason": "test manifest"})
    manifest = {
        "version": 1,
        "modules": modules,
        "exemptions": ex,
        "asset_budgets": asset_budgets or [],
    }
    mpath = root / "manifest.json"
    mpath.write_text(json.dumps(manifest), encoding="utf-8")
    return mpath


def _mod(mid: str, sources: list[str], tests: list[str], deps: list[str] | None = None, outputs: list | None = None) -> dict:
    return {
        "id": mid,
        "responsibility": f"Test {mid}",
        "interface": "test",
        "tests": tests,
        "source": sources,
        "dependencies": {"first_party": deps or [], "upstream": []},
        "outputs": outputs or [],
    }


class SizeGateTests(unittest.TestCase):
    def test_authored_multibyte_boundaries(self) -> None:
        for total, expect_ok in ((65535, True), (65536, True), (65537, False)):
            with tempfile.TemporaryDirectory() as td:
                root = Path(td)
                part1 = ("é" * 5000).encode("utf-8")
                part2 = b"x" * (total - len(part1))
                (root / "a.py").write_bytes(part1)
                (root / "b.py").write_bytes(part2)
                (root / "t.py").write_bytes(b"pass\n")
                mpath = _write_manifest(root, [_mod("mod-a", ["a.py", "b.py"], ["t.py"])])
                res = check_size.check_size(root, manifest_path=mpath)
                self.assertEqual(res["ok"], expect_ok, msg=f"total={total} errors={res.get('errors')}")
                self.assertEqual(res["modules"]["mod-a"]["source_bytes"], total)

    def test_generated_and_executable_boundaries(self) -> None:
        for total, expect_ok in ((65535, True), (65536, True), (65537, False)):
            with tempfile.TemporaryDirectory() as td:
                root = Path(td)
                (root / "a.py").write_bytes(b"pass\n")
                (root / "t.py").write_bytes(b"pass\n")
                out_dir = root / "out"
                out_dir.mkdir()
                exe = out_dir / "helper"
                exe.write_bytes(b"e" * total)
                mpath = _write_manifest(
                    root,
                    [
                        _mod(
                            "mod-a",
                            ["a.py"],
                            ["t.py"],
                            outputs=[
                                {
                                    "variant": "x86_64",
                                    "build_output": "out",
                                    "generated_config": [],
                                    "generated_implementation": [],
                                    "executables": ["out/helper"],
                                    "other_deployment": [],
                                }
                            ],
                        )
                    ],
                    exemptions=[
                        {"path": "out/", "category": "upstream", "reason": "test outputs"},
                        {"path": "outputs.json", "category": "repository_metadata", "reason": "test outputs"},
                    ],
                )
                opath = root / "outputs.json"
                opath.write_text(
                    json.dumps(
                        {
                            "mod-a": [
                                {
                                    "variant": "x86_64",
                                    "generated_config": [],
                                    "generated_implementation": [],
                                    "executables": ["out/helper"],
                                    "other_deployment": [],
                                }
                            ]
                        }
                    ),
                    encoding="utf-8",
                )
                res = check_size.check_size(root, manifest_path=mpath, outputs_json=opath)
                self.assertEqual(res["ok"], expect_ok, msg=f"total={total} errors={res.get('errors')}")

    def test_compressed_payload_inflation_and_missing_output(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "a.py").write_bytes(b"pass\n")
            (root / "t.py").write_bytes(b"pass\n")
            gz = root / "bundle.gz"
            with gzip.open(gz, "wb") as fh:
                fh.write(b"z" * 65537)
            zp = root / "bundle.zip"
            with zipfile.ZipFile(zp, "w", compression=zipfile.ZIP_DEFLATED) as zf:
                zf.writestr("inner.bin", b"q" * 65537)
            mpath = _write_manifest(
                root,
                [
                    _mod(
                        "mod-a",
                        ["a.py"],
                        ["t.py"],
                        outputs=[
                            {
                                "variant": "v1",
                                "build_output": "bundle.gz",
                                "generated_config": [],
                                "generated_implementation": ["bundle.gz"],
                                "executables": [],
                                "other_deployment": [],
                            }
                        ],
                    )
                ],
                exemptions=[
                    {"path": "bundle.gz", "category": "upstream", "reason": "test"},
                    {"path": "bundle.zip", "category": "upstream", "reason": "test"},
                ],
            )
            opath = root / "outputs.json"
            opath.write_text(
                json.dumps(
                    {
                        "mod-a": [
                            {
                                "variant": "v1",
                                "generated_config": [],
                                "generated_implementation": ["bundle.gz"],
                                "executables": [],
                                "other_deployment": [],
                            }
                        ]
                    }
                ),
                encoding="utf-8",
            )
            res = check_size.check_size(root, manifest_path=mpath, outputs_json=opath)
            self.assertFalse(res["ok"])
            self.assertTrue(any("65537" in e for e in res["errors"]))

            opath.write_text(json.dumps({}), encoding="utf-8")
            res2 = check_size.check_size(root, manifest_path=mpath, outputs_json=opath)
            self.assertFalse(res2["ok"])
            self.assertTrue(any("none were measured" in e for e in res2["errors"]))

    def test_disguised_implementation_and_unclassified_hidden_file(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "docs").mkdir()
            (root / "docs" / "shader.glsl").write_bytes(b"void main(){}\n")
            (root / ".hidden_script").write_bytes(b"echo hi\n")
            mpath = _write_manifest(
                root,
                [],
                exemptions=[{"path": "docs/", "category": "documentation", "reason": "docs"}],
            )
            res = check_size.check_size(root, manifest_path=mpath)
            self.assertFalse(res["ok"])
            self.assertTrue(any("Disguised implementation" in e for e in res["errors"]))
            self.assertTrue(any(".hidden_script" in e for e in res["errors"]))

    def test_duplicate_missing_escaped_symlink_and_cycle(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            outside = Path(td) / "outside.txt"
            outside.write_bytes(b"secret\n")
            root = Path(td) / "repo"
            root.mkdir()
            (root / "a.py").write_bytes(b"pass\n")
            (root / "t.py").write_bytes(b"pass\n")
            (root / "link.py").symlink_to(outside)
            mpath = _write_manifest(
                root,
                [
                    _mod("mod-a", ["a.py", "link.py"], ["t.py"], deps=["mod-b"]),
                    _mod("mod-b", ["a.py", "missing.py"], ["t.py"], deps=["mod-a", "mod-missing"]),
                ],
            )
            res = check_size.check_size(root, manifest_path=mpath)
            self.assertFalse(res["ok"])
            errs = "\n".join(res["errors"])
            self.assertIn("Multiply owned path a.py", errs)
            self.assertIn("missing path: missing.py", errs)
            self.assertIn("Symlink escapes checkout", errs)
            self.assertIn("Dependency cycle detected", errs)
            self.assertIn("unknown first_party dependency mod-missing", errs)

    def test_diamond_dependency_deduplication_and_asset_budget(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            for name, sz in (
                ("a.py", 100),
                ("b.py", 200),
                ("c.py", 300),
                ("d.py", 400),
                ("ta.py", 10),
                ("tb.py", 10),
                ("tc.py", 10),
                ("td.py", 10),
            ):
                (root / name).write_bytes(b"x" * sz)
            (root / "assets").mkdir()
            (root / "assets" / "icon.png").write_bytes(b"p" * 50)
            mpath = _write_manifest(
                root,
                [
                    _mod("mod-a", ["a.py"], ["ta.py"], deps=["mod-b", "mod-c"]),
                    _mod("mod-b", ["b.py"], ["tb.py"], deps=["mod-d"]),
                    _mod("mod-c", ["c.py"], ["tc.py"], deps=["mod-d"]),
                    _mod("mod-d", ["d.py"], ["td.py"]),
                ],
                asset_budgets=[{"category": "icons", "paths": ["assets/"], "maximum_bytes": 50}],
            )
            res = check_size.check_size(root, manifest_path=mpath)
            self.assertTrue(res["ok"], msg=res["errors"])
            self.assertEqual(res["modules"]["mod-a"]["transitive_closure_bytes"], 1000)
            self.assertEqual(res["asset_budgets"]["icons"], 50)

            (root / "assets" / "icon.png").write_bytes(b"p" * 51)
            res2 = check_size.check_size(root, manifest_path=mpath)
            self.assertFalse(res2["ok"])
            self.assertTrue(any("Asset category icons" in e for e in res2["errors"]))


if __name__ == "__main__":
    unittest.main()
