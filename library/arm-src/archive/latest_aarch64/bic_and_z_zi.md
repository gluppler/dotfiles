# BIC (immediate) — Bitwise clear bits using immediate (unpredicated)

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/bic_and_z_zi.html)

This instruction performs a bitwise clear bits using an immediate with each 64-bit element of the source vector, and destructively places the results in the corresponding elements of the source vector. The immediate is a 64-bit value consisting of a single run of ones or zeros repeating every 2, 4, 8, 16, 32, or 64 bits. This instruction is unpredicated.

This is a pseudo-instruction of [AND (immediate)](and_z_zi.md). This means:

- The encodings in this description are named to match the encodings of [AND (immediate)](and_z_zi.md).
- The assembler syntax is used only for assembly, and is not used on disassembly.
- The description of [AND (immediate)](and_z_zi.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### SVE class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21..20 | 19..18 | 17..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 1 | 10 (opc) | 00 | 00 | imm13 | Zdn |

#### Encoding

```asm
BIC <Zdn>.<T>, <Zdn>.<T>, #<const>
```

*is equivalent to*

```asm
AND <Zdn>.<T>, <Zdn>.<T>, #(-<const> - 1)
```

## Assembler Symbols

- **`<Zdn>`**: Is the name of the source and destination scalable vector register, encoded in the "Zdn" field.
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

The description of [AND (immediate)](and_z_zi.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [AND (immediate)](and_z_zi.md) gives the operational information for this instruction.
