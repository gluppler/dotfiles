# MOV (SIMD&FP scalar, unpredicated) — Move indexed element or SIMD&FP scalar to vector (unpredicated)

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/mov_dup_z_zi.html)

This instruction unconditionally broadcasts the SIMD&FP scalar into each element of the destination vector. This instruction is unpredicated.

This is an alias of [DUP (indexed)](dup_z_zi.md). This means:

- The encodings in this description are named to match the encodings of [DUP (indexed)](dup_z_zi.md).
- The description of [DUP (indexed)](dup_z_zi.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### SVE class (FEAT_SVE || FEAT_SME)

| 31..24 | 23..22 | 21 | 20..16 | 15..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- |
| 00000101 | imm2 | 1 | tsz | 001000 | Zn | Zd |

#### Encoding

```asm
MOV <Zd>.<T>, <V><n>
```

*is equivalent to*

```asm
DUP <Zd>.<T>, <Zn>.<T>[0]
```

*and is the preferred disassembly when `BitCount(imm2 :: tsz) == 1`.*

#### Encoding

```asm
MOV <Zd>.<T>, <Zn>.<T>[<imm>]
```

*is equivalent to*

```asm
DUP <Zd>.<T>, <Zn>.<T>[<imm>]
```

*and is the preferred disassembly when `BitCount(imm2 :: tsz) > 1`.*

## Assembler Symbols

- **`<Zd>`**: Is the name of the destination scalable vector register, encoded in the "Zd" field.
- **`<T>`**: Is the size specifier, encoded in "tsz":

  | tsz | \<T\> |
  | --- | --- |
  | 00000 | RESERVED |
  | xxxx1 | B |
  | xxx10 | H |
  | xx100 | S |
  | x1000 | D |
  | 10000 | Q |
- **`<V>`**: Is a width specifier, encoded in "tsz":

  | tsz | \<V\> |
  | --- | --- |
  | 00000 | RESERVED |
  | xxxx1 | B |
  | xxx10 | H |
  | xx100 | S |
  | x1000 | D |
  | 10000 | Q |
- **`<n>`**: Is the number [0-31] of the source SIMD&FP register, encoded in the "Zn" field.
- **`<Zn>`**: Is the name of the source scalable vector register, encoded in the "Zn" field.
- **`<imm>`**: Is the immediate index, in the range 0 to one less than the number of elements in 512 bits, encoded in "imm2:tsz".

### Operation

The description of [DUP (indexed)](dup_z_zi.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [DUP (indexed)](dup_z_zi.md) gives the operational information for this instruction.
