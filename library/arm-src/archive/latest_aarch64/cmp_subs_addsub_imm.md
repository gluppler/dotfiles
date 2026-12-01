# CMP (immediate) — Compare (immediate)

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/cmp_subs_addsub_imm.html)

This instruction subtracts an optionally-shifted immediate value from a register value. It updates the condition flags based on the result, and discards the result.

This is an alias of [SUBS (immediate)](subs_addsub_imm.md). This means:

- The encodings in this description are named to match the encodings of [SUBS (immediate)](subs_addsub_imm.md).
- The description of [SUBS (immediate)](subs_addsub_imm.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

| 31 | 30 | 29 | 28..23 | 22 | 21..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 1 (op) | 1 (S) | 100010 | sh | imm12 | Rn | 11111 (Rd) |

#### 32-bit encoding (sf == 0)

```asm
CMP <Wn|WSP>, #<imm>{, <shift>}
```

*is equivalent to*

```asm
SUBS WZR, <Wn|WSP>, #<imm>{, <shift>}
```

*and is always the preferred disassembly.*

#### 64-bit encoding (sf == 1)

```asm
CMP <Xn|SP>, #<imm>{, <shift>}
```

*is equivalent to*

```asm
SUBS XZR, <Xn|SP>, #<imm>{, <shift>}
```

*and is always the preferred disassembly.*

## Assembler Symbols

- **`<Wn|WSP>`**: Is the 32-bit name of the source general-purpose register or stack pointer, encoded in the "Rn" field.
- **`<imm>`**: Is an unsigned immediate, in the range 0 to 4095, encoded in the "imm12" field.
- **`<shift>`**: Is the optional left shift to apply to the immediate, defaulting to LSL #0 and encoded in "sh":

  | sh | \<shift\> |
  | --- | --- |
  | 0 | LSL #0 |
  | 1 | LSL #12 |
- **`<Xn|SP>`**: Is the 64-bit name of the source general-purpose register or stack pointer, encoded in the "Rn" field.

### Operation

The description of [SUBS (immediate)](subs_addsub_imm.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [SUBS (immediate)](subs_addsub_imm.md) gives the operational information for this instruction.
