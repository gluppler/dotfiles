# MOVA (vector to tile, two registers) — Move Z two-vector operand to ZA two-slice operand

[Archive index](../README.md) · [SME instructions](mortlachindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/mova_za2_z.html)

This instruction operates on a horizontal or vertical ZA two-slice operand within a ZA tile of the specified element size.

The first slice of the two-slice operand is selected by rounding down the sum of the slice index register and the immediate offset to the nearest lower multiple of 2, modulo the number of slices in the tile.

The immediate offset is a multiple of 2 in the range 0 to the number of elements in a 128-bit vector segment minus 2.

This instruction is unpredicated.

This instruction is used by the alias [MOV (vector to tile, two registers)](mov_mova_za2_z.md).

It has encodings from 4 classes: 8-bit , 16-bit , 32-bit and 64-bit

### 8-bit class (FEAT_SME2)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16 | 15 | 14..13 | 12..10 | 9..6 | 5 | 4 | 3 | 2..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0 | 00 (size) | 000 | 1 | 0 | 0 | V | Rs | 000 | Zn | 0 | 0 | 0 | off3 |

#### Encoding

```asm
MOVA ZA0<HV>.B[<Ws>, <offs1>:<offs2>], { <Zn1>.B-<Zn2>.B }
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
let s : integer = UInt('011'::Rs);
let nreg : integer{} = 2;
let esize : integer{} = 8;
let n : integer = UInt(Zn::'0');
let d : integer = 0;
let offset : integer = UInt(off3::'0');
let vertical : boolean = V == '1';
```

### 16-bit class (FEAT_SME2)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16 | 15 | 14..13 | 12..10 | 9..6 | 5 | 4 | 3 | 2 | 1..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0 | 01 (size) | 000 | 1 | 0 | 0 | V | Rs | 000 | Zn | 0 | 0 | 0 | ZAd | off2 |

#### Encoding

```asm
MOVA <ZAd><HV>.H[<Ws>, <offs1>:<offs2>], { <Zn1>.H-<Zn2>.H }
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
let s : integer = UInt('011'::Rs);
let nreg : integer{} = 2;
let esize : integer{} = 16;
let n : integer = UInt(Zn::'0');
let d : integer = UInt(ZAd);
let offset : integer = UInt(off2::'0');
let vertical : boolean = V == '1';
```

### 32-bit class (FEAT_SME2)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16 | 15 | 14..13 | 12..10 | 9..6 | 5 | 4 | 3 | 2..1 | 0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0 | 10 (size) | 000 | 1 | 0 | 0 | V | Rs | 000 | Zn | 0 | 0 | 0 | ZAd | o1 |

#### Encoding

```asm
MOVA <ZAd><HV>.S[<Ws>, <offs1>:<offs2>], { <Zn1>.S-<Zn2>.S }
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
let s : integer = UInt('011'::Rs);
let nreg : integer{} = 2;
let esize : integer{} = 32;
let n : integer = UInt(Zn::'0');
let d : integer = UInt(ZAd);
let offset : integer = UInt(o1::'0');
let vertical : boolean = V == '1';
```

### 64-bit class (FEAT_SME2)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16 | 15 | 14..13 | 12..10 | 9..6 | 5 | 4 | 3 | 2..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0 | 11 (size) | 000 | 1 | 0 | 0 | V | Rs | 000 | Zn | 0 | 0 | 0 | ZAd |

#### Encoding

```asm
MOVA <ZAd><HV>.D[<Ws>, <offs1>:<offs2>], { <Zn1>.D-<Zn2>.D }
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
let s : integer = UInt('011'::Rs);
let nreg : integer{} = 2;
let esize : integer{} = 64;
let n : integer = UInt(Zn::'0');
let d : integer = UInt(ZAd);
let offset : integer = 0;
let vertical : boolean = V == '1';
```

## Assembler Symbols

- **`<HV>`**: Is the horizontal or vertical slice indicator, encoded in "V":

  | V | \<HV\> |
  | --- | --- |
  | 0 | H |
  | 1 | V |
- **`<Ws>`**: Is the 32-bit name of the slice index register W12-W15, encoded as "Rs" plus 12.
- **`<offs1>`**: For the "8-bit" variant: is the first slice index offset, encoded as "off3" field times 2.
- **`<offs1>`**: For the "16-bit" variant: is the first slice index offset, encoded as "off2" field times 2.
- **`<offs1>`**: For the "32-bit" variant: is the first slice index offset, encoded as "o1" field times 2.
- **`<offs1>`**: For the "64-bit" variant: is the first slice index offset, with implicit value 0.
- **`<offs2>`**: For the "8-bit" variant: is the second slice index offset, encoded as "off3" field times 2 plus 1.
- **`<offs2>`**: For the "16-bit" variant: is the second slice index offset, encoded as "off2" field times 2 plus 1.
- **`<offs2>`**: For the "32-bit" variant: is the second slice index offset, encoded as "o1" field times 2 plus 1.
- **`<offs2>`**: For the "64-bit" variant: is the second slice index offset, with implicit value 1.
- **`<Zn1>`**: Is the name of the first scalable vector register of the source multi-vector group, encoded as "Zn" times 2.
- **`<Zn2>`**: Is the name of the second scalable vector register of the source multi-vector group, encoded as "Zn" times 2 plus 1.
- **`<ZAd>`**: For the "16-bit" variant: is the name of the ZA tile ZA0-ZA1 to be accessed, encoded in the "ZAd" field.
- **`<ZAd>`**: For the "32-bit" variant: is the name of the ZA tile ZA0-ZA3 to be accessed, encoded in the "ZAd" field.
- **`<ZAd>`**: For the "64-bit" variant: is the name of the ZA tile ZA0-ZA7 to be accessed, encoded in the "ZAd" field.

## Operation

```asl
CheckStreamingSVEAndZAEnabled();
let VL : integer{} = CurrentVL();
if nreg == 4 && esize == 64 && VL < 256 then EndOfDecode(Decode_UNDEF); end;
let slices : integer = VL DIV esize;
let index : bits(32) = X{32}(s);
let slice : integer = ((UInt(index) - UInt(index) MOD nreg) + offset) MOD slices;
for r = 0 to nreg-1 do
    let result : bits(VL) = Z{VL}(n + r);
    ZAslice{VL}(d, esize, vertical, slice + r) = result;
end;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
