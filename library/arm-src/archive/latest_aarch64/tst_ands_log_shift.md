# TST (shifted register) — Test (shifted register)

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/tst_ands_log_shift.html)

This instruction performs a bitwise AND between a register value and an optionally-shifted register value. It updates the condition flags based on the result, and discards the result.

This is an alias of [ANDS (shifted register)](ands_log_shift.md). This means:

- The encodings in this description are named to match the encodings of [ANDS (shifted register)](ands_log_shift.md).
- The description of [ANDS (shifted register)](ands_log_shift.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

| 31 | 30..29 | 28..24 | 23..22 | 21 | 20..16 | 15..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 11 (opc) | 01010 | shift | 0 (N) | Rm | imm6 | Rn | 11111 (Rd) |

#### 32-bit encoding (sf == 0)

```asm
TST <Wn>, <Wm>{, <shift> #<amount>}
```

*is equivalent to*

```asm
ANDS WZR, <Wn>, <Wm>{, <shift> #<amount>}
```

*and is always the preferred disassembly.*

#### 64-bit encoding (sf == 1)

```asm
TST <Xn>, <Xm>{, <shift> #<amount>}
```

*is equivalent to*

```asm
ANDS XZR, <Xn>, <Xm>{, <shift> #<amount>}
```

*and is always the preferred disassembly.*

## Assembler Symbols

- **`<Wn>`**: Is the 32-bit name of the first general-purpose source register, encoded in the "Rn" field.
- **`<Wm>`**: Is the 32-bit name of the second general-purpose source register, encoded in the "Rm" field.
- **`<shift>`**: Is the optional shift to be applied to the final source, defaulting to LSL and encoded in "shift":

  | shift | \<shift\> |
  | --- | --- |
  | 00 | LSL |
  | 01 | LSR |
  | 10 | ASR |
  | 11 | ROR |
- **`<amount>`**: For the "32-bit" variant: is the shift amount, in the range 0 to 31, defaulting to 0 and encoded in the "imm6" field.
- **`<amount>`**: For the "64-bit" variant: is the shift amount, in the range 0 to 63, defaulting to 0 and encoded in the "imm6" field.
- **`<Xn>`**: Is the 64-bit name of the first general-purpose source register, encoded in the "Rn" field.
- **`<Xm>`**: Is the 64-bit name of the second general-purpose source register, encoded in the "Rm" field.

### Operation

The description of [ANDS (shifted register)](ands_log_shift.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [ANDS (shifted register)](ands_log_shift.md) gives the operational information for this instruction.
