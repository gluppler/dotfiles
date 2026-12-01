# FMOV (zero, predicated) — Move floating-point +0.0 to vector elements (predicated)

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/fmov_cpy_z_p_i.html)

This instruction moves floating-point constant +0.0 to each Active element in the destination vector. Inactive elements in the destination vector register remain unmodified.

This is a pseudo-instruction of [CPY (immediate, merging)](cpy_z_p_i.md). This means:

- The encodings in this description are named to match the encodings of [CPY (immediate, merging)](cpy_z_p_i.md).
- The assembler syntax is used only for assembly, and is not used on disassembly.
- The description of [CPY (immediate, merging)](cpy_z_p_i.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### SVE class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21..20 | 19..16 | 15 | 14 | 13 | 12..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 1 | size | 01 | Pg | 0 | 1 (M) | 0 (sh) | 00000000 (imm8) | Zd |

#### Encoding

```asm
FMOV <Zd>.<T>, <Pg>/M, #0.0
```

*is equivalent to*

```asm
CPY <Zd>.<T>, <Pg>/M, #0
```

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

### Operation

The description of [CPY (immediate, merging)](cpy_z_p_i.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [CPY (immediate, merging)](cpy_z_p_i.md) gives the operational information for this instruction.
