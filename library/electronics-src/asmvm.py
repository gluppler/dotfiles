#!/usr/bin/env python3
"""Build and run the guide's assembly programs on Linux, in virtual machines, with gcc.

The x86-64 and AArch64 programs are written for Linux (the System V AMD64 and AAPCS64
calling conventions, PIE, libc's printf), as a reader on an x86_64-linux or aarch64-linux
machine builds them:

    gcc main.s -o main -lm && ./main

This development machine is a Mac, which runs neither, so --check-code boots a small Linux
for each architecture in QEMU (the x86-64 one emulated, the AArch64 one under the Mac's
hypervisor) and runs exactly that command inside it for every program.

The Linux is Alpine's: its virt kernel, its minimal root file system, and gcc with what it
needs, unpacked into an initramfs in memory. Nothing is installed on this machine.

    python3 -B asmvm.py fetch     download into library/mirror/vm, verify, write asmvm.lock
    python3 -B asmvm.py verify    check the downloaded files against asmvm.lock
    python3 -B asmvm.py smoke     build and run one tiny program on each architecture

Verification on fetch follows Alpine's own chain: the minimal root file system matches the
SHA256 in the release index fetched over HTTPS; its keys check the RSA signature of the
package index; the index's checksum covers each package's control section, whose datahash
covers the files. asmvm.lock then records the SHA256 of every file, and later runs accept
only files that match it. The mirror folder is ignored by Git.
"""
import base64
import gzip
import hashlib
import io
import os
import re
import shutil
import stat
import subprocess
import sys
import tarfile
import tempfile
import urllib.request
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
MIRROR = HERE.parent / 'mirror' / 'vm'
LOCK = HERE / 'asmvm.lock'
ALPINE, RELEASE = 'v3.24', '3.24.4'
CDN = 'https://dl-cdn.alpinelinux.org/alpine'
WANTED = ('gcc', 'musl-dev')     # gcc brings binutils (as, ld); musl-dev brings crt files and libc for linking
ARCHES = {
    'x86_64': {
        'qemu': ['qemu-system-x86_64', '-M', 'q35', '-cpu', 'max', '-accel', 'tcg,thread=multi', '-smp', '4'],
        'console': 'ttyS0', 'timeout': 2400},
    'aarch64': {
        'qemu': ['qemu-system-aarch64', '-M', 'virt', '-cpu', 'host', '-accel', 'hvf', '-smp', '4'],
        'console': 'ttyAMA0', 'timeout': 900},
}
# What the check runs: the reader's command, with assembler warnings made errors; any output on
# stderr from building also fails the program, as compiler warnings do for the other languages.
GCC = 'gcc -Wa,--fatal-warnings main.s -o main -lm'

# In Intel syntax a label spelt like a register or an operator word is read as that word, without a
# warning: [rip + di] is the register di, [rip + near] is not the label near.
_GPR = ('ax', 'bx', 'cx', 'dx', 'si', 'di', 'bp', 'sp')
X86_RESERVED = ({f'{p}{r}' for r in _GPR for p in ('', 'e', 'r')}
                | {'al', 'bl', 'cl', 'dl', 'ah', 'bh', 'ch', 'dh', 'sil', 'dil', 'bpl', 'spl', 'ip', 'eip', 'rip'}
                | {f'r{n}{s}' for n in range(8, 16) for s in ('', 'd', 'w', 'b')}
                | {f'{k}mm{n}' for k in 'xyz' for n in range(32)} | {f'mm{n}' for n in range(8)}
                | {f'st{n}' for n in range(8)} | {f'k{n}' for n in range(8)}
                | {'st', 'cs', 'ds', 'es', 'fs', 'gs', 'ss', 'cr0', 'cr2', 'cr3', 'cr4', 'cr8'}
                | {'near', 'far', 'short', 'ptr', 'offset', 'flat', 'rel', 'byte', 'word', 'dword', 'fword', 'qword',
                   'tbyte', 'oword', 'xmmword', 'ymmword', 'zmmword', 'not', 'and', 'or', 'xor', 'shl', 'shr',
                   'mod', 'eq', 'ne', 'lt', 'le', 'gt', 'ge'})


