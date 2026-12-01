# MNEG — Multiply-negate

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/mneg_msub.html)

This instruction multiplies two register values, negates the product, and writes the result to the destination register.

This is an alias of [MSUB](msub.md). This means:

- The encodings in this description are named to match the encodings of [MSUB](msub.md).
- The description of [MSUB](msub.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

| 31 | 30..29 | 28..24 | 23..21 | 20..16 | 15 | 14..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 00 (op54) | 11011 | 000 (op31) | Rm | 1 (o0) | 11111 (Ra) | Rn | Rd |

#### 32-bit encoding (sf == 0)

```asm
MNEG <Wd>, <Wn>, <Wm>
```

*is equivalent to*

```asm
MSUB <Wd>, <Wn>, <Wm>, WZR
```

*and is always the preferred disassembly.*

#### 64-bit encoding (sf == 1)

```asm
MNEG <Xd>, <Xn>, <Xm>
```

*is equivalent to*

```asm
MSUB <Xd>, <Xn>, <Xm>, XZR
```

*and is always the preferred disassembly.*

## Assembler Symbols

- **`<Wd>`**: Is the 32-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Wn>`**: Is the 32-bit name of the first general-purpose source register holding the multiplicand, encoded in the "Rn" field.
- **`<Wm>`**: Is the 32-bit name of the second general-purpose source register holding the multiplier, encoded in the "Rm" field.
- **`<Xd>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Xn>`**: Is the 64-bit name of the first general-purpose source register holding the multiplicand, encoded in the "Rn" field.
- **`<Xm>`**: Is the 64-bit name of the second general-purpose source register holding the multiplier, encoded in the "Rm" field.

### Operation

The description of [MSUB](msub.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [MSUB](msub.md) gives the operational information for this instruction.
