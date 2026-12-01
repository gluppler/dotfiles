# CMN (extended register) — Compare negative (extended register)

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/cmn_adds_addsub_ext.html)

This instruction adds a register value and a sign-extended or zero-extended register value, followed by an optional left shift amount. The argument that is extended from the \<Rm\> register can be a byte, halfword, word, or doubleword. It updates the condition flags based on the result, and discards the result.

This is an alias of [ADDS (extended register)](adds_addsub_ext.md). This means:

- The encodings in this description are named to match the encodings of [ADDS (extended register)](adds_addsub_ext.md).
- The description of [ADDS (extended register)](adds_addsub_ext.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

| 31 | 30 | 29 | 28..24 | 23..22 | 21 | 20..16 | 15..13 | 12..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 0 (op) | 1 (S) | 01011 | 00 (opt) | 1 | Rm | option | imm3 | Rn | 11111 (Rd) |

#### 32-bit encoding (sf == 0)

```asm
CMN <Wn|WSP>, <Wm>{, <extend> {#<amount>}}
```

*is equivalent to*

```asm
ADDS WZR, <Wn|WSP>, <Wm>{, <extend> {#<amount>}}
```

*and is always the preferred disassembly.*

#### 64-bit encoding (sf == 1)

```asm
CMN <Xn|SP>, <R><m>{, <extend> {#<amount>}}
```

*is equivalent to*

```asm
ADDS XZR, <Xn|SP>, <R><m>{, <extend> {#<amount>}}
```

*and is always the preferred disassembly.*

## Assembler Symbols

- **`<Wn|WSP>`**: Is the 32-bit name of the first source general-purpose register or stack pointer, encoded in the "Rn" field.
- **`<Wm>`**: Is the 32-bit name of the second general-purpose source register, encoded in the "Rm" field.
- **`<extend>`**: For the "32-bit" variant: is the extension to be applied to the second source operand, encoded in "option":

  | option | \<extend\> |
  | --- | --- |
  | 000 | UXTB |
  | 001 | UXTH |
  | 010 | LSL\|UXTW |
  | 011 | UXTX |
  | 100 | SXTB |
  | 101 | SXTH |
  | 110 | SXTW |
  | 111 | SXTX |

  If "Rn" is '11111' (WSP) and "option" is '010' then LSL is preferred, but may be omitted when "imm3" is '000'. In all other cases \<extend\> is required and must be UXTW when "option" is '010'.
- **`<extend>`**: For the "64-bit" variant: is the extension to be applied to the second source operand, encoded in "option":

  | option | \<extend\> |
  | --- | --- |
  | 000 | UXTB |
  | 001 | UXTH |
  | 010 | UXTW |
  | 011 | LSL\|UXTX |
  | 100 | SXTB |
  | 101 | SXTH |
  | 110 | SXTW |
  | 111 | SXTX |

  If "Rn" is '11111' (SP) and "option" is '011' then LSL is preferred, but may be omitted when "imm3" is '000'. In all other cases \<extend\> is required and must be UXTX when "option" is '011'.
- **`<amount>`**: Is the left shift amount to be applied after extension in the range 0 to 4, defaulting to 0, encoded in the "imm3" field. It must be absent when \<extend\> is absent, is required when \<extend\> is LSL, and is optional when \<extend\> is present but not LSL.
- **`<Xn|SP>`**: Is the 64-bit name of the first source general-purpose register or stack pointer, encoded in the "Rn" field.
- **`<R>`**: Is a width specifier, encoded in "option":

  | option | \<R\> |
  | --- | --- |
  | 00x | W |
  | 010 | W |
  | x11 | X |
  | 10x | W |
  | 110 | W |
- **`<m>`**: Is the number [0-30] of the second general-purpose source register or the name ZR (31), encoded in the "Rm" field.

### Operation

The description of [ADDS (extended register)](adds_addsub_ext.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [ADDS (extended register)](adds_addsub_ext.md) gives the operational information for this instruction.
