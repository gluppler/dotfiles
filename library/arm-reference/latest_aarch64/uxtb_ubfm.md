# UXTB — Unsigned extend byte

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/uxtb_ubfm.html)

This instruction extracts an 8-bit value from a register, zero-extends it to the size of the register, and writes the result to the destination register.

This is an alias of [UBFM](ubfm.md). This means:

- The encodings in this description are named to match the encodings of [UBFM](ubfm.md).
- The description of [UBFM](ubfm.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

| 31 | 30..29 | 28..26 | 25..23 | 22 | 21..16 | 15..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 (sf) | 10 (opc) | 100 | 110 | 0 (N) | 000000 (immr) | 000111 (imms) | Rn | Rd |

#### Encoding

```asm
UXTB <Wd>, <Wn>
```

*is equivalent to*

```asm
UBFM <Wd>, <Wn>, #0, #7
```

*and is always the preferred disassembly.*

## Assembler Symbols

- **`<Wd>`**: Is the 32-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Wn>`**: Is the 32-bit name of the general-purpose source register, encoded in the "Rn" field.

### Operation

The description of [UBFM](ubfm.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [UBFM](ubfm.md) gives the operational information for this instruction.
