# TST (immediate) — Test bits (immediate)

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/tst_ands_log_imm.html)

This instruction performs a bitwise AND between a register value and an immediate value, and discards the results. It updates the condition flags based on the result.

This is an alias of [ANDS (immediate)](ands_log_imm.md). This means:

- The encodings in this description are named to match the encodings of [ANDS (immediate)](ands_log_imm.md).
- The description of [ANDS (immediate)](ands_log_imm.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

| 31 | 30..29 | 28..23 | 22 | 21..16 | 15..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 11 (opc) | 100100 | N | immr | imms | Rn | 11111 (Rd) |

#### 32-bit encoding (sf == 0 && N == 0)

```asm
TST <Wn>, #<imm>
```

*is equivalent to*

```asm
ANDS WZR, <Wn>, #<imm>
```

*and is always the preferred disassembly.*

#### 64-bit encoding (sf == 1)

```asm
TST <Xn>, #<imm>
```

*is equivalent to*

```asm
ANDS XZR, <Xn>, #<imm>
```

*and is always the preferred disassembly.*

## Assembler Symbols

- **`<Wn>`**: Is the 32-bit name of the general-purpose source register, encoded in the "Rn" field.
- **`<imm>`**: Is the bitmask immediate. For encoding information, see *Logical (immediate)*.
- **`<Xn>`**: Is the 64-bit name of the general-purpose source register, encoded in the "Rn" field.

### Operation

The description of [ANDS (immediate)](ands_log_imm.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [ANDS (immediate)](ands_log_imm.md) gives the operational information for this instruction.
