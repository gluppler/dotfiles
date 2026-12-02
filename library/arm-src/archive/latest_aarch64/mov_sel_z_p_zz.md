# MOV (vector, predicated) — Move vector elements (predicated)

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/mov_sel_z_p_zz.html)

This instruction moves elements from the source vector to the corresponding elements of the destination vector. Inactive elements in the destination vector register remain unmodified.

This is an alias of [SEL (vectors)](sel_z_p_zz.md). This means:

- The encodings in this description are named to match the encodings of [SEL (vectors)](sel_z_p_zz.md).
- The description of [SEL (vectors)](sel_z_p_zz.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### SVE class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..16 | 15..14 | 13..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 1 | size | 1 | Zm | 11 | Pv | Zn | Zd |

#### Encoding

```asm
MOV <Zd>.<T>, <Pv>/M, <Zn>.<T>
```

*is equivalent to*

```asm
SEL <Zd>.<T>, <Pv>, <Zn>.<T>, <Zd>.<T>
```

*and is the preferred disassembly when `Zd == Zm`.*

## Assembler Symbols

- **`<Zd>`**: Is the name of the destination scalable vector register, encoded in the "Zd" field.
- **`<T>`**: Is the size specifier, encoded in "size":

  | size | \<T\> |
  | --- | --- |
  | 00 | B |
  | 01 | H |
  | 10 | S |
  | 11 | D |
- **`<Pv>`**: Is the name of the vector select predicate register, encoded in the "Pv" field.
- **`<Zn>`**: Is the name of the source scalable vector register, encoded in the "Zn" field.

### Operation

The description of [SEL (vectors)](sel_z_p_zz.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [SEL (vectors)](sel_z_p_zz.md) gives the operational information for this instruction.
