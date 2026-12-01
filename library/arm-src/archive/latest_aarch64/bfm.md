# BFM — Bitfield move

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/bfm.html)

This instruction is usually accessed using one of its aliases, which are always preferred for disassembly.

If \<imms\> is greater than or equal to \<immr\>, this copies a bitfield of (\<imms\>-\<immr\>+1) bits starting from bit position \<immr\> in the source register to the least significant bits of the destination register.

If \<imms\> is less than \<immr\>, this copies a bitfield of (\<imms\>+1) bits from the least significant bits of the source register to bit position (regsize-\<immr\>) of the destination register, where regsize is the destination register size of 32 or 64 bits.

In both cases, the other bits of the destination register remain unchanged.

This instruction is used by the aliases [BFC](bfc_bfm.md), [BFI](bfi_bfm.md), and [BFXIL](bfxil_bfm.md).

| 31 | 30..29 | 28..23 | 22 | 21..16 | 15..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 01 (opc) | 100110 | N | immr | imms | Rn | Rd |

#### 32-bit encoding (sf == 0 && N == 0)

```asm
BFM <Wd>, <Wn>, #<immr>, #<imms>
```

#### 64-bit encoding (sf == 1 && N == 1)

```asm
BFM <Xd>, <Xn>, #<immr>, #<imms>
```

#### Decode (all encodings)

```asl
if sf == '1' && N != '1' then EndOfDecode(Decode_UNDEF); end;
if sf == '0' && (N != '0' || immr[5] != '0' || imms[5] != '0') then
    EndOfDecode(Decode_UNDEF);
end;

let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let datasize : integer{} = 32 << UInt(sf);
let r : integer = UInt(immr);

var wmask : bits(datasize);
var tmask : bits(datasize);
(wmask, tmask) = DecodeBitMasks{datasize}(N, imms, immr, FALSE);
```

## Assembler Symbols

- **`<Wd>`**: Is the 32-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Wn>`**: Is the 32-bit name of the general-purpose source register, encoded in the "Rn" field.
- **`<immr>`**: For the "32-bit" variant: is the right rotate amount, in the range 0 to 31, encoded in the "immr" field.
- **`<immr>`**: For the "64-bit" variant: is the right rotate amount, in the range 0 to 63, encoded in the "immr" field.
- **`<imms>`**: For the "32-bit" variant: is the leftmost bit number to be moved from the source, in the range 0 to 31, encoded in the "imms" field.
- **`<imms>`**: For the "64-bit" variant: is the leftmost bit number to be moved from the source, in the range 0 to 63, encoded in the "imms" field.
- **`<Xd>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Xn>`**: Is the 64-bit name of the general-purpose source register, encoded in the "Rn" field.

### Alias Conditions

| Alias | Is preferred when |
| --- | --- |
| [BFC](bfc_bfm.md) | `Rn == '11111' && UInt(imms) < UInt(immr)` |
| [BFI](bfi_bfm.md) | `Rn != '11111' && UInt(imms) < UInt(immr)` |
| [BFXIL](bfxil_bfm.md) | `UInt(imms) >= UInt(immr)` |

## Operation

```asl
let src : bits(datasize) = X{}(n);

let dst : bits(datasize) = X{}(d);

// Perform bitfield move on low bits
let bot : bits(datasize) = (dst AND NOT wmask) OR (ROR(src, r) AND wmask);

// Combine extension bits and result bits
X{datasize}(d) = (dst AND NOT tmask) OR (bot AND tmask);
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
