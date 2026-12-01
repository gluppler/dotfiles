# FMOV (immediate, predicated) — Move floating-point immediate to vector elements (predicated)

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/fmov_fcpy_z_p_i.html)

This instruction moves a floating-point immediate into each Active element in the destination vector. Inactive elements in the destination vector register remain unmodified.

This is an alias of [FCPY](fcpy_z_p_i.md). This means:

- The encodings in this description are named to match the encodings of [FCPY](fcpy_z_p_i.md).
- The description of [FCPY](fcpy_z_p_i.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### SVE class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21..20 | 19..16 | 15..13 | 12..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 1 | size | 01 | Pg | 110 | imm8 | Zd |

#### Encoding

```asm
FMOV <Zd>.<T>, <Pg>/M, #<const>
```

*is equivalent to*

```asm
FCPY <Zd>.<T>, <Pg>/M, #<const>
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
- **`<Pg>`**: Is the name of the governing scalable predicate register, encoded in the "Pg" field.
- **`<const>`**: Is a floating-point immediate value expressible as ±n÷16×2^r, where n and r are integers such that 16 ≤ n ≤ 31 and -3 ≤ r ≤ 4, i.e. a normalized binary floating-point encoding with 1 sign bit, 3-bit exponent, and 4-bit fractional part, encoded in the "imm8" field.

### Operation

The description of [FCPY](fcpy_z_p_i.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [FCPY](fcpy_z_p_i.md) gives the operational information for this instruction.