def x86_label_problems(source):
    """Labels and .equ/.set names of an x86-64 Intel-syntax program that the assembler would read as
    something else."""
    labels = re.findall(r'^\s*([A-Za-z_.$][\w.$]*):', source, re.M)
    labels += re.findall(r'^\s*\.(?:equ|set)\s+([A-Za-z_.$][\w.$]*)\s*,', source, re.M)
    return [f'label {name!r} is an x86 register or operator word' for name in labels if name.lower() in X86_RESERVED]


# Downloading and verifying.

def download(url, dest):
    dest.parent.mkdir(parents=True, exist_ok=True)
    if not dest.exists():
        request = urllib.request.Request(url, headers={'User-Agent': 'library-build'})
        with urllib.request.urlopen(request, timeout=120) as response, open(f'{dest}.part', 'wb') as out:
            shutil.copyfileobj(response, out)
        os.replace(f'{dest}.part', dest)
    return dest.read_bytes()


def members(raw):
    """The raw bytes of each gzip member of a concatenated gzip file (an .apk is three)."""
    out, rest = [], raw
    while rest:
        d = zlib.decompressobj(31)
        d.decompress(rest)
        if not d.eof:
            raise ValueError('truncated gzip member')
        used = len(rest) - len(d.unused_data)
        out.append(rest[:used])
        rest = d.unused_data
    return out


def tar_entries(raw):
    """Every entry of an unterminated tar stream (apk segments have no end blocks)."""
    with tarfile.open(fileobj=io.BytesIO(raw), mode='r:') as tar:
        out = []
        while True:
            try:
                info = tar.next()
            except tarfile.ReadError:
                break
            if info is None:
                break
            data = tar.extractfile(info).read() if info.isfile() else b''
            out.append((info, data))
        return out


def parse_index(text):
    packages = {}
    for block in text.strip().split('\n\n'):
        entry = {}
        for line in block.split('\n'):
            if len(line) > 2 and line[1] == ':':
                entry.setdefault(line[0], line[2:])
        packages[entry['P']] = entry
    return packages


def resolve(packages, wanted):
    """Package names needed for wanted, following D: dependencies through names and provides."""
    provides = {}
    for name, entry in packages.items():
        provides.setdefault(name, name)
        for item in entry.get('p', '').split():
            provides.setdefault(re.split(r'[=<>~]', item)[0], name)
    needed, todo = [], list(wanted)
    while todo:
        name = todo.pop()
        if name in needed:
            continue
        needed.append(name)
        for dep in packages[name].get('D', '').split():
            if dep.startswith('!'):
                continue
            dep = re.split(r'[=<>~]', dep)[0]
            if dep == 'initramfs-generator':
                continue
            if dep not in provides:
                raise ValueError(f'nothing provides {dep} for {name}')
            todo.append(provides[dep])
    return sorted(needed)


def openssl_verify(key, signature, data):
    with tempfile.TemporaryDirectory() as tmp:
        paths = [Path(tmp, name) for name in ('key.pub', 'sig', 'data')]
        for path, content in zip(paths, (key, signature, data)):
            path.write_bytes(content)
        run = subprocess.run(['openssl', 'dgst', '-sha1', '-verify', str(paths[0]), '-signature', str(paths[1]),
                              str(paths[2])], capture_output=True, text=True)
        return run.returncode == 0 and 'Verified OK' in run.stdout


