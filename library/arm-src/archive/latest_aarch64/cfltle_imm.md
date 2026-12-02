# CFLTLE (immediate) — Compare signed less than or equal to immediate and fault

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/cfltle_imm.html)

This instruction compares the signed value in a register with an immediate, and generates a Conditional fault exception if the register value is less than or equal to the immediate. If an exception is generated, the \<reason\> operand is copied to *ESR_ELx*.

This instruction does not affect the condition flags.

This is a pseudo-instruction of [CFLT\<cc\> (immediate)](cflt_imm.md). This means:

- The encodings in this description are named to match the encodings of [CFLT\<cc\> (immediate)](cflt_imm.md).
- The assembler syntax is used only for assembly, and is not used on disassembly.
- The description of [CFLT\<cc\> (immediate)](cflt_imm.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### Fault class (FEAT_CFLT)

| 31 | 30..24 | 23..21 | 20..16 | 15..12 | 11..10 | 9 | 8..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 1110110 | 001 (cc) | imm9h | 0000 | imm2 | 0 | imm9l | Rt |

#### 32-bit less than encoding (sf == 0)

```asm
CFLTLE #<reason>, <Wt>, #<imms1>
```

*is equivalent to*

```asm
CFLTLT #<reason>, <Wt>, #<imm>
```

#### 64-bit less than encoding (sf == 1)

```asm
CFLTLE #<reason>, <Xt>, #<imms1>
```

*is equivalent to*

```asm
CFLTLT #<reason>, <Xt>, #<imm>
```

## Assembler Symbols

- **`<reason>`**: Is a 2-bit unsigned immediate, in the range 0 to 3, encoded in the "imm2" field.
- **`<Wt>`**: Is the 32-bit name of the general-purpose register to be tested, encoded in the "Rt" field.
- **`<imms1>`**: Is a signed immediate, in the range -257 to 254, encoded as "imm9h:imm9l" minus 1.
- **`<Xt>`**: Is the 64-bit name of the general-purpose register to be tested, encoded in the "Rt" field.

### Operation

The description of [CFLT\<cc\> (immediate)](cflt_imm.md) gives the operational pseudocode for this instruction.
