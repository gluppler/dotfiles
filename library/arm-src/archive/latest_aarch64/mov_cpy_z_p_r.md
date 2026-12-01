# MOV (scalar, predicated) — Move general-purpose register to vector elements (predicated)

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/mov_cpy_z_p_r.html)

This instruction moves the general-purpose scalar source register to each Active element in the destination vector. Inactive elements in the destination vector register remain unmodified.

This is an alias of [CPY (scalar)](cpy_z_p_r.md). This means:

- The encodings in this description are named to match the encodings of [CPY (scalar)](cpy_z_p_r.md).
- The description of [CPY (scalar)](cpy_z_p_r.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### SVE class (FEAT_SVE || FEAT_SME)

| 31..24 | 23..22 | 21..13 | 12..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- |
| 00000101 | size | 101000101 | Pg | Rn | Zd |

#### 32-bit encoding (size != 11)

```asm
MOV <Zd>.<T>, <Pg>/M, <Wn|WSP>
```

*is equivalent to*

```asm
CPY <Zd>.<T>, <Pg>/M, <Wn|WSP>
```

*and is always the preferred disassembly.*

#### 64-bit encoding (size == 11)

```asm
MOV <Zd>.D, <Pg>/M, <Xn|SP>
```

*is equivalent to*

```asm
CPY <Zd>.D, <Pg>/M, <Xn|SP>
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
- **`<Pg>`**: Is the name of the governing scalable predicate register P0-P7, encoded in the "Pg" field.
- **`<Wn|WSP>`**: Is the 32-bit name of the source general-purpose register or stack pointer, encoded in the "Rn" field.
- **`<Xn|SP>`**: Is the 64-bit name of the source general-purpose register or stack pointer, encoded in the "Rn" field.

### Operation

The description of [CPY (scalar)](cpy_z_p_r.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [CPY (scalar)](cpy_z_p_r.md) gives the operational information for this instruction.
