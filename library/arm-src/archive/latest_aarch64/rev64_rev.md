# REV64 — Reverse bytes

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/rev64_rev.html)

This instruction reverses the byte order in a 64-bit general-purpose register.

When assembling for Armv8.2, an assembler must support this pseudo-instruction. It is **OPTIONAL** whether an assembler supports this pseudo-instruction when assembling for an architecture earlier than Armv8.2.

This is a pseudo-instruction of [REV](rev.md). This means:

- The encodings in this description are named to match the encodings of [REV](rev.md).
- The assembler syntax is used only for assembly, and is not used on disassembly.
- The description of [REV](rev.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

| 31 | 30 | 29 | 28 | 27..25 | 24..21 | 20..16 | 15..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 (sf) | 1 | 0 (S) | 1 | 101 | 0110 | 00000 (opcode2) | 0000 | 11 (opc) | Rn | Rd |

#### Encoding

```asm
REV64 <Xd>, <Xn>
```

*is equivalent to*

```asm
REV <Xd>, <Xn>
```

## Assembler Symbols

- **`<Xd>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Xn>`**: Is the 64-bit name of the general-purpose source register, encoded in the "Rn" field.

### Operation

The description of [REV](rev.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [REV](rev.md) gives the operational information for this instruction.
