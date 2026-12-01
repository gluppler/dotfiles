# MOVAZ (tile to vector, four registers) — Move and zero ZA four-slice operand to Z four-vector operand

[Archive index](../README.md) · [SME instructions](mortlachindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/movaz_mz4_za.html)

This instruction operates on a horizontal or vertical ZA four-slice operand within a ZA tile of the specified element size. The tile slices are zeroed after moving their contents to the destination vectors.

The first slice of the four-slice operand is selected by rounding down the sum of the slice index register and the immediate offset to the nearest lower multiple of 4, modulo the number of slices in the tile.

The immediate offset is a multiple of 4 in the range 0 to the number of elements in a 128-bit vector segment minus 4.

This instruction is unpredicated.

It has encodings from 4 classes: 8-bit , 16-bit , 32-bit and 64-bit

### 8-bit class (FEAT_SME2p1)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16 | 15 | 14..13 | 12..10 | 9..8 | 7 | 6..5 | 4..2 | 1..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0 | 00 (size) | 000 | 1 | 1 | 0 | V | Rs | 001 | 10 | 0 | off2 | Zd | 00 |

#### Encoding

```asm
MOVAZ { <Zd1>.B-<Zd4>.B }, ZA0<HV>.B[<Ws>, <offs1>:<offs4>]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2p1) then EndOfDecode(Decode_UNDEF); end;
let s : integer = UInt('011'::Rs);
let nreg : integer{} = 4;
let esize : integer{} = 8;
let d : integer = UInt(Zd::'00');
let n : integer = 0;
let offset : integer = UInt(off2::'00');
let vertical : boolean = V == '1';
```

### 16-bit class (FEAT_SME2p1)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16 | 15 | 14..13 | 12..10 | 9..8 | 7 | 6 | 5 | 4..2 | 1..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0 | 01 (size) | 000 | 1 | 1 | 0 | V | Rs | 001 | 10 | 0 | ZAn | o1 | Zd | 00 |

#### Encoding

```asm
MOVAZ { <Zd1>.H-<Zd4>.H }, <ZAn><HV>.H[<Ws>, <offs1>:<offs4>]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2p1) then EndOfDecode(Decode_UNDEF); end;
let s : integer = UInt('011'::Rs);
let nreg : integer{} = 4;
let esize : integer{} = 16;
let d : integer = UInt(Zd::'00');
let n : integer = UInt(ZAn);
let offset : integer = UInt(o1::'00');
let vertical : boolean = V == '1';
```

### 32-bit class (FEAT_SME2p1)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16 | 15 | 14..13 | 12..10 | 9..8 | 7 | 6..5 | 4..2 | 1..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0 | 10 (size) | 000 | 1 | 1 | 0 | V | Rs | 001 | 10 | 0 | ZAn | Zd | 00 |

#### Encoding

```asm
MOVAZ { <Zd1>.S-<Zd4>.S }, <ZAn><HV>.S[<Ws>, <offs1>:<offs4>]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2p1) then EndOfDecode(Decode_UNDEF); end;
let s : integer = UInt('011'::Rs);
let nreg : integer{} = 4;
let esize : integer{} = 32;
let d : integer = UInt(Zd::'00');
let n : integer = UInt(ZAn);
let offset : integer = 0;
let vertical : boolean = V == '1';
```

### 64-bit class (FEAT_SME2p1)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16 | 15 | 14..13 | 12..10 | 9..8 | 7..5 | 4..2 | 1..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0 | 11 (size) | 000 | 1 | 1 | 0 | V | Rs | 001 | 10 | ZAn | Zd | 00 |

#### Encoding

```asm
MOVAZ { <Zd1>.D-<Zd4>.D }, <ZAn><HV>.D[<Ws>, <offs1>:<offs4>]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2p1) then EndOfDecode(Decode_UNDEF); end;
if MaxImplementedSVL() < 256 then
    EndOfDecode(Decode_UNDEF);
end;
let s : integer = UInt('011'::Rs);
let nreg : integer{} = 4;
let esize : integer{} = 64;
let d : integer = UInt(Zd::'00');
let n : integer = UInt(ZAn);
let offset : integer = 0;
let vertical : boolean = V == '1';
```

## Assembler Symbols

- **`<Zd1>`**: Is the name of the first scalable vector register of the destination multi-vector group, encoded as "Zd" times 4.
- **`<Zd4>`**: Is the name of the fourth scalable vector register of the destination multi-vector group, encoded as "Zd" times 4 plus 3.
- **`<HV>`**: Is the horizontal or vertical slice indicator, encoded in "V":

  | V | \<HV\> |
  | --- | --- |
  | 0 | H |
  | 1 | V |
- **`<Ws>`**: Is the 32-bit name of the slice index register W12-W15, encoded as "Rs" plus 12.
- **`<offs1>`**: For the "8-bit" variant: is the first slice index offset, encoded as "off2" field times 4.
- **`<offs1>`**: For the "16-bit" variant: is the first slice index offset, encoded as "o1" field times 4.
- **`<offs1>`**: For the "32-bit" and "64-bit" variants: is the first slice index offset, with implicit value 0.
- **`<offs4>`**: For the "8-bit" variant: is the fourth slice index offset, encoded as "off2" field times 4 plus 3.
- **`<offs4>`**: For the "16-bit" variant: is the fourth slice index offset, encoded as "o1" field times 4 plus 3.
- **`<offs4>`**: For the "32-bit" and "64-bit" variants: is the fourth slice index offset, with implicit value 3.
- **`<ZAn>`**: For the "16-bit" variant: is the name of the ZA tile ZA0-ZA1 to be accessed, encoded in the "ZAn" field.
- **`<ZAn>`**: For the "32-bit" variant: is the name of the ZA tile ZA0-ZA3 to be accessed, encoded in the "ZAn" field.
- **`<ZAn>`**: For the "64-bit" variant: is the name of the ZA tile ZA0-ZA7 to be accessed, encoded in the "ZAn" field.

## Operation

```asl
CheckStreamingSVEAndZAEnabled();
let VL : integer{} = CurrentVL();
if nreg == 4 && esize == 64 && VL < 256 then EndOfDecode(Decode_UNDEF); end;
let slices : integer = VL DIV esize;
let index : bits(32) = X{32}(s);
let slice : integer = ((UInt(index) - UInt(index) MOD nreg) + offset) MOD slices;
for r = 0 to nreg-1 do
    let result : bits(VL) = ZAslice{VL}(n, esize, vertical, slice + r);
    ZAslice{VL}(n, esize, vertical, slice + r) = Zeros{VL};
    Z{VL}(d + r) = result;
end;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
