# Calling Conventions & ABI Tables

These are separate functions for four calling conventions. Each adds its integer arguments in registers. Integer overflow wraps at the register width.

## ABI Register Summary

| ABI | Integer Arg Registers | Return Register | Callee-Saved Registers | Stack Alignment |
| --- | --- | --- | --- | --- |
| x86-64 System V | `rdi`, `rsi`, `rdx`, `rcx`, `r8`, `r9` | `rax`, `rdx` | `rbx`, `rbp`, `r12`–`r15` | 16 bytes at `call` |
| x86-64 Windows | `rcx`, `rdx`, `r8`, `r9` | `rax` | `rbx`, `rbp`, `rdi`, `rsi`, `r12`–`r15` | 16 bytes + 32-byte shadow |
| AArch64 AAPCS64 | `x0`–`x7` | `x0`–`x7` | `x19`–`x28`, `x29` (`fp`), `x30` (`lr`) | 16 bytes always (`sp`) |
| MIPS32 o32 | `$a0`–`$a3` | `$v0`, `$v1` | `$s0`–`$s7`, `$fp`, `$ra` | 8 bytes |

## x86-64, System V ABI, AT&T syntax

```asm
.text
.globl add_two
add_two:
    movq %rdi, %rax
    addq %rsi, %rax
    retq
```

## ARM Thumb, Cortex-M0

```asm
.syntax unified
.thumb
.text
.globl add_two
.thumb_func
add_two:
    adds r0, r0, r1
    bx lr
```

## AArch64

```asm
.text
.globl add_two
add_two:
    add x0, x0, x1
    ret
```

## MIPS32, o32 ABI

```asm
.set noreorder
.text
.globl add_two
add_two:
    addu $v0, $a0, $a1
    jr $ra
    nop
```

The last `nop` fills the MIPS branch delay slot. `addu` does not trap on signed overflow. Register meanings and instruction availability depend on the ABI and CPU; similar spellings across architectures are not interchangeable.
