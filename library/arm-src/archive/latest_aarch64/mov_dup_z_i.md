# MOV (immediate, unpredicated) — Move signed immediate to vector elements (unpredicated)

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/mov_dup_z_i.html)

This instruction unconditionally broadcasts the signed integer immediate into each element of the destination vector. This instruction is unpredicated.

The immediate operand is a signed value in the range -128 to +127, and for element widths of 16 bits or higher it may also be a signed multiple of 256 in the range -32768 to +32512 (excluding 0).

The immediate is encoded in 8 bits with an optional left shift by 8. The preferred disassembly when the shift option is specified is "#\<imm\>, LSL #8". However, an assembler and disassembler may also allow use of the shifted 16-bit value unless the immediate is 0 and the shift amount is 8, which must be unambiguously described as "#0, LSL #8".

This is an alias of [DUP (immediate)](dup_z_i.md). This means:

- The encodings in this description are named to match the encodings of [DUP (immediate)](dup_z_i.md).
- The description of [DUP (immediate)](dup_z_i.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### SVE class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..19 | 18..17 | 16 | 15..14 | 13 | 12..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 001 | 0010 | 1 | size | 1 | 11 | 00 (opc) | 0 | 11 | sh | imm8 | Zd |

#### Encoding

```asm
MOV <Zd>.<T>, #<imm>{, <shift>}
```

*is equivalent to*

```asm
DUP <Zd>.<T>, #<imm>{, <shift>}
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
- **`<imm>`**: Is a signed immediate in the range -128 to 127, encoded in the "imm8" field.
- **`<shift>`**: Is the optional left shift to apply to the immediate, defaulting to LSL #0 and encoded in "sh":

  | sh | \<shift\> |
  | --- | --- |
  | 0 | LSL #0 |
  | 1 | LSL #8 |

### Operation

The description of [DUP (immediate)](dup_z_i.md) gives the operational pseudocode for this instruction.
