# CBLE (register) — Compare signed less than or equal to register and branch

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/cble_regs.html)

This instruction compares the signed values in two registers, and conditionally branches to a label at a PC-relative offset if the second value is less than or equal to the first. This instruction provides a hint that this is not a subroutine call or return. This instruction does not affect the condition flags.

This is a pseudo-instruction of [CB\<cc\> (register)](cbcc_regs.md). This means:

- The encodings in this description are named to match the encodings of [CB\<cc\> (register)](cbcc_regs.md).
- The assembler syntax is used only for assembly, and is not used on disassembly.
- The description of [CB\<cc\> (register)](cbcc_regs.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### Branch class (FEAT_CMPBR)

| 31 | 30..24 | 23..21 | 20..16 | 15..14 | 13..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- |
| sf | 1110100 | 001 (cc) | Rm | 00 | imm9 | Rt |

#### 32-bit greater than or equal encoding (sf == 0)

```asm
CBLE <Wm>, <Wt>, <label>
```

*is equivalent to*

```asm
CBGE <Wt>, <Wm>, <label>
```

#### 64-bit greater than or equal encoding (sf == 1)

```asm
CBLE <Xm>, <Xt>, <label>
```

*is equivalent to*

```asm
CBGE <Xt>, <Xm>, <label>
```

## Assembler Symbols

- **`<Wm>`**: Is the 32-bit name of the second general-purpose source register, encoded in the "Rm" field.
- **`<Wt>`**: Is the 32-bit name of the general-purpose register to be tested, encoded in the "Rt" field.
- **`<label>`**: Is the program label to be conditionally branched to. Its offset from the address of this instruction, in the range -1024 to 1020, is encoded as "imm9" times 4.
- **`<Xm>`**: Is the 64-bit name of the second general-purpose source register, encoded in the "Rm" field.
- **`<Xt>`**: Is the 64-bit name of the general-purpose register to be tested, encoded in the "Rt" field.

### Operation

The description of [CB\<cc\> (register)](cbcc_regs.md) gives the operational pseudocode for this instruction.
