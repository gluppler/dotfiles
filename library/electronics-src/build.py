#!/usr/bin/env python3
"""Write the electronics guide to library/electronics, or --check that it is current.

--check-code compiles and runs every code sample (C, Rust, Go, Python, Verilog) and
checks each prints exactly what the page shows. A missing compiler is reported as
skipped, never as a pass.
"""
import base64
import hashlib
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import asmvm
import draw
import page
import contents
import symbols
import dc
import ac
import semiconductors
import opamps
import digital
import signals
import robotics
import interfaces
import pcb
import badges
import tlines
import resistors
import capacitors
import inductors
import discretes
import ics
import memory
import parts
import smith
import rf_em
import verilog_fpga
import robotics_dynamics
import robotics_slam
import robotics_actuation
import formulas
import in3d_circuits  # noqa: F401  (registers 3D views in page.IN3D)
import in3d_systems  # noqa: F401
import in3d_parts  # noqa: F401
import in3d_advanced  # noqa: F401

OUT = Path(__file__).resolve().parents[1] / 'electronics'
CHAPTERS = (contents, symbols, dc, ac, semiconductors, opamps, digital, signals, robotics, interfaces, pcb,
            badges, tlines, resistors, capacitors, inductors, discretes, ics, memory, parts,
            smith, rf_em, verilog_fpga, robotics_dynamics, robotics_slam, robotics_actuation, formulas)


def render():
    page.KEY.clear()
    page.CODES.clear()
    files = {}
    for index, chapter in enumerate(CHAPTERS):
        draw.Figure.count = 0
        files[f'{chapter.NAME}.html'] = page.render(chapter, index, CHAPTERS)
    return files


# How to build and run one sample: the tools it needs, then the commands, in a scratch folder.
RUN = {
    'c': (('cc',), [['cc', '-std=c11', '-O1', '-Wall', '-Wextra', '-Wpedantic', '-Werror', 'main.c', '-o', 'main', '-lm'],
                    ['./main']]),
    'rs': (('rustc',), [['rustc', '--edition', '2021', '-O', '-D', 'warnings', 'main.rs', '-o', 'main'], ['./main']]),
    'go': (('go',), [['go', 'vet', 'main.go'], ['go', 'build', '-o', 'main', 'main.go'], ['./main']]),
    'py': (('python3',), [['python3', '-I', 'main.py']]),
    'v': (('iverilog', 'vvp'), [['iverilog', '-g2012', '-Wall', '-o', 'sim', 'main.v'], ['vvp', '-n', 'sim']]),
}


def check_code():
    """Compile and run every sample; compiler warnings fail, like wrong output. The assembly
    samples are built with gcc and run in a Linux VM for each architecture (asmvm.py)."""
    failed, skipped, passed = [], [], 0
    batches = {'x86.s': {}, 'arm.s': {}}
    for chapter, key, folder, exts, expected in page.CODES:
        for ext in exts:
            name = f'{chapter.NAME}/{key}.{ext}'
            if ext in batches:
                source = (folder / f'{key}.{ext}').read_text(encoding='utf-8')
                problems = asmvm.x86_label_problems(source) if ext == 'x86.s' else []
                if problems:
                    failed.append(f'{name}: ' + '; '.join(problems))
                    continue
                batches[ext][f'{chapter.NAME}--{key}'] = (name, source, expected)
                continue
            tools, steps = RUN[ext]
            if not all(shutil.which(tool) for tool in tools):
                skipped.append(f'{name}: skipped, {" or ".join(tools)} missing')
                continue
            with tempfile.TemporaryDirectory() as scratch:
                shutil.copy(folder / f'{key}.{ext}', Path(scratch) / f'main.{ext}')
                for k, step in enumerate(steps):
                    run = subprocess.run(step, cwd=scratch, capture_output=True, text=True, timeout=120)
                    last = k == len(steps) - 1
                    if run.returncode or run.stderr.strip():
                        failed.append(f'{name}: {" ".join(step[:2])} exit {run.returncode}\n{run.stderr.strip()[:800]}')
                        break
                    if last and run.stdout != expected:
                        failed.append(f'{name}: output differs from the page\n--- page\n{expected}--- got\n{run.stdout}')
                    elif last:
                        passed += 1
    for ext, arch in (('x86.s', 'x86_64'), ('arm.s', 'aarch64')):
        batch = batches[ext]
        if not batch:
            continue
        results = asmvm.run(arch, {vm_key: source for vm_key, (_, source, _) in batch.items()})
        if results is None:
            skipped += [f'{name}: skipped, the {arch} Linux VM (asmvm.py fetch) or QEMU missing'
                        for name, _, _ in batch.values()]
            continue
        for vm_key, (name, _, expected) in batch.items():
            built, log, code, out, err = results.get(vm_key, (False, 'no result from the VM', None, '', ''))
            if not built:
                failed.append(f'{name}: {asmvm.GCC} failed\n{log.strip()[:800]}')
            elif code or err.strip():
                failed.append(f'{name}: exit {code}\n{err.strip()[:800]}')
            elif out != expected:
                failed.append(f'{name}: output differs from the page\n--- page\n{expected}--- got\n{out}')
            else:
                passed += 1
    for line in skipped + failed:
        print(line, file=sys.stderr)
    print(f'code samples: {passed} passed, {len(failed)} failed, {len(skipped)} skipped', file=sys.stderr)
    return 1 if failed else 0


def check_3d(files):
    """Every 3D view belongs to a keyed equation, and each page's policy names its script's hash."""
    problems = []
    keys = {key for _, key, _ in page.KEY} | {(chapter.NAME, key) for chapter, key, _ in page.KEY}
    problems += [f'3D view for {key!r} matches no keyed equation' for key in sorted(map(str, set(page.IN3D) - keys))]
    for name, text in files.items():
        scripts = re.findall(r'<script>(.*?)</script>', text, re.S)
        hashes = re.findall(r"script-src 'sha256-([A-Za-z0-9+/=]+)'", text)
        wanted = [base64.b64encode(hashlib.sha256(body.encode('utf-8')).digest()).decode('ascii') for body in scripts]
        if wanted != hashes:
            problems.append(f'{name}: script hashes {wanted} but the policy allows {hashes}')
        if 'class="v3d"' in text and not scripts:
            problems.append(f'{name}: has 3D figures but no viewer script')
    for line in problems:
        print(line, file=sys.stderr)
    return len(problems)


def main(args):
    if args not in ([], ['--check'], ['--check-code']):
        print('Use build.py [--check | --check-code].', file=sys.stderr)
        return 2
    files = render()
    if args == ['--check-code']:
        return check_code()
    if check_3d(files):
        return 1
    current = {path.name: path.read_text(encoding='utf-8') for path in OUT.glob('*.html')}
    if args:
        stale = sorted(name for name in set(files) | set(current) if files.get(name) != current.get(name))
        for name in stale:
            print(f'Out of date: library/electronics/{name}', file=sys.stderr)
        return 1 if stale else 0
    OUT.mkdir(exist_ok=True)
    for name in current:
        if name not in files:
            (OUT / name).unlink()
    for name, text in files.items():
        if current.get(name) != text:
            (OUT / name).write_text(text, encoding='utf-8')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
