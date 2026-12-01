# FMOV (immediate, unpredicated) — Move floating-point immediate to vector elements (unpredicated)

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/fmov_fdup_z_i.html)

This instruction unconditionally broadcasts the floating-point immediate into each element of the destination vector. This instruction is unpredicated.

This is an alias of [FDUP](fdup_z_i.md). This means:

- The encodings in this description are named to match the encodings of [FDUP](fdup_z_i.md).
- The description of [FDUP](fdup_z_i.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### SVE class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..19 | 18..17 | 16 | 15..14 | 13 | 12..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 001 | 0010 | 1 | size | 1 | 11 | 00 (opc) | 1 | 11 | 0 (o2) | imm8 | Zd |

#### Encoding

```asm
FMOV <Zd>.<T>, #<const>
```

*is equivalent to*

```asm
FDUP <Zd>.<T>, #<const>
```

*and is always the preferred disassembly.*

## Assembler Symbols

- **`<Zd>`**: Is the name of the destination scalable vector register, encoded in the "Zd" field.
- **`<T>`**: Is the size specifier, encoded in "size":

  | size | \<T\> |
  | --- | --- |
  | 00 | RESERVED |
  | 01 | H |
  | 10 | S |
  | 11 | D |
- **`<const>`**: Is a floating-point immediate value expressible as ±n÷16×2^r, where n and r are integers such that 16 ≤ n ≤ 31 and -3 ≤ r ≤ 4, i.e. a normalized binary floating-point encoding with 1 sign bit, 3-bit exponent, and 4-bit fractional part, encoded in the "imm8" field.

### Operation

The description of [FDUP](fdup_z_i.md) gives the operational pseudocode for this instruction.
