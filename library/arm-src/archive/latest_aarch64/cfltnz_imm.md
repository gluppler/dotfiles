# CFLTNZ — Compare and fault on nonzero

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/cfltnz_imm.html)

This instruction generates a Conditional fault exception if the register value is nonzero. If an exception is generated, the \<reason\> operand is copied to *ESR_ELx*.

This instruction does not affect the condition flags.

This is a pseudo-instruction of [CFLT\<cc\> (immediate)](cflt_imm.md). This means:

- The encodings in this description are named to match the encodings of [CFLT\<cc\> (immediate)](cflt_imm.md).
- The assembler syntax is used only for assembly, and is not used on disassembly.
- The description of [CFLT\<cc\> (immediate)](cflt_imm.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### Fault class (FEAT_CFLT)

| 31 | 30..24 | 23..21 | 20..16 | 15..12 | 11..10 | 9 | 8..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 1110110 | 101 (cc) | 00000 (imm9h) | 0000 | imm2 | 0 | 0000 (imm9l) | Rt |

#### 32-bit not equal encoding (sf == 0)

```asm
CFLTNZ #<reason>, <Wt>
```

*is equivalent to*

```asm
CFLTNE #<reason>, <Wt>, #0
```

#### 64-bit not equal encoding (sf == 1)

```asm
CFLTNZ #<reason>, <Xt>
```

*is equivalent to*

```asm
CFLTNE #<reason>, <Xt>, #0
```

## Assembler Symbols

- **`<reason>`**: Is a 2-bit unsigned immediate, in the range 0 to 3, encoded in the "imm2" field.
- **`<Wt>`**: Is the 32-bit name of the general-purpose register to be tested, encoded in the "Rt" field.
- **`<Xt>`**: Is the 64-bit name of the general-purpose register to be tested, encoded in the "Rt" field.

### Operation

The description of [CFLT\<cc\> (immediate)](cflt_imm.md) gives the operational pseudocode for this instruction.
