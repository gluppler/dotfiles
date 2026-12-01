# MUL — Multiply

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/mul_madd.html)

This instruction multiplies two register values and writes the result to the destination register.

This is an alias of [MADD](madd.md). This means:

- The encodings in this description are named to match the encodings of [MADD](madd.md).
- The description of [MADD](madd.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

| 31 | 30..29 | 28..24 | 23..21 | 20..16 | 15 | 14..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 00 (op54) | 11011 | 000 (op31) | Rm | 0 (o0) | 11111 (Ra) | Rn | Rd |

#### 32-bit encoding (sf == 0)

```asm
MUL <Wd>, <Wn>, <Wm>
```

*is equivalent to*

```asm
MADD <Wd>, <Wn>, <Wm>, WZR
```

*and is always the preferred disassembly.*

#### 64-bit encoding (sf == 1)

```asm
MUL <Xd>, <Xn>, <Xm>
```

*is equivalent to*

```asm
MADD <Xd>, <Xn>, <Xm>, XZR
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

The description of [MADD](madd.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [MADD](madd.md) gives the operational information for this instruction.
