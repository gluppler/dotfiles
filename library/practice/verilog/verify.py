#!/usr/bin/env python3
import argparse
import shutil
import subprocess
import tempfile
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def load_exercises():
    return tomllib.loads((ROOT / "info.toml").read_text("utf-8"))["exercises"]


def run_one(item, use_solution):
    iverilog = shutil.which("iverilog")
    vvp = shutil.which("vvp")
    if not iverilog or not vvp:
        return "skipped", "iverilog/vvp missing"
    src = ROOT / (item["solution"] if use_solution else item["exercise"])
    tb = ROOT / item["tb"]
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "sim.vvp"
        comp = subprocess.run([iverilog, "-g2012", "-o", str(out), str(src), str(tb)], capture_output=True, text=True)
        if comp.returncode != 0:
            return "fail", comp.stderr.strip()
        sim = subprocess.run([vvp, str(out)], capture_output=True, text=True)
        if sim.returncode != 0:
            return "fail", sim.stderr.strip() or sim.stdout.strip()
    return "pass", "ok"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--list", action="store_true")
    parser.add_argument("--hint")
    parser.add_argument("--check-solutions", action="store_true")
    args = parser.parse_args()
    items = load_exercises()
    if args.list:
        for item in items:
            print(item["name"])
        return 0
    if args.hint:
        for item in items:
            if item["name"] == args.hint:
                print(item["hint"])
                return 0
        return 1
    if args.check_solutions:
        for item in items:
            status, msg = run_one(item, True)
            print(f"{item['name']}: {status} ({msg})")
            if status == "fail":
                return 1
        return 0
    for item in items:
        status, msg = run_one(item, False)
        print(f"{item['name']}: {status} ({msg})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
