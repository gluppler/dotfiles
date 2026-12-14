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

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

import check_size
import subprocess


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
    def test_reference_code_must_match_immutably_pinned_content(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)

            def git(*args):
                return subprocess.check_output(
                    ["git", "-C", str(root), "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid", *args],
                    text=True, stderr=subprocess.DEVNULL,
                ).strip()

            git("init", "-b", "main")
            (root / "a.py").write_text("pass\n")
            (root / "t.py").write_text("pass\n")
            library = root / "library"
            library.mkdir()
            script = library / "builder.py"
            script.write_text("x = 1\n")
            git("add", ".")
            git("commit", "-m", "Reference baseline")
            exemption = {
                "path": "library/", "category": "reference_library",
                "reason": "Fixture", "baseline": git("rev-parse", "HEAD"),
            }
            manifest = _write_manifest(root, [_mod("mod-a", ["a.py"], ["t.py"])], [exemption])
            self.assertTrue(check_size.check_size(root, manifest)["ok"])
            script.write_text("x = 2\n")
            (library / "runtime.py").write_bytes(b"x" * 65537)
            git("add", "library")
            git("commit", "-m", "Different code")
            for mode in ("working", "head"):
                result = check_size.check_size(root, manifest, mode=mode)
                self.assertFalse(result["ok"])
                self.assertEqual(
                    set(result["errors"]),
                    {f"Unowned implementation under reference library exemption: library/{name}"
                     for name in ("builder.py", "runtime.py")},
                )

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
                (out_dir / "helper").write_bytes(b"e" * total)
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
                                    "declared_dir": "out",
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

                if total == 65535:
                    (out_dir / "undeclared.bin").write_bytes(b"extra")
                    res_extra = check_size.check_size(root, manifest_path=mpath, outputs_json=opath)
                    self.assertFalse(res_extra["ok"])
                    self.assertTrue(any("undeclared output file" in e for e in res_extra["errors"]))

    def test_compressed_payload_inflation_source_and_outputs(self) -> None:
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
                                "build_output": "bundle.zip",
                                "generated_config": [],
                                "generated_implementation": ["bundle.zip"],
                                "executables": [],
                                "other_deployment": [],
                            }
                        ],
                    )
                ],
                exemptions=[
                    {"path": "bundle.gz", "category": "upstream", "reason": "test"},
                    {"path": "bundle.zip", "category": "upstream", "reason": "test"},
                    {"path": "outputs.json", "category": "repository_metadata", "reason": "test"},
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
                                "generated_implementation": ["bundle.zip"],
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

            res_no_out = check_size.check_size(root, manifest_path=mpath, outputs_json=None)
            self.assertFalse(res_no_out["ok"])
            self.assertTrue(any("--outputs-json was not provided" in e for e in res_no_out["errors"]))

            m_src_comp = _write_manifest(
                root,
                [_mod("mod-a", ["bundle.gz"], ["t.py"])],
                exemptions=[
                    {"path": "a.py", "category": "upstream", "reason": "test"},
                    {"path": "bundle.zip", "category": "upstream", "reason": "test"},
                    {"path": "outputs.json", "category": "repository_metadata", "reason": "test"},
                ],
            )
            res_src = check_size.check_size(root, manifest_path=m_src_comp)
            self.assertFalse(res_src["ok"])
            self.assertTrue(any("65537" in e for e in res_src["errors"]))

    def test_disguised_implementation_and_invalid_exemption_schema(self) -> None:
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

            bad_mpath = root / "bad_manifest.json"
            bad_mpath.write_text(
                json.dumps(
                    {
                        "version": 1,
                        "modules": [],
                        "exemptions": [{"path": "docs/", "category": "fake_category", "reason": "bad"}],
                        "asset_budgets": [],
                    }
                ),
                encoding="utf-8",
            )
            res_bad = check_size.check_size(root, manifest_path=bad_mpath)
            self.assertFalse(res_bad["ok"])
            self.assertTrue(any("Invalid exemption category" in e for e in res_bad["errors"]))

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

    def test_head_mode_symlink_escape_and_executable_under_docs(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            subprocess.run(["git", "init", str(root)], capture_output=True, check=True)
            subprocess.run(["git", "-C", str(root), "config", "user.email", "t@example.com"], check=True)
            subprocess.run(["git", "-C", str(root), "config", "user.name", "Test"], check=True)
            (root / "a.py").write_bytes(b"pass\n")
            (root / "t.py").write_bytes(b"pass\n")
            (root / "docs").mkdir()
            doc_sh = root / "docs" / "run.txt"
            doc_sh.write_bytes(b"echo hi\n")
            doc_sh.chmod(0o755)
            (root / "esc.py").symlink_to("../outside.py")
            _write_manifest(
                root,
                [_mod("mod-a", ["a.py", "esc.py"], ["t.py"])],
                exemptions=[{"path": "docs/", "category": "documentation", "reason": "docs"}],
            )
            subprocess.run(["git", "-C", str(root), "add", "."], check=True)
            subprocess.run(["git", "-C", str(root), "commit", "-m", "init"], capture_output=True, check=True)
            res = check_size.check_size(root, mode="head", manifest_path=root / "manifest.json")
            self.assertFalse(res["ok"])
            errs = "\n".join(res["errors"])
            self.assertIn("Symlink escapes checkout", errs)
            self.assertIn("Disguised implementation/executable", errs)

    def test_diamond_dependency_oversized_parent_fail_asset_budget_and_baseline(self) -> None:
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
                exemptions=[{"path": "baseline.json", "category": "repository_metadata", "reason": "base"}],
                asset_budgets=[{"category": "icons", "paths": ["assets/"], "maximum_bytes": 50}],
            )
            bpath = root / "baseline.json"
            bpath.write_text(json.dumps({"aggregate_source_bytes": 900, "module_count": 3}), encoding="utf-8")
            res = check_size.check_size(root, manifest_path=mpath, baseline_path=bpath)
            self.assertTrue(res["ok"], msg=res["errors"])
            self.assertEqual(res["modules"]["mod-a"]["transitive_closure_bytes"], 1000)
            self.assertEqual(res["baseline_delta"]["aggregate_source_delta"], 100)
            self.assertEqual(res["baseline_delta"]["module_count_delta"], 1)

            (root / "d.py").write_bytes(b"x" * 65537)
            res_dep = check_size.check_size(root, manifest_path=mpath)
            self.assertFalse(res_dep["ok"])
            self.assertTrue(any("depends on oversized module mod-d" in e for e in res_dep["errors"]))

            (root / "d.py").write_bytes(b"x" * 400)
            (root / "assets" / "icon.png").write_bytes(b"p" * 51)
            res_asset = check_size.check_size(root, manifest_path=mpath)
            self.assertFalse(res_asset["ok"])
            self.assertTrue(any("Asset category icons" in e for e in res_asset["errors"]))

    def test_checkout_only_tool_may_exceed_cap_until_nix_references_it(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "tools").mkdir()
            (root / "tools" / "big.py").write_bytes(b"x" * 65537)
            (root / "host.nix").write_text("{ }\n")
            for name in ("t.py", "th.py"):
                (root / name).write_text("pass\n")
            mods = [_mod("tool", ["tools/big.py"], ["t.py"]), _mod("host", ["host.nix"], ["th.py"])]
            manifest = _write_manifest(root, mods)
            res = check_size.check_size(root, manifest)
            self.assertTrue(res["ok"], res.get("errors"))
            self.assertTrue(res["modules"]["tool"]["checkout_only"])
            self.assertFalse(res["modules"]["host"]["checkout_only"])

            for ref in ("{ x = ${../tools/big.py}; }\n", "{ src = ./tools; }\n"):
                with self.subTest(ref=ref):
                    (root / "host.nix").write_text(ref)
                    res = check_size.check_size(root, manifest)
                    self.assertFalse(res["ok"])
                    self.assertIn("Module tool authored source 65537 exceeds 65536 bytes", res["errors"])

            (root / "host.nix").write_text("{ }\n")
            (root / "lib.py").write_bytes(b"x" * 65537)
            (root / "ti.py").write_text("pass\n")
            mods.append(_mod("installed", ["lib.py"], ["ti.py"]))
            res = check_size.check_size(root, _write_manifest(root, mods))
            self.assertIn("Module installed authored source 65537 exceeds 65536 bytes", res["errors"])

            mods[-1] = _mod("installed", ["lib.py"], ["ti.py"], deps=["tool"])
            (root / "lib.py").write_text("pass\n")
            res = check_size.check_size(root, _write_manifest(root, mods))
            self.assertIn("Module installed depends on oversized module tool", res["errors"])

            mods[-1] = _mod("installed", ["lib.py"], ["ti.py"])
            (root / "tools" / "helper.py").write_text("pass\n")
            (root / "th2.py").write_text("pass\n")
            mods.append(_mod("helper", ["tools/helper.py"], ["th2.py"], deps=["tool"]))
            res = check_size.check_size(root, _write_manifest(root, mods))
            self.assertTrue(res["ok"], res.get("errors"))
            self.assertTrue(res["modules"]["helper"]["checkout_only"])

            (root / "a.nix").write_text("x")
            (root / "b.nix").write_text("tools/big.py\n")
            (root / "te.py").write_text("pass\n")
            mods.append(_mod("extra-nix", ["a.nix", "b.nix"], ["te.py"]))
            res = check_size.check_size(root, _write_manifest(root, mods))
            self.assertFalse(res["ok"])
            self.assertIn("Module tool authored source 65537 exceeds 65536 bytes", res["errors"])

    def test_checkout_only_tool_may_ship_an_unreferenced_docs_companion(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "tools").mkdir()
            (root / "docs").mkdir()
            (root / "tools" / "big.py").write_bytes(b"x" * 65537)
            (root / "tools" / "status.py").write_text("pass\n")
            (root / "docs" / "settings.example.json").write_text("{}\n")
            (root / "host.nix").write_text("{ }\n")
            for name in ("t.py", "ts.py", "th.py"):
                (root / name).write_text("pass\n")
            mods = [
                _mod("tool", ["tools/big.py"], ["t.py"]),
                _mod("status", ["tools/status.py", "docs/settings.example.json"], ["ts.py"], deps=["tool"]),
                _mod("host", ["host.nix"], ["th.py"]),
            ]
            manifest = _write_manifest(root, mods)
            for unrelated in ("{ }\n", '{ excludes = [ "docs/*" ]; }\n'):
                with self.subTest(unrelated=unrelated):
                    (root / "host.nix").write_text(unrelated)
                    res = check_size.check_size(root, manifest)
                    self.assertTrue(res["ok"], res.get("errors"))
                    self.assertTrue(res["modules"]["status"]["checkout_only"])

            for ref in (
                "{ x = ./docs; }\n",
                "{ x = ${../docs/other.json}; }\n",
                '{ x = "${self}/docs"; }\n',
                '{ x = self + "/docs"; }\n',
                "{ x = settings.example.json; }\n",
            ):
                with self.subTest(ref=ref):
                    (root / "host.nix").write_text(ref)
                    res = check_size.check_size(root, manifest)
                    self.assertFalse(res["ok"])
                    self.assertFalse(res["modules"]["status"]["checkout_only"])
                    self.assertIn("Module status depends on oversized module tool", res["errors"])


if __name__ == "__main__":
    unittest.main()
