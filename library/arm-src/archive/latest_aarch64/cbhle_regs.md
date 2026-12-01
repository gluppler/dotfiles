# CBHLE — Compare signed less than or equal to halfwords and branch

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/cbhle_regs.html)

This instruction compares the signed halfword values in two registers, and conditionally branches to a label at a PC-relative offset if the second value is less than or equal to the first. This instruction provides a hint that this is not a subroutine call or return. This instruction does not affect the condition flags.

This is a pseudo-instruction of [CBH\<cc\>](cbhcc_regs.md). This means:

- The encodings in this description are named to match the encodings of [CBH\<cc\>](cbhcc_regs.md).
- The assembler syntax is used only for assembly, and is not used on disassembly.
- The description of [CBH\<cc\>](cbhcc_regs.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### Branch class (FEAT_CMPBR)

| 31..29 | 28..26 | 25..24 | 23..21 | 20..16 | 15 | 14 | 13..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 011 | 101 | 00 | 001 (cc) | Rm | 1 | 1 (H) | imm9 | Rt |

#### Encoding

```asm
CBHLE <Wm>, <Wt>, <label>
```

*is equivalent to*

```asm
CBHGE <Wt>, <Wm>, <label>
```

## Assembler Symbols

- **`<Wm>`**: Is the 32-bit name of the second general-purpose source register, encoded in the "Rm" field.
- **`<Wt>`**: Is the 32-bit name of the general-purpose register to be tested, encoded in the "Rt" field.
- **`<label>`**: Is the program label to be conditionally branched to. Its offset from the address of this instruction, in the range -1024 to 1020, is encoded as "imm9" times 4.

### Operation

The description of [CBH\<cc\>](cbhcc_regs.md) gives the operational pseudocode for this instruction.