def fetch():
    """Download every file for both architectures, verify it through Alpine's chain, write the lock."""
    records = []
    for arch in ARCHES:
        folder = MIRROR / arch
        release = download(f'{CDN}/{ALPINE}/releases/{arch}/latest-releases.yaml', folder / 'latest-releases.yaml')
        rootfs_name = f'alpine-minirootfs-{RELEASE}-{arch}.tar.gz'
        match = re.search(rf'file: {re.escape(rootfs_name)}\n(?:.*\n)*?\s*sha256: ([0-9a-f]+)', release.decode())
        if not match:
            raise ValueError(f'{rootfs_name} is not in the release index')
        rootfs = download(f'{CDN}/{ALPINE}/releases/{arch}/{rootfs_name}', folder / rootfs_name)
        if hashlib.sha256(rootfs).hexdigest() != match.group(1):
            raise ValueError(f'{rootfs_name}: SHA256 differs from the release index')
        records.append((arch, rootfs_name, f'{CDN}/{ALPINE}/releases/{arch}/{rootfs_name}', rootfs))
        keys = {}
        with tarfile.open(fileobj=io.BytesIO(rootfs), mode='r:gz') as tar:
            for info in tar:
                if info.isfile() and info.name.lstrip('./').startswith('etc/apk/keys/'):
                    keys[os.path.basename(info.name)] = tar.extractfile(info).read()
        index_raw = download(f'{CDN}/{ALPINE}/main/{arch}/APKINDEX.tar.gz', folder / 'APKINDEX.tar.gz')
        sig_part, rest = members(index_raw)[0], b''.join(members(index_raw)[1:])
        (sig_info, signature), = tar_entries(gzip.decompress(sig_part))
        key_name = sig_info.name[len('.SIGN.RSA.'):]
        if key_name not in keys or not openssl_verify(keys[key_name], signature, rest):
            raise ValueError(f'{arch} APKINDEX: signature does not verify with {key_name}')
        records.append((arch, 'APKINDEX.tar.gz', f'{CDN}/{ALPINE}/main/{arch}/APKINDEX.tar.gz', index_raw))
        index = dict((info.name, data) for info, data in tar_entries(gzip.decompress(rest)))['APKINDEX'].decode()
        packages = parse_index(index)
        for name in resolve(packages, WANTED) + ['linux-virt']:
            entry = packages[name]
            file_name = f'{name}-{entry["V"]}.apk'
            raw = download(f'{CDN}/{ALPINE}/main/{arch}/{file_name}', folder / file_name)
            parts = members(raw)
            control_sum = 'Q1' + base64.b64encode(hashlib.sha1(parts[1]).digest()).decode()
            if control_sum != entry['C']:
                raise ValueError(f'{file_name}: control checksum differs from the signed index')
            info = dict((i.name, d) for i, d in tar_entries(gzip.decompress(parts[1])))['.PKGINFO'].decode()
            datahash = re.search(r'^datahash = ([0-9a-f]+)$', info, re.M).group(1)
            if hashlib.sha256(b''.join(parts[2:])).hexdigest() != datahash:
                raise ValueError(f'{file_name}: files differ from the datahash in its control section')
            records.append((arch, file_name, f'{CDN}/{ALPINE}/main/{arch}/{file_name}', raw))
    lines = ['# Files for the assembly check VMs (asmvm.py): architecture, file, SHA256, URL.',
             f'# Alpine {RELEASE}, verified through its signed package index when fetched.']
    lines += [f'{arch} {name} {hashlib.sha256(raw).hexdigest()} {url}' for arch, name, url, raw in records]
    LOCK.write_text('\n'.join(lines) + '\n', encoding='utf-8')
    return records


def locked(arch):
    """The locked files for one architecture, read and checked; None if any is missing."""
    if not LOCK.exists():
        return None
    files = {}
    for line in LOCK.read_text(encoding='utf-8').splitlines():
        if line.startswith('#') or not line.strip():
            continue
        a, name, digest, _ = line.split()
        if a != arch:
            continue
        path = MIRROR / arch / name
        if not path.exists():
            return None
        raw = path.read_bytes()
        if hashlib.sha256(raw).hexdigest() != digest:
            raise ValueError(f'{path}: SHA256 differs from asmvm.lock')
        files[name] = raw
    return files or None


# The initramfs.

