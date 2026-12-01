# BFXIL — Bitfield extract and insert at low end

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/bfxil_bfm.html)

This instruction copies a bitfield of \<width\> bits starting from bit position \<lsb\> in the source register to the least significant bits of the destination register, leaving the other destination bits unchanged.

This is an alias of [BFM](bfm.md). This means:

- The encodings in this description are named to match the encodings of [BFM](bfm.md).
- The description of [BFM](bfm.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

| 31 | 30..29 | 28..23 | 22 | 21..16 | 15..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 01 (opc) | 100110 | N | immr | imms | Rn | Rd |

#### 32-bit encoding (sf == 0 && N == 0)

```asm
BFXIL <Wd>, <Wn>, #<lsb>, #<width>
```

*is equivalent to*

```asm
BFM <Wd>, <Wn>, #<lsb>, #(<lsb>+<width>-1)
```

*and is the preferred disassembly when `UInt(imms) >= UInt(immr)`.*

#### 64-bit encoding (sf == 1 && N == 1)

```asm
BFXIL <Xd>, <Xn>, #<lsb>, #<width>
```

*is equivalent to*

```asm
BFM <Xd>, <Xn>, #<lsb>, #(<lsb>+<width>-1)
```

*and is the preferred disassembly when `UInt(imms) >= UInt(immr)`.*

## Assembler Symbols

- **`<Wd>`**: Is the 32-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Wn>`**: Is the 32-bit name of the general-purpose source register, encoded in the "Rn" field.
- **`<lsb>`**: For the "32-bit" variant: is the bit number of the lsb of the source bitfield, in the range 0 to 31.
- **`<lsb>`**: For the "64-bit" variant: is the bit number of the lsb of the source bitfield, in the range 0 to 63.
- **`<width>`**: For the "32-bit" variant: is the width of the bitfield, in the range 1 to 32-\<lsb\>.
- **`<width>`**: For the "64-bit" variant: is the width of the bitfield, in the range 1 to 64-\<lsb\>.
- **`<Xd>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Xn>`**: Is the 64-bit name of the general-purpose source register, encoded in the "Rn" field.

### Operation

The description of [BFM](bfm.md) gives the operational pseudocode for this instruction.

### Operational Information

The description of [BFM](bfm.md) gives the operational information for this instruction.
