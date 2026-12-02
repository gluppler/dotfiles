# MOV — Move logical bitmask immediate to vector (unpredicated)

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/mov_dupm_z_i.html)

This instruction unconditionally broadcasts the logical bitmask immediate into each element of the destination vector. This instruction is unpredicated. The immediate is a 64-bit value consisting of a single run of ones or zeros repeating every 2, 4, 8, 16, 32, or 64 bits.

This is an alias of [DUPM](dupm_z_i.md). This means:

- The encodings in this description are named to match the encodings of [DUPM](dupm_z_i.md).
- The description of [DUPM](dupm_z_i.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### SVE class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21..20 | 19..18 | 17..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 1 | 11 | 00 | 00 | imm13 | Zd |

#### Encoding

```asm
MOV <Zd>.<T>, #<const>
```

*is equivalent to*

```asm
DUPM <Zd>.<T>, #<const>
```

*and is the preferred disassembly when `SVEMoveMaskPreferred(imm13)`.*

## Assembler Symbols

- **`<Zd>`**: Is the name of the destination scalable vector register, encoded in the "Zd" field.
- **`<T>`**: Is the size specifier, encoded in "imm13":

  | imm13 | \<T\> |
  | --- | --- |
  | 0xxxxxx0xxxxx | S |
  | 0xxxxxx10xxxx | H |
  | 0xxxxxx110xxx | B |
  | 0xxxxxx1110xx | B |
  | 0xxxxxx11110x | B |
  | 0xxxxxx11111x | RESERVED |
  | 1xxxxxxxxxxxx | D |
- **`<const>`**: Is a 64, 32, 16, or 8-bit bitmask consisting of replicated 2, 4, 8, 16, 32, or 64-bit fields, each field containing a rotated run of nonzero bits, encoded in the "imm13" field.

### Operation

The description of [DUPM](dupm_z_i.md) gives the operational pseudocode for this instruction.
