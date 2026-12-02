# CMP (shifted register) — Compare (shifted register)

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/cmp_subs_addsub_shift.html)

This instruction subtracts an optionally-shifted register value from a register value. It updates the condition flags based on the result, and discards the result.

This is an alias of [SUBS (shifted register)](subs_addsub_shift.md). This means:

- The encodings in this description are named to match the encodings of [SUBS (shifted register)](subs_addsub_shift.md).
- The description of [SUBS (shifted register)](subs_addsub_shift.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

| 31 | 30 | 29 | 28..24 | 23..22 | 21 | 20..16 | 15..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 1 (op) | 1 (S) | 01011 | shift | 0 | Rm | imm6 | Rn | 11111 (Rd) |

#### 32-bit encoding (sf == 0)

```asm
CMP <Wn>, <Wm>{, <shift> #<amount>}
```

*is equivalent to*

```asm
SUBS WZR, <Wn>, <Wm>{, <shift> #<amount>}
```

*and is always the preferred disassembly.*

#### 64-bit encoding (sf == 1)

```asm
CMP <Xn>, <Xm>{, <shift> #<amount>}
```

*is equivalent to*

```asm
SUBS XZR, <Xn>, <Xm>{, <shift> #<amount>}
```

*and is always the preferred disassembly.*

## Assembler Symbols

- **`<Wn>`**: Is the 32-bit name of the first general-purpose source register, encoded in the "Rn" field.
- **`<Wm>`**: Is the 32-bit name of the second general-purpose source register, encoded in the "Rm" field.
- **`<shift>`**: Is the optional shift type to be applied to the second source operand, defaulting to LSL and encoded in "shift":

  | shift | \<shift\> |
  | --- | --- |
  | 00 | LSL |
  | 01 | LSR |
  | 10 | ASR |
  | 11 | RESERVED |
- **`<amount>`**: For the "32-bit" variant: is the shift amount, in the range 0 to 31, defaulting to 0 and encoded in the "imm6" field.
- **`<amount>`**: For the "64-bit" variant: is the shift amount, in the range 0 to 63, defaulting to 0 and encoded in the "imm6" field.
- **`<Xn>`**: Is the 64-bit name of the first general-purpose source register, encoded in the "Rn" field.
- **`<Xm>`**: Is the 64-bit name of the second general-purpose source register, encoded in the "Rm" field.

### Operation

The description of [SUBS (shifted register)](subs_addsub_shift.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [SUBS (shifted register)](subs_addsub_shift.md) gives the operational information for this instruction.
