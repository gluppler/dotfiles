import json
import os
import subprocess
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
NIX = ["nix", "--extra-experimental-features", "nix-command flakes"]
RUST_HOST = """
cargo new --quiet --bin --vcs none sample
cd sample
echo 'fn main() {}' > build.rs
cargo run --quiet --offline
"""
CHECKS = {
    "rust": RUST_HOST,
    "rust-embedded": RUST_HOST + """
echo '#![no_std] pub fn sample() -> u32 { 42 }' > board.rs
for target in thumbv6m-none-eabi thumbv7m-none-eabi thumbv7em-none-eabi thumbv7em-none-eabihf \
              thumbv8m.main-none-eabihf riscv32imc-unknown-none-elf riscv32imac-unknown-none-elf; do
    rustc --target "$target" --crate-type lib --emit=obj board.rs -o "$target.o"
done
""",
    "native": """
echo 'int main(void) { return 0; }' | clang -x c - -o c-test
./c-test
echo 'int main() {}' | clang++ -x c++ - -o cpp-test
./cpp-test
echo nop > x86.asm
nasm -f elf64 -o x86.o x86.asm
for target in arm-none-eabi mips-none-elf; do
    echo nop | llvm-mc --triple="$target" --filetype=obj -o "$target.o"
done
""",
    "wasm": """
echo '#include <stdint.h>' > sample.c
echo 'uint32_t answer(void) { return 42; }' >> sample.c
clang --target=wasm32 -ffreestanding -c sample.c -o sample.o
wasm-ld --no-entry --export=answer sample.o -o sample.wasm
wasm-validate sample.wasm
wasm-interp sample.wasm --run-all-exports | grep -F 'i32:42'
""",
    "go": """
test "$HOME" -ef "$PWD"
go telemetry off
printf 'package main\\nfunc main() {}\\n' > main.go
GOPROXY=off go run main.go
gopls version
dlv version
""",
    "python": """
echo 'print(42)' > main.py
python3 main.py
pyright main.py
""",
    "kernel": """
echo 'int main(void) { return 0; }' | gcc -g -x c - -o probe
./probe
pahole --version
pkg-config --exists libelf openssl
""",
    "embedded": """
echo 'int sample(void) { return 42; }' > sample.c
arm-none-eabi-gcc -mcpu=cortex-m0 -mthumb -c sample.c -o arm.o
riscv32-none-elf-gcc -march=rv32imac -mabi=ilp32 -c sample.c -o riscv.o
probe-rs --version
""",
    "zephyr": """
west --version
test "$ZEPHYR_TOOLCHAIN_VARIANT" = gnuarmemb
"$GNUARMEMB_TOOLCHAIN_PATH/bin/arm-none-eabi-gcc" --version
python3 -c 'import elftools, serial, yaml'
dtc --version
""",
    "nix": "nixd --version",
    "electronics": "openocd --version\nsigrok-cli --version",
    "virtualization": "qemu-system-x86_64 --version",
    "network": "ip -V\nethtool --version\ntcpdump --version",
}


def main():
    names = json.loads(subprocess.check_output([
        *NIX, "eval", "--no-update-lock-file", "--json", "--apply", "builtins.attrNames",
        f"{ROOT}#devShells.x86_64-linux",
    ]))
    if set(names) != CHECKS.keys():
        raise SystemExit(f"Shells and checks differ: {set(names) ^ CHECKS.keys()}")
    for name, command in CHECKS.items():
        print(f"Checking {name}", flush=True)
        with tempfile.TemporaryDirectory() as work:
            subprocess.run([
                *NIX, "develop", "--no-update-lock-file", "--ignore-env", "--keep-env-var", "HOME",
                f"{ROOT}#{name}", "--command", "bash", "-euo", "pipefail", "-c", command,
            ], cwd=work, env=os.environ | {"HOME": work}, check=True)


if __name__ == "__main__":
    main()
