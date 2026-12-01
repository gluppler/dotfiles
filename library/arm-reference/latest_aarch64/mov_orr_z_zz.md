# MOV (vector, unpredicated) — Move vector register (unpredicated)

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/mov_orr_z_zz.html)

This instruction copies the contents of the source vector register to the destination vector register. This instruction is unpredicated.

This is an alias of [ORR (vectors, unpredicated)](orr_z_zz.md). This means:

- The encodings in this description are named to match the encodings of [ORR (vectors, unpredicated)](orr_z_zz.md).
- The description of [ORR (vectors, unpredicated)](orr_z_zz.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### SVE class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..16 | 15..13 | 12..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 0 | 01 (opc) | 1 | Zm | 001 | 100 | Zn | Zd |

#### Encoding

```asm
MOV <Zd>.D, <Zn>.D
```

*is equivalent to*

```asm
ORR <Zd>.D, <Zn>.D, <Zn>.D
```

*and is the preferred disassembly when `Zn == Zm`.*

## Assembler Symbols

- **`<Zd>`**: Is the name of the destination scalable vector register, encoded in the "Zd" field.
- **`<Zn>`**: Is the name of the source scalable vector register, encoded in the "Zn" field.

### Operation

The description of [ORR (vectors, unpredicated)](orr_z_zz.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [ORR (vectors, unpredicated)](orr_z_zz.md) gives the operational information for this instruction.
