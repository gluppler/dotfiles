# MOV (scalar, unpredicated) — Move general-purpose register to vector elements (unpredicated)

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/mov_dup_z_r.html)

This instruction unconditionally broadcasts the general-purpose scalar source register into each element of the destination vector. This instruction is unpredicated.

This is an alias of [DUP (scalar)](dup_z_r.md). This means:

- The encodings in this description are named to match the encodings of [DUP (scalar)](dup_z_r.md).
- The description of [DUP (scalar)](dup_z_r.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### SVE class (FEAT_SVE || FEAT_SME)

| 31..24 | 23..22 | 21..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- |
| 00000101 | size | 100000001110 | Rn | Zd |

#### 32-bit encoding (size != 11)

```asm
MOV <Zd>.<T>, <Wn|WSP>
```

*is equivalent to*

```asm
DUP <Zd>.<T>, <Wn|WSP>
```

*and is always the preferred disassembly.*

#### 64-bit encoding (size == 11)

```asm
MOV <Zd>.D, <Xn|SP>
```

*is equivalent to*

```asm
DUP <Zd>.D, <Xn|SP>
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
- **`<Wn|WSP>`**: Is the 32-bit name of the source general-purpose register or stack pointer, encoded in the "Rn" field.
- **`<Xn|SP>`**: Is the 64-bit name of the source general-purpose register or stack pointer, encoded in the "Rn" field.

### Operation

The description of [DUP (scalar)](dup_z_r.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [DUP (scalar)](dup_z_r.md) gives the operational information for this instruction.
