# SXTB — Signed extend byte

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/sxtb_sbfm.html)

This instruction extracts an 8-bit value from a register, sign-extends it to the size of the register, and writes the result to the destination register.

This is an alias of [SBFM](sbfm.md). This means:

- The encodings in this description are named to match the encodings of [SBFM](sbfm.md).
- The description of [SBFM](sbfm.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

| 31 | 30..29 | 28..23 | 22 | 21..16 | 15..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 00 (opc) | 100110 | N | 000000 (immr) | 000111 (imms) | Rn | Rd |

#### 32-bit encoding (sf == 0 && N == 0)

```asm
SXTB <Wd>, <Wn>
```

*is equivalent to*

```asm
SBFM <Wd>, <Wn>, #0, #7
```

*and is always the preferred disassembly.*

#### 64-bit encoding (sf == 1 && N == 1)

```asm
SXTB <Xd>, <Wn>
```

*is equivalent to*

```asm
SBFM <Xd>, <Xn>, #0, #7
```

*and is always the preferred disassembly.*

## Assembler Symbols

- **`<Wd>`**: Is the 32-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Wn>`**: Is the 32-bit name of the general-purpose source register, encoded in the "Rn" field.
- **`<Xd>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rd" field.

### Operation

The description of [SBFM](sbfm.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [SBFM](sbfm.md) gives the operational information for this instruction.
