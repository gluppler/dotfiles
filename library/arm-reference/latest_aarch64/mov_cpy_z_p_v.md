# MOV (SIMD&FP scalar, predicated) — Move SIMD&FP scalar register to vector elements (predicated)

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/mov_cpy_z_p_v.html)

This instruction moves the SIMD & floating-point scalar source register to each Active element in the destination vector. Inactive elements in the destination vector register remain unmodified.

This is an alias of [CPY (SIMD&FP scalar)](cpy_z_p_v.md). This means:

- The encodings in this description are named to match the encodings of [CPY (SIMD&FP scalar)](cpy_z_p_v.md).
- The description of [CPY (SIMD&FP scalar)](cpy_z_p_v.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### SVE class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20 | 19..17 | 16 | 15..14 | 13 | 12..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 1 | size | 1 | 0 | 000 | 0 | 10 | 0 | Pg | Vn | Zd |

#### Encoding

```asm
MOV <Zd>.<T>, <Pg>/M, <V><n>
```

*is equivalent to*

```asm
CPY <Zd>.<T>, <Pg>/M, <V><n>
```

*and is always the preferred disassembly.*

## Assembler Symbols

- **`<Zd>`**: Is the name of the destination scalable vector register, encoded in the "Zd" field.
- **`<T>`**: Is the size specifier, encoded in "size":

  | size | \<T\> |
  | --- | --- |
  | 00 | B |
  | 01 | H |
  | 10 | S |
  | 11 | D |
- **`<Pg>`**: Is the name of the governing scalable predicate register P0-P7, encoded in the "Pg" field.
- **`<V>`**: Is a width specifier, encoded in "size":

  | size | \<V\> |
  | --- | --- |
  | 00 | B |
  | 01 | H |
  | 10 | S |
  | 11 | D |
- **`<n>`**: Is the number [0-31] of the source SIMD&FP register, encoded in the "Vn" field.

### Operation

The description of [CPY (SIMD&FP scalar)](cpy_z_p_v.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [CPY (SIMD&FP scalar)](cpy_z_p_v.md) gives the operational information for this instruction.
