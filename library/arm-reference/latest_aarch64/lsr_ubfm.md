# LSR (immediate) — Logical shift right (immediate)

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/lsr_ubfm.html)

This instruction shifts a register value right by an immediate number of bits, shifting in zeros, and writes the result to the destination register.

This is an alias of [UBFM](ubfm.md). This means:

- The encodings in this description are named to match the encodings of [UBFM](ubfm.md).
- The description of [UBFM](ubfm.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

| 31 | 30..29 | 28..23 | 22 | 21..16 | 15..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 10 (opc) | 100110 | N | immr | x11111 (imms) | Rn | Rd |

#### 32-bit encoding (sf == 0 && N == 0 && imms == 011111)

```asm
LSR <Wd>, <Wn>, #<shift>
```

*is equivalent to*

```asm
UBFM <Wd>, <Wn>, #<shift>, #31
```

*and is always the preferred disassembly.*

#### 64-bit encoding (sf == 1 && N == 1 && imms == 111111)

```asm
LSR <Xd>, <Xn>, #<shift>
```

*is equivalent to*

```asm
UBFM <Xd>, <Xn>, #<shift>, #63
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

The description of [UBFM](ubfm.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [UBFM](ubfm.md) gives the operational information for this instruction.
