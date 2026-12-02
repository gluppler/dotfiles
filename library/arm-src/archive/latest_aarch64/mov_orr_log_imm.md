# MOV (bitmask immediate) — Move bitmask immediate value

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/mov_orr_log_imm.html)

This instruction writes a bitmask immediate value to a register.

This is an alias of [ORR (immediate)](orr_log_imm.md). This means:

- The encodings in this description are named to match the encodings of [ORR (immediate)](orr_log_imm.md).
- The description of [ORR (immediate)](orr_log_imm.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

| 31 | 30..29 | 28..23 | 22 | 21..16 | 15..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 01 (opc) | 100100 | N | immr | imms | 11111 (Rn) | Rd |

#### 32-bit encoding (sf == 0 && N == 0)

```asm
MOV <Wd|WSP>, #<imm>
```

*is equivalent to*

```asm
ORR <Wd|WSP>, WZR, #<imm>
```

*and is the preferred disassembly when `!MoveWidePreferred(sf, N, imms, immr)`.*

#### 64-bit encoding (sf == 1)

```asm
MOV <Xd|SP>, #<imm>
```

*is equivalent to*

```asm
ORR <Xd|SP>, XZR, #<imm>
```

*and is the preferred disassembly when `!MoveWidePreferred(sf, N, imms, immr)`.*

## Assembler Symbols

- **`<Wd|WSP>`**: Is the 32-bit name of the destination general-purpose register or stack pointer, encoded in the "Rd" field.
- **`<imm>`**: For the "32-bit" variant: is the bitmask immediate, encoded in "imms:immr", but excluding values which could be encoded by MOVZ or MOVN.
- **`<imm>`**: For the "64-bit" variant: is the bitmask immediate, encoded in "N:imms:immr", but excluding values which could be encoded by MOVZ or MOVN.
- **`<Xd|SP>`**: Is the 64-bit name of the destination general-purpose register or stack pointer, encoded in the "Rd" field.

### Operation

The description of [ORR (immediate)](orr_log_imm.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [ORR (immediate)](orr_log_imm.md) gives the operational information for this instruction.
