# MOV (to/from SP) — Move register value to or from SP

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/mov_add_addsub_imm.html)

This instruction copies the value of a register to or from the stack pointer.

This is an alias of [ADD (immediate)](add_addsub_imm.md). This means:

- The encodings in this description are named to match the encodings of [ADD (immediate)](add_addsub_imm.md).
- The description of [ADD (immediate)](add_addsub_imm.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

| 31 | 30 | 29 | 28..23 | 22 | 21..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 0 (op) | 0 (S) | 100010 | 0 (sh) | 000000000000 (imm12) | Rn | Rd |

#### 32-bit encoding (sf == 0)

```asm
MOV <Wd|WSP>, <Wn|WSP>
```

*is equivalent to*

```asm
ADD <Wd|WSP>, <Wn|WSP>, #0
```

*and is the preferred disassembly when `Rd == '11111' || Rn == '11111'`.*

#### 64-bit encoding (sf == 1)

```asm
MOV <Xd|SP>, <Xn|SP>
```

*is equivalent to*

```asm
ADD <Xd|SP>, <Xn|SP>, #0
```

*and is the preferred disassembly when `Rd == '11111' || Rn == '11111'`.*

## Assembler Symbols

- **`<Wd|WSP>`**: Is the 32-bit name of the destination general-purpose register or stack pointer, encoded in the "Rd" field.
- **`<Wn|WSP>`**: Is the 32-bit name of the source general-purpose register or stack pointer, encoded in the "Rn" field.
- **`<Xd|SP>`**: Is the 64-bit name of the destination general-purpose register or stack pointer, encoded in the "Rd" field.
- **`<Xn|SP>`**: Is the 64-bit name of the source general-purpose register or stack pointer, encoded in the "Rn" field.

### Operation

The description of [ADD (immediate)](add_addsub_imm.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [ADD (immediate)](add_addsub_imm.md) gives the operational information for this instruction.
