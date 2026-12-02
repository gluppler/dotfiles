# The guide's programs

Each folder holds one chapter's worked programs. A program `<key>` exists as
`<key>.c`, `<key>.rs`, `<key>.go`, `<key>.py`, often `<key>.v` (Verilog), and
`<key>.x86.s` and `<key>.arm.s` (assembly). The page shows them as tabs, prints
the Python version's output under them, and `build.py --check-code` builds and
runs every version and fails unless each one prints exactly that output.

## Rules for every language

* Do the floating-point operations in the same order in every language, so the
  roundings match: `w * w`, not `w ** 2`; explicit loops; the same grouping.
* Print no e-notation, and avoid values that land on an exact binary rounding tie.
* C: `static const double PI = 3.14159265358979323846;`. Rust: annotate `f64`
  tuples and declare per-iteration variables inside the loop. Go: run gofmt.
  Verilog: no SystemVerilog keywords; round with `$rtoi(x + 0.5)`.

## Assembly

Both assembly versions target Linux with the C library, built with gcc:

```sh
gcc main.s -o main -lm && ./main
```

The check builds them with `gcc -Wa,--fatal-warnings` inside small Alpine Linux
virtual machines, one for each architecture (`asmvm.py`). A pass there is a VM
test: it says nothing about any particular physical machine.

Common to both:

* The header comment repeats the Python docstring, then names the target and
  the build command.
* Constants live in `.section .rodata`, each `.double` written exactly as the C
  writes it. The one exception is a product the C works out with no rounding, which
  may be stored as its value: `two_pi` (2 PI, exact because doubling only changes
  the exponent) and `minus_pi`. Tables of pointers live in `.section .data.rel.ro`, so the
  position-independent executable gcc builds by default needs no text relocations.
* The square root is the instruction (`sqrtsd`, `fsqrt`); every other function
  of the C maths library is called (`log`, `exp`, `pow`, `sin`, ...), hence `-lm`.
  `floor` is the one exception, done as gcc does it: AArch64 has the instruction
  (`frintm`), while x86-64 calls `floor`, since `roundsd` needs SSE4.1, which the
  base x86-64 instruction set does not include. Both give the exact answer.
* Doubles that must survive a call are kept on the stack: no floating-point
  register survives a call on x86-64, and only d8 to d15 do on AArch64.
* Small helpers take and return doubles in registers, as their comment says.
* The file ends with the `.note.GNU-stack` section, so the stack stays non-executable.

### x86-64

* Intel syntax: `.intel_syntax noprefix`, comments with `#`. No label and no
  `.equ` or `.set` name may share a register's name (`di`, `si`, `bp`, `cl`, ...)
  or an operator word (`near`, `far`, `short`, `ptr`, `offset`, `byte`, `word`,
  ...): `[rip + di]` reads as a register. `asmvm.x86_label_problems` checks this
  before anything is assembled.
* Labels are reached relative to the instruction pointer, `lea rdi, [rip + fmt]`,
  and the C library through the PLT, `call printf@PLT`.
* System V calling convention. Before a variadic call, `eax` holds how many
  vector registers carry arguments; doubles go in xmm0, xmm1, ... in order,
  integers and pointers in rdi, rsi, rdx, rcx, r8, r9.
* The stack is 16-byte aligned at every call. rbx, rbp and r12 to r15 belong
  to the caller.
* `fabs` is `andpd` with a sign mask; comparisons use `comisd` and the unsigned
  conditions (`ja`, `jae`, `jb`, `jbe`).

### AArch64

* Every instruction is written as Jon's Arm Reference (`library/arm-reference`)
  writes it: immediates carry their `#` (`fmov d0, #1.0`, `[sp, #16]`,
  `lsl #3`, `#:lo12:sym`). `armref.py` reads the assembler syntax lines of
  every page in the reference's archive and stops the build if any instruction,
  with the macros expanded and each `.equ` constant read as its value, matches
  none of them. The page lists the instructions a program uses, linked to their
  pages in the offline reference.
* Two macros reach labels: `lad reg, sym` (the address, `adrp` then `add`) and
  `ldd reg, sym` (a double stored there, `adrp x16` then `ldr`).
* Procedure Call Standard: arguments in x0 to x7 and d0 to d7, in order, also
  for variadic calls on Linux. x19 to x28, x29, x30 and d8 to d15 belong to the
  caller. Frames open with `stp x29, x30, [sp, #-N]!` and keep sp 16-byte aligned.
* Comments with `//`; `fcmp` then `csel`, `fcsel` or `b.<cond>` with the
  floating-point conditions (`mi` for less than, `gt`, `ge`).
