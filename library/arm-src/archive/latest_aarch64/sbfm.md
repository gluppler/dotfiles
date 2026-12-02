# SBFM — Signed bitfield move

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/sbfm.html)

This instruction is usually accessed using one of its aliases, which are always preferred for disassembly.

If \<imms\> is greater than or equal to \<immr\>, this copies a bitfield of (\<imms\>-\<immr\>+1) bits starting from bit position \<immr\> in the source register to the least significant bits of the destination register.

If \<imms\> is less than \<immr\>, this copies a bitfield of (\<imms\>+1) bits from the least significant bits of the source register to bit position (regsize-\<immr\>) of the destination register, where regsize is the destination register size of 32 or 64 bits.

In both cases, the destination bits below the bitfield are set to zero, and the bits above the bitfield are set to a copy of the most significant bit of the bitfield.

This instruction is used by the aliases [ASR (immediate)](asr_sbfm.md), [SBFIZ](sbfiz_sbfm.md), [SBFX](sbfx_sbfm.md), [SXTB](sxtb_sbfm.md), [SXTH](sxth_sbfm.md), and [SXTW](sxtw_sbfm.md).

| 31 | 30..29 | 28..23 | 22 | 21..16 | 15..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 00 (opc) | 100110 | N | immr | imms | Rn | Rd |

#### 32-bit encoding (sf == 0 && N == 0)

```asm
SBFM <Wd>, <Wn>, #<immr>, #<imms>
```

#### 64-bit encoding (sf == 1 && N == 1)

```asm
SBFM <Xd>, <Xn>, #<immr>, #<imms>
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
let s : integer = UInt(imms);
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

| Alias | Of variant | Is preferred when |
| --- | --- | --- |
| [ASR (immediate)](asr_sbfm.md) | 32-bit | `imms == '011111'` |
| [ASR (immediate)](asr_sbfm.md) | 64-bit | `imms == '111111'` |
| [SBFIZ](sbfiz_sbfm.md) |  | `UInt(imms) < UInt(immr)` |
| [SBFX](sbfx_sbfm.md) |  | `BFXPreferred(sf, opc[1], imms, immr)` |
| [SXTB](sxtb_sbfm.md) |  | `immr == '000000' && imms == '000111'` |
| [SXTH](sxth_sbfm.md) |  | `immr == '000000' && imms == '001111'` |
| [SXTW](sxtw_sbfm.md) |  | `immr == '000000' && imms == '011111'` |

## Operation

```asl
let src : bits(datasize) = X{}(n);

// Perform bitfield move on low bits
let bot : bits(datasize) = ROR(src, r) AND wmask;
let top : bits(datasize) = Replicate{}(src[s]);

// Combine extension bits and result bits
X{datasize}(d) = (top AND NOT tmask) OR (bot AND tmask);
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
