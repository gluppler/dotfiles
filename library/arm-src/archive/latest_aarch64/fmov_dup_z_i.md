# FMOV (zero, unpredicated) — Move floating-point +0.0 to vector elements (unpredicated)

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/fmov_dup_z_i.html)

This instruction unconditionally broadcasts the floating-point constant +0.0 into each element of the destination vector. This instruction is unpredicated.

This is a pseudo-instruction of [DUP (immediate)](dup_z_i.md). This means:

- The encodings in this description are named to match the encodings of [DUP (immediate)](dup_z_i.md).
- The assembler syntax is used only for assembly, and is not used on disassembly.
- The description of [DUP (immediate)](dup_z_i.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### SVE class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..19 | 18..17 | 16 | 15..14 | 13 | 12..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 001 | 0010 | 1 | size | 1 | 11 | 00 (opc) | 0 | 11 | 0 (sh) | 00000000 (imm8) | Zd |

#### Encoding

```asm
FMOV <Zd>.<T>, #0.0
```

*is equivalent to*

```asm
DUP <Zd>.<T>, #0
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

### Operation

The description of [DUP (immediate)](dup_z_i.md) gives the operational pseudocode for this instruction.
