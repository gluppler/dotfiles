# UMNEGL — Unsigned multiply-negate long

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/umnegl_umsubl.html)

This instruction multiplies two 32-bit register values, negates the product, and writes the result to the 64-bit destination register.

This is an alias of [UMSUBL](umsubl.md). This means:

- The encodings in this description are named to match the encodings of [UMSUBL](umsubl.md).
- The description of [UMSUBL](umsubl.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

| 31 | 30..29 | 28 | 27..25 | 24 | 23 | 22..21 | 20..16 | 15 | 14..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 (sf) | 00 (op54) | 1 | 101 | 1 | 1 (U) | 01 | Rm | 1 (o0) | 11111 (Ra) | Rn | Rd |

#### Encoding

```asm
UMNEGL <Xd>, <Wn>, <Wm>
```

*is equivalent to*

```asm
UMSUBL <Xd>, <Wn>, <Wm>, XZR
```

*and is always the preferred disassembly.*

## Assembler Symbols

- **`<Xd>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Wn>`**: Is the 32-bit name of the first general-purpose source register holding the multiplicand, encoded in the "Rn" field.
- **`<Wm>`**: Is the 32-bit name of the second general-purpose source register holding the multiplier, encoded in the "Rm" field.

### Operation

The description of [UMSUBL](umsubl.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [UMSUBL](umsubl.md) gives the operational information for this instruction.
