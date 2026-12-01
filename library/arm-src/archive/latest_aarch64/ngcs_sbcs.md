# NGCS — Negate with carry, setting flags

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/ngcs_sbcs.html)

This instruction negates the sum of a register value and the value of NOT (Carry flag), and writes the result to the destination register. It updates the condition flags based on the result.

This is an alias of [SBCS](sbcs.md). This means:

- The encodings in this description are named to match the encodings of [SBCS](sbcs.md).
- The description of [SBCS](sbcs.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

| 31 | 30 | 29 | 28..21 | 20..16 | 15..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 1 (op) | 1 (S) | 11010000 | Rm | 000000 | 11111 (Rn) | Rd |

#### 32-bit encoding (sf == 0)

```asm
NGCS <Wd>, <Wm>
```

*is equivalent to*

```asm
SBCS <Wd>, WZR, <Wm>
```

*and is always the preferred disassembly.*

#### 64-bit encoding (sf == 1)

```asm
NGCS <Xd>, <Xm>
```

*is equivalent to*

```asm
SBCS <Xd>, XZR, <Xm>
```

*and is always the preferred disassembly.*

## Assembler Symbols

- **`<Wd>`**: Is the 32-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Wm>`**: Is the 32-bit name of the general-purpose source register, encoded in the "Rm" field.
- **`<Xd>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Xm>`**: Is the 64-bit name of the general-purpose source register, encoded in the "Rm" field.

### Operation

The description of [SBCS](sbcs.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [SBCS](sbcs.md) gives the operational information for this instruction.
