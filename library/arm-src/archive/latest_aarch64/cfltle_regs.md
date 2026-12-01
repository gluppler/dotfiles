# CFLTLE (register) — Compare registers and fault if less than or equal

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/cfltle_regs.html)

This instruction compares the values in two registers, and generates a Conditional fault exception if the first value is less than or equal to the second. If an exception is generated, the \<reason\> operand is copied to *ESR_ELx*.

This instruction does not affect the condition flags.

This is a pseudo-instruction of [CFLT\<cc\> (register)](cflt_regs.md). This means:

- The encodings in this description are named to match the encodings of [CFLT\<cc\> (register)](cflt_regs.md).
- The assembler syntax is used only for assembly, and is not used on disassembly.
- The description of [CFLT\<cc\> (register)](cflt_regs.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### Fault class (FEAT_CFLT)

| 31 | 30..24 | 23..21 | 20..16 | 15..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 1110110 | 001 (cc) | Rm | 0000 | imm2 | 10000 | Rt |

#### 32-bit greater than or equal encoding (sf == 0)

```asm
CFLTLE #<reason>, <Wm|WSP>, <Wt|WSP>
```

*is equivalent to*

```asm
CFLTGE #<reason>, <Wt|WSP>, <Wm|WSP>
```

#### 64-bit greater than or equal encoding (sf == 1)

```asm
CFLTLE #<reason>, <Xm|SP>, <Xt|SP>
```

*is equivalent to*

```asm
CFLTGE #<reason>, <Xt|SP>, <Xm|SP>
```

## Assembler Symbols

- **`<reason>`**: Is a 2-bit unsigned immediate, in the range 0 to 3, encoded in the "imm2" field.
- **`<Wm|WSP>`**: Is the 32-bit name of the general-purpose register or stack pointer to be tested, encoded in the "Rm" field.
- **`<Wt|WSP>`**: Is the 32-bit name of the second general-purpose source register or stack pointer, encoded in the "Rt" field.
- **`<Xm|SP>`**: Is the 64-bit name of the general-purpose register or stack pointer to be tested, encoded in the "Rm" field.
- **`<Xt|SP>`**: Is the 64-bit name of the second general-purpose source register or stack pointer, encoded in the "Rt" field.

### Operation

The description of [CFLT\<cc\> (register)](cflt_regs.md) gives the operational pseudocode for this instruction.
