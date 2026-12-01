# LSR (register) — Logical shift right (register)

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/lsr_lsrv.html)

This instruction shifts a register value right by a variable number of bits, shifting in zeros, and writes the result to the destination register. The value of the second source register modulo the register size in bits gives the number of bits by which the first source register is right-shifted.

This is an alias of [LSRV](lsrv.md). This means:

- The encodings in this description are named to match the encodings of [LSRV](lsrv.md).
- The description of [LSRV](lsrv.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

| 31 | 30 | 29 | 28..21 | 20..16 | 15..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 0 | 0 (S) | 11010110 | Rm | 0010 | 01 (op2) | Rn | Rd |

#### 32-bit encoding (sf == 0)

```asm
LSR <Wd>, <Wn>, <Wm>
```

*is equivalent to*

```asm
LSRV <Wd>, <Wn>, <Wm>
```

*and is always the preferred disassembly.*

#### 64-bit encoding (sf == 1)

```asm
LSR <Xd>, <Xn>, <Xm>
```

*is equivalent to*

```asm
LSRV <Xd>, <Xn>, <Xm>
```

*and is always the preferred disassembly.*

## Assembler Symbols

- **`<Wd>`**: Is the 32-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Wn>`**: Is the 32-bit name of the first general-purpose source register, encoded in the "Rn" field.
- **`<Wm>`**: Is the 32-bit name of the second general-purpose source register holding a shift amount from 0 to 31 in its bottom 5 bits, encoded in the "Rm" field.
- **`<Xd>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Xn>`**: Is the 64-bit name of the first general-purpose source register, encoded in the "Rn" field.
- **`<Xm>`**: Is the 64-bit name of the second general-purpose source register holding a shift amount from 0 to 63 in its bottom 6 bits, encoded in the "Rm" field.

### Operation

The description of [LSRV](lsrv.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [LSRV](lsrv.md) gives the operational information for this instruction.
