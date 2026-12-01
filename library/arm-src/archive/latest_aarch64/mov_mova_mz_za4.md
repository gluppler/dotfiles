# MOV (array to vector, four registers) — Move four ZA single-vector groups to Z four-vector operand

[Archive index](../README.md) · [SME instructions](mortlachindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/mov_mova_mz_za4.html)

This instruction operates on four ZA single-vector groups.

The single-vector group within each quarter of the ZA array is selected by the sum of the vector select register and offset, modulo quarter the number of ZA array vectors.

The vector group symbol VGx4 indicates that the instruction operates on four ZA single-vector groups.

The preferred disassembly syntax uses a 64-bit element size, but an assembler should accept any element size if it is used consistently for all operands. The vector group symbol is preferred for disassembly, but optional in assembler source code.

This instruction is unpredicated.

This is an alias of [MOVA (array to vector, four registers)](mova_mz_za4.md). This means:

- The encodings in this description are named to match the encodings of [MOVA (array to vector, four registers)](mova_mz_za4.md).
- The description of [MOVA (array to vector, four registers)](mova_mz_za4.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### SME2 class (FEAT_SME2)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16..15 | 14..13 | 12..10 | 9..8 | 7..5 | 4..2 | 1..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0 | 00 | 000 | 1 | 1 | 00 | Rv | 011 | 00 | off3 | Zd | 00 |

#### Encoding

```asm
MOV { <Zd1>.D-<Zd4>.D }, ZA.D[<Wv>, <offs>{, VGx4}]
```

*is equivalent to*

```asm
MOVA { <Zd1>.D-<Zd4>.D }, ZA.D[<Wv>, <offs>{, VGx4}]
```

*and is always the preferred disassembly.*

## Assembler Symbols

- **`<Zd1>`**: Is the name of the first scalable vector register of the destination multi-vector group, encoded as "Zd" times 4.
- **`<Zd4>`**: Is the name of the fourth scalable vector register of the destination multi-vector group, encoded as "Zd" times 4 plus 3.
- **`<Wv>`**: Is the 32-bit name of the vector select register W8-W11, encoded as "Rv" plus 8.
- **`<offs>`**: Is the vector select offset, in the range 0 to 7, encoded in the "off3" field.

### Operation

The description of [MOVA (array to vector, four registers)](mova_mz_za4.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [MOVA (array to vector, four registers)](mova_mz_za4.md) gives the operational information for this instruction.