class Tree:
    """A root file system held in memory: path -> (mode, data or link target)."""

    def __init__(self):
        self.items = {'': (stat.S_IFDIR | 0o755, b'')}

    def add_tar(self, entries):
        for info, data in entries:
            name = info.name.lstrip('./').rstrip('/')
            if not name or name.startswith('.SIGN') or name.startswith('.PKGINFO') or name.startswith('.pre-') or \
                    name.startswith('.post-') or name.startswith('.trigger'):
                continue
            perm = info.mode & 0o7777
            if info.isdir():
                self.items[name] = (stat.S_IFDIR | perm, b'')
            elif info.issym():
                self.items[name] = (stat.S_IFLNK | 0o777, info.linkname.encode())
            elif info.islnk():
                target = info.linkname.lstrip('./')
                self.items[name] = self.items[target]
            elif info.isfile():
                self.items[name] = (stat.S_IFREG | perm, data)

    def add(self, name, mode, data=b''):
        self.items[name] = (mode, data)

    def cpio(self):
        """The tree as a gzip-compressed newc cpio archive, parents before children."""
        names = set(self.items)
        for name in list(names):
            parent = os.path.dirname(name)
            while parent and parent not in names:
                self.items[parent] = (stat.S_IFDIR | 0o755, b'')
                names.add(parent)
                parent = os.path.dirname(parent)
        out = io.BytesIO()
        for ino, name in enumerate(sorted(n for n in names if n), start=1):
            mode, data = self.items[name]
            rdev = (5, 1) if name == 'dev/console' else (0, 0)
            write_entry(out, ino, name, mode, data, rdev)
        write_entry(out, 0, 'TRAILER!!!', 0, b'', (0, 0))
        return gzip.compress(out.getvalue(), compresslevel=6, mtime=0)


def write_entry(out, ino, name, mode, data, rdev):
    encoded = name.encode() + b'\0'
    fields = (ino, mode, 0, 0, 2 if stat.S_ISDIR(mode) else 1, 0, len(data), 0, 0, rdev[0], rdev[1], len(encoded), 0)
    out.write(b'070701' + b''.join(b'%08X' % value for value in fields) + encoded)
    out.write(b'\0' * (-(110 + len(encoded)) % 4))
    out.write(data)
    out.write(b'\0' * (-len(data) % 4))


INIT = r'''#!/bin/sh
export PATH=/usr/sbin:/usr/bin:/sbin:/bin HOME=/root
mount -t proc proc /proc
mount -t sysfs sys /sys
mount -t devtmpfs dev /dev 2>/dev/null
mount -t tmpfs tmp /tmp
echo "@@UP $(uname -m)"
for dir in /work/*/; do
  key=$(basename "$dir")
  cd "$dir"
  echo "@@BEGIN $key"
  if %s > build.log 2>&1 && [ ! -s build.log ]; then
    ./main > out.txt 2> err.txt
    echo "@@RUN $?"
    echo "@@OUT"; base64 out.txt; echo "@@ERR"; base64 err.txt
  else
    echo "@@BUILD"; base64 build.log
  fi
  echo "@@END $key"
done
echo "@@DONE"
poweroff -f
''' % GCC


def base_image(arch, files):
    """The kernel and the root file system with gcc, cached in the mirror by the lock's hashes."""
    digest = hashlib.sha256(''.join(sorted(hashlib.sha256(raw).hexdigest() for raw in files.values())).encode())
    cache = MIRROR / arch / f'rootfs-{digest.hexdigest()[:16]}.cpio.gz'
    kernel_path = MIRROR / arch / 'vmlinuz-virt'
    if cache.exists() and kernel_path.exists():
        return kernel_path, cache.read_bytes()
    tree = Tree()
    rootfs = next(raw for name, raw in files.items() if name.startswith('alpine-minirootfs'))
    with tarfile.open(fileobj=io.BytesIO(rootfs), mode='r:gz') as tar:
        tree.add_tar((info, tar.extractfile(info).read() if info.isfile() else b'') for info in tar)
    kernel = None
    for name, raw in sorted(files.items()):
        if not name.endswith('.apk'):
            continue
        entries = tar_entries(gzip.decompress(b''.join(members(raw)[2:])))
        if name.startswith('linux-virt-'):
            kernel = next(data for info, data in entries if info.name.lstrip('./') == 'boot/vmlinuz-virt')
            continue
        tree.add_tar(entries)
    for path in ('proc', 'sys', 'dev', 'tmp', 'work', 'root'):
        tree.add(path, stat.S_IFDIR | 0o755)
    tree.add('dev/console', stat.S_IFCHR | 0o600)
    image = tree.cpio()
    kernel_path.write_bytes(kernel)
    cache.write_bytes(image)
    return kernel_path, image


