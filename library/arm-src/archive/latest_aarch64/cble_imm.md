# CBLE (immediate) — Compare signed less than or equal to immediate and branch

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/cble_imm.html)

This instruction compares the signed value in a register with an immediate, and conditionally branches to a label at a PC-relative offset if the register value is less than or equal to the immediate. This instruction provides a hint that this is not a subroutine call or return. This instruction does not affect the condition flags.

This is a pseudo-instruction of [CB\<cc\> (immediate)](cbcc_imm.md). This means:

- The encodings in this description are named to match the encodings of [CB\<cc\> (immediate)](cbcc_imm.md).
- The assembler syntax is used only for assembly, and is not used on disassembly.
- The description of [CB\<cc\> (immediate)](cbcc_imm.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### Branch class (FEAT_CMPBR)

| 31 | 30..24 | 23..21 | 20..15 | 14 | 13..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- |
| sf | 1110101 | 001 (cc) | imm6 | 0 | imm9 | Rt |

#### 32-bit less than encoding (sf == 0)

```asm
CBLE <Wt>, #<imms1>, <label>
```

*is equivalent to*

```asm
CBLT <Wt>, #<imm>, <label>
```

#### 64-bit less than encoding (sf == 1)

```asm
CBLE <Xt>, #<imms1>, <label>
```

*is equivalent to*

```asm
CBLT <Xt>, #<imm>, <label>
```

## Assembler Symbols

- **`<Wt>`**: Is the 32-bit name of the general-purpose register to be tested, encoded in the "Rt" field.
- **`<imms1>`**: Is a signed immediate, in the range -1 to 62, encoded as "imm6" minus 1.
- **`<label>`**: Is the program label to be conditionally branched to. Its offset from the address of this instruction, in the range -1024 to 1020, is encoded as "imm9" times 4.
- **`<Xt>`**: Is the 64-bit name of the general-purpose register to be tested, encoded in the "Rt" field.

### Operation

The description of [CB\<cc\> (immediate)](cbcc_imm.md) gives the operational pseudocode for this instruction.
