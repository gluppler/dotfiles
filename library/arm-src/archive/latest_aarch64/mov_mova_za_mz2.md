# MOV (vector to array, two registers) — Move Z two-vector operand to two ZA single-vector groups

[Archive index](../README.md) · [SME instructions](mortlachindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/mov_mova_za_mz2.html)

This instruction operates on two ZA single-vector groups.

The single-vector group within each half of the ZA array is selected by the sum of the vector select register and offset, modulo half the number of ZA array vectors.

The vector group symbol VGx2 indicates that the instruction operates on two ZA single-vector groups.

The preferred disassembly syntax uses a 64-bit element size, but an assembler should accept any element size if it is used consistently for all operands. The vector group symbol is preferred for disassembly, but optional in assembler source code.

This instruction is unpredicated.

This is an alias of [MOVA (vector to array, two registers)](mova_za_mz2.md). This means:

- The encodings in this description are named to match the encodings of [MOVA (vector to array, two registers)](mova_za_mz2.md).
- The description of [MOVA (vector to array, two registers)](mova_za_mz2.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### SME2 class (FEAT_SME2)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16..15 | 14..13 | 12..10 | 9..6 | 5 | 4 | 3 | 2..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0 | 00 | 000 | 1 | 0 | 00 | Rv | 010 | Zn | 0 | 0 | 0 | off3 |

#### Encoding

```asm
MOV ZA.D[<Wv>, <offs>{, VGx2}], { <Zn1>.D-<Zn2>.D }
```

*is equivalent to*

```asm
MOVA ZA.D[<Wv>, <offs>{, VGx2}], { <Zn1>.D-<Zn2>.D }
```

*and is always the preferred disassembly.*

## Assembler Symbols

- **`<Wv>`**: Is the 32-bit name of the vector select register W8-W11, encoded as "Rv" plus 8.
- **`<offs>`**: Is the vector select offset, in the range 0 to 7, encoded in the "off3" field.
- **`<Zn1>`**: Is the name of the first scalable vector register of the source multi-vector group, encoded as "Zn" times 2.
- **`<Zn2>`**: Is the name of the second scalable vector register of the source multi-vector group, encoded as "Zn" times 2 plus 1.

### Operation

The description of [MOVA (vector to array, two registers)](mova_za_mz2.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [MOVA (vector to array, two registers)](mova_za_mz2.md) gives the operational information for this instruction.
