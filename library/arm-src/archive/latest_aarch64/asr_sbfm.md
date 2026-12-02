# ASR (immediate) — Arithmetic shift right (immediate)

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/asr_sbfm.html)

This instruction shifts a register value right by an immediate number of bits, shifting in copies of the sign bit in the upper bits and zeros in the lower bits, and writes the result to the destination register.

This is an alias of [SBFM](sbfm.md). This means:

- The encodings in this description are named to match the encodings of [SBFM](sbfm.md).
- The description of [SBFM](sbfm.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

| 31 | 30..29 | 28..23 | 22 | 21..16 | 15..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 00 (opc) | 100110 | N | immr | x11111 (imms) | Rn | Rd |

#### 32-bit encoding (sf == 0 && N == 0 && imms == 011111)

```asm
ASR <Wd>, <Wn>, #<shift>
```

*is equivalent to*

```asm
SBFM <Wd>, <Wn>, #<shift>, #31
```

*and is always the preferred disassembly.*

#### 64-bit encoding (sf == 1 && N == 1 && imms == 111111)

```asm
ASR <Xd>, <Xn>, #<shift>
```

*is equivalent to*

```asm
SBFM <Xd>, <Xn>, #<shift>, #63
```

*and is always the preferred disassembly.*

## Assembler Symbols

- **`<Wd>`**: Is the 32-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Wn>`**: Is the 32-bit name of the general-purpose source register, encoded in the "Rn" field.
- **`<shift>`**: For the "32-bit" variant: is the shift amount, in the range 0 to 31, encoded in the "immr" field.
- **`<shift>`**: For the "64-bit" variant: is the shift amount, in the range 0 to 63, encoded in the "immr" field.
- **`<Xd>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Xn>`**: Is the 64-bit name of the general-purpose source register, encoded in the "Rn" field.

### Operation

The description of [SBFM](sbfm.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [SBFM](sbfm.md) gives the operational information for this instruction.
