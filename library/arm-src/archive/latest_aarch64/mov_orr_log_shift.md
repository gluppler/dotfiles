# MOV (register) — Move register value

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/mov_orr_log_shift.html)

This instruction copies the value in a source register to the destination register.

This is an alias of [ORR (shifted register)](orr_log_shift.md). This means:

- The encodings in this description are named to match the encodings of [ORR (shifted register)](orr_log_shift.md).
- The description of [ORR (shifted register)](orr_log_shift.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

| 31 | 30..29 | 28..24 | 23..22 | 21 | 20..16 | 15..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 01 (opc) | 01010 | 00 (shift) | 0 (N) | Rm | 000000 (imm6) | 11111 (Rn) | Rd |

#### 32-bit encoding (sf == 0)

```asm
MOV <Wd>, <Wm>
```

*is equivalent to*

```asm
ORR <Wd>, WZR, <Wm>
```

*and is always the preferred disassembly.*

#### 64-bit encoding (sf == 1)

```asm
MOV <Xd>, <Xm>
```

*is equivalent to*

```asm
ORR <Xd>, XZR, <Xm>
```

*and is always the preferred disassembly.*

## Assembler Symbols

- **`<Wd>`**: Is the 32-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Wm>`**: Is the 32-bit name of the general-purpose source register, encoded in the "Rm" field.
- **`<Xd>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Xm>`**: Is the 64-bit name of the general-purpose source register, encoded in the "Rm" field.

### Operation

The description of [ORR (shifted register)](orr_log_shift.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [ORR (shifted register)](orr_log_shift.md) gives the operational information for this instruction.
