# UBFIZ — Unsigned bitfield insert in zeros

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/ubfiz_ubfm.html)

This instruction copies a bitfield of \<width\> bits from the least significant bits of the source register to bit position \<lsb\> of the destination register, setting the destination bits above and below the bitfield to zero.

This is an alias of [UBFM](ubfm.md). This means:

- The encodings in this description are named to match the encodings of [UBFM](ubfm.md).
- The description of [UBFM](ubfm.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

| 31 | 30..29 | 28..23 | 22 | 21..16 | 15..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 10 (opc) | 100110 | N | immr | imms | Rn | Rd |

#### 32-bit encoding (sf == 0 && N == 0)

```asm
UBFIZ <Wd>, <Wn>, #<lsb>, #<width>
```

*is equivalent to*

```asm
UBFM <Wd>, <Wn>, #(-<lsb> MOD 32), #(<width>-1)
```

*and is the preferred disassembly when `UInt(imms) < UInt(immr)`.*

#### 64-bit encoding (sf == 1 && N == 1)

```asm
UBFIZ <Xd>, <Xn>, #<lsb>, #<width>
```

*is equivalent to*

```asm
UBFM <Xd>, <Xn>, #(-<lsb> MOD 64), #(<width>-1)
```

*and is the preferred disassembly when `UInt(imms) < UInt(immr)`.*

## Assembler Symbols

- **`<Wd>`**: Is the 32-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Wn>`**: Is the 32-bit name of the general-purpose source register, encoded in the "Rn" field.
- **`<lsb>`**: For the "32-bit" variant: is the bit number of the lsb of the destination bitfield, in the range 0 to 31.
- **`<lsb>`**: For the "64-bit" variant: is the bit number of the lsb of the destination bitfield, in the range 0 to 63.
- **`<width>`**: For the "32-bit" variant: is the width of the bitfield, in the range 1 to 32-\<lsb\>.
- **`<width>`**: For the "64-bit" variant: is the width of the bitfield, in the range 1 to 64-\<lsb\>.
- **`<Xd>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Xn>`**: Is the 64-bit name of the general-purpose source register, encoded in the "Rn" field.

### Operation

The description of [UBFM](ubfm.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [UBFM](ubfm.md) gives the operational information for this instruction.
