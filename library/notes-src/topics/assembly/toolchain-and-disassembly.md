# Assembler, Linker & Disassembly

Save one source block as `example.s`. In a development shell with LLVM, choose the command for that block to inspect its encoding without running it.

```sh
llvm-mc --triple=x86_64-unknown-linux-gnu --show-encoding example.s
llvm-mc --triple=thumbv6m-none-eabi --show-encoding example.s
llvm-mc --triple=aarch64-none-elf --show-encoding example.s
llvm-mc --triple=mipsel-none-elf --show-encoding example.s
```

Use `llvm-mc --help` for options and `llvm-mc --version` for the targets built into your copy.

## ELF Inspection & Disassembly

```sh
as -o example.o example.s
ld -o example example.o
readelf -h -S -s example
objdump -d -M intel example
gdb -batch -ex "disassemble add_two" example
```

Keep the exact CPU manual and board datasheet locally for registers, privilege levels, and timing.