def run(arch, programs, log=None):
    """Build and run each program (key -> assembly source) in the Linux VM for arch.

    Returns {key: (built, build_log, exit_code, stdout, stderr)}, or None when the VM's files
    or QEMU are missing, which the caller reports as skipped, never as passed.
    """
    spec = ARCHES[arch]
    files = locked(arch)
    if files is None or not shutil.which(spec['qemu'][0]):
        return None
    kernel, base = base_image(arch, files)
    tree = Tree()
    tree.add('init', stat.S_IFREG | 0o755, INIT.encode())
    for key, source in programs.items():
        tree.add(f'work/{key}/main.s', stat.S_IFREG | 0o644, source.encode())
    with tempfile.TemporaryDirectory() as tmp:
        initrd = Path(tmp, 'initrd')
        initrd.write_bytes(base + tree.cpio())
        command = spec['qemu'] + ['-m', '2048', '-nographic', '-no-reboot', '-kernel', str(kernel),
                                  '-initrd', str(initrd), '-append',
                                  f'console={spec["console"]} quiet loglevel=1 panic=-1 rdinit=/init']
        done = subprocess.run(command, stdin=subprocess.DEVNULL, capture_output=True, timeout=spec['timeout'])
    text = done.stdout.decode('utf-8', 'replace').replace('\r', '')
    if log:
        Path(log).write_text(text, encoding='utf-8')
    if '@@DONE' not in text:
        raise RuntimeError(f'{arch} VM did not finish (exit {done.returncode}):\n{text[-3000:]}\n'
                           f'{done.stderr.decode("utf-8", "replace")[-1000:]}')
    results = {}
    for key, body in re.findall(r'^@@BEGIN (\S+)\n(.*?)^@@END \1$', text, re.M | re.S):
        def blob(name):
            m = re.search(rf'^@@{name}\n(.*?)(?=^@@)', body + '@@', re.M | re.S)
            return base64.b64decode(''.join(m.group(1).split())).decode('utf-8', 'replace') if m else ''
        m = re.search(r'^@@RUN (\d+)$', body, re.M)
        if m:
            results[key] = (True, '', int(m.group(1)), blob('OUT'), blob('ERR'))
        else:
            results[key] = (False, blob('BUILD'), None, '', '')
    return results


SMOKE = {
    'x86_64': '''.intel_syntax noprefix
    .section .rodata
fmt: .asciz "%s %.3f\\n"
name: .asciz "x86-64"
    .text
    .globl main
main:
    push rbp
    mov rbp, rsp
    lea rdi, [rip + fmt]
    lea rsi, [rip + name]
    mov rax, 0x4004000000000000
    movq xmm0, rax
    mov eax, 1
    call printf@PLT
    xor eax, eax
    pop rbp
    ret
    .section .note.GNU-stack,"",@progbits
''',
    'aarch64': '''    .section .rodata
fmt: .asciz "%s %.3f\\n"
name: .asciz "AArch64"
    .text
    .globl main
main:
    stp x29, x30, [sp, -16]!
    mov x29, sp
    adrp x0, fmt
    add x0, x0, :lo12:fmt
    adrp x1, name
    add x1, x1, :lo12:name
    fmov d0, 2.5
    bl printf
    mov w0, 0
    ldp x29, x30, [sp], 16
    ret
    .section .note.GNU-stack,"",%progbits
''',
}


def main(args):
    if args == ['fetch']:
        records = fetch()
        print(f'{len(records)} files verified and locked in {LOCK.name}')
        return 0
    if args == ['verify']:
        for arch in ARCHES:
            print(arch, 'ok' if locked(arch) else 'missing')
        return 0
    if args == ['smoke']:
        for arch in ARCHES:
            result = run(arch, {'smoke': SMOKE[arch]}, log=f'/dev/null')
            print(arch, result)
        return 0
    print(__doc__.strip().split('\n\n')[4])
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
