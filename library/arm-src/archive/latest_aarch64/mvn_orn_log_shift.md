# MVN — Bitwise NOT

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/mvn_orn_log_shift.html)

This instruction writes the bitwise inverse of a register value to the destination register.

This is an alias of [ORN (shifted register)](orn_log_shift.md). This means:

- The encodings in this description are named to match the encodings of [ORN (shifted register)](orn_log_shift.md).
- The description of [ORN (shifted register)](orn_log_shift.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

| 31 | 30..29 | 28..24 | 23..22 | 21 | 20..16 | 15..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 01 (opc) | 01010 | shift | 1 (N) | Rm | imm6 | 11111 (Rn) | Rd |

#### 32-bit encoding (sf == 0)

```asm
MVN <Wd>, <Wm>{, <shift> #<amount>}
```

*is equivalent to*

```asm
ORN <Wd>, WZR, <Wm>{, <shift> #<amount>}
```

*and is always the preferred disassembly.*

#### 64-bit encoding (sf == 1)

```asm
MVN <Xd>, <Xm>{, <shift> #<amount>}
```

*is equivalent to*

```asm
ORN <Xd>, XZR, <Xm>{, <shift> #<amount>}
```

*and is always the preferred disassembly.*

## Assembler Symbols

- **`<Wd>`**: Is the 32-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Wm>`**: Is the 32-bit name of the general-purpose source register, encoded in the "Rm" field.
- **`<shift>`**: Is the optional shift to be applied to the final source, defaulting to LSL and encoded in "shift":

  | shift | \<shift\> |
  | --- | --- |
  | 00 | LSL |
  | 01 | LSR |
  | 10 | ASR |
  | 11 | ROR |
- **`<amount>`**: For the "32-bit" variant: is the shift amount, in the range 0 to 31, defaulting to 0 and encoded in the "imm6" field.
- **`<amount>`**: For the "64-bit" variant: is the shift amount, in the range 0 to 63, defaulting to 0 and encoded in the "imm6" field.
- **`<Xd>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Xm>`**: Is the 64-bit name of the general-purpose source register, encoded in the "Rm" field.

### Operation

The description of [ORN (shifted register)](orn_log_shift.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [ORN (shifted register)](orn_log_shift.md) gives the operational information for this instruction.
