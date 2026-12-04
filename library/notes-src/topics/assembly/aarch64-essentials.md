# AArch64 Essentials

For full Armv8-A and Armv9-A instruction encodings and system registers, open [Jon's Arm Reference](../arm-reference/index.html).

## Register File

| Register | Width | Role in AAPCS64 |
| --- | --- | --- |
| `x0`–`x7` / `w0`–`w7` | 64 / 32 bit | Arguments and return values |
| `x8` | 64 bit | Indirect result location (`xr`), Linux syscall number |
| `x9`–`x15` | 64 bit | Caller-saved temporaries |
| `x16`, `x17` | 64 bit | Intra-procedure-call scratch (`ip0`, `ip1`) |
| `x18` | 64 bit | Platform register (avoid in portable code) |
| `x19`–`x28` | 64 bit | Callee-saved registers |
| `x29` (`fp`), `x30` (`lr`) | 64 bit | Frame pointer and link register |
| `sp`, `xzr`/`wzr` | 64 bit | Stack pointer (16-byte aligned) and zero register |

## Addressing Modes & Common Patterns

```asm
ldr x0, [x1]
ldr x0, [x1, #16]
ldr x0, [x1, #16]!
ldr x0, [x1], #16
ldp x29, x30, [sp, #-16]!
stp x29, x30, [sp], #16
```

## Linux AArch64 Syscall ABI

Place the syscall number in `x8`, arguments in `x0`–`x5`, and execute `svc #0`. Return value arrives in `x0`.
