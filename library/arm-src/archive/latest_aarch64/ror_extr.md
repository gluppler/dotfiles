# ROR (immediate) — Rotate right (immediate)

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/ror_extr.html)

This instruction provides the value of the contents of a register rotated by a variable number of bits. The bits that are rotated off the right end are inserted into the vacated bit positions on the left.

This is an alias of [EXTR](extr.md). This means:

- The encodings in this description are named to match the encodings of [EXTR](extr.md).
- The description of [EXTR](extr.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

| 31 | 30..29 | 28..23 | 22 | 21 | 20..16 | 15..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 00 (op21) | 100111 | N | 0 (o0) | Rm | imms | Rn | Rd |

#### 32-bit encoding (sf == 0 && N == 0 && imms == 0xxxxx)

```asm
ROR <Wd>, <Ws>, #<shift>
```

*is equivalent to*

```asm
EXTR <Wd>, <Ws>, <Ws>, #<shift>
```

*and is the preferred disassembly when `Rn == Rm`.*

#### 64-bit encoding (sf == 1 && N == 1)

```asm
ROR <Xd>, <Xs>, #<shift>
```

*is equivalent to*

```asm
EXTR <Xd>, <Xs>, <Xs>, #<shift>
```

*and is the preferred disassembly when `Rn == Rm`.*

## Assembler Symbols

- **`<Wd>`**: Is the 32-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Ws>`**: Is the 32-bit name of the general-purpose source register, encoded in the "Rn" and "Rm" fields.
- **`<shift>`**: For the "32-bit" variant: is the amount by which to rotate, in the range 0 to 31, encoded in the "imms" field.
- **`<shift>`**: For the "64-bit" variant: is the amount by which to rotate, in the range 0 to 63, encoded in the "imms" field.
- **`<Xd>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Xs>`**: Is the 64-bit name of the general-purpose source register, encoded in the "Rn" and "Rm" fields.

### Operation

The description of [EXTR](extr.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [EXTR](extr.md) gives the operational information for this instruction.
