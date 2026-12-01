# MOVAZ (tile to vector, single) — Move and zero ZA tile slice to Z vector

[Archive index](../README.md) · [SME instructions](mortlachindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/movaz_z_rza.html)

This instruction operates on a horizontal or vertical slice within a named ZA tile of the specified element size. The tile slice is zeroed after moving its contents to the destination vector.

The slice number within the tile is selected by the sum of the slice index register and immediate offset, modulo the number of such elements in a vector. The immediate offset is in the range 0 to the number of elements in a 128-bit vector segment minus 1.

This instruction is unpredicated.

It has encodings from 5 classes: 8-bit , 16-bit , 32-bit , 64-bit and 128-bit

### 8-bit class (FEAT_SME2p1)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16 | 15 | 14..13 | 12..10 | 9 | 8..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0 | 00 (size) | 000 | 0 | 1 | 0 (Q) | V | Rs | 000 | 1 | off4 | Zd |

#### Encoding

```asm
MOVAZ <Zd>.B, ZA0<HV>.B[<Ws>, <offs>]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2p1) then EndOfDecode(Decode_UNDEF); end;
let s : integer = UInt('011'::Rs);
let n : integer = 0;
let offset : integer = UInt(off4);
let esize : integer{} = 8;
let d : integer = UInt(Zd);
let vertical : boolean = V == '1';
```

### 16-bit class (FEAT_SME2p1)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16 | 15 | 14..13 | 12..10 | 9 | 8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0 | 01 (size) | 000 | 0 | 1 | 0 (Q) | V | Rs | 000 | 1 | ZAn | off3 | Zd |

#### Encoding

```asm
MOVAZ <Zd>.H, <ZAn><HV>.H[<Ws>, <offs>]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2p1) then EndOfDecode(Decode_UNDEF); end;
let s : integer = UInt('011'::Rs);
let n : integer = UInt(ZAn);
let offset : integer = UInt(off3);
let esize : integer{} = 16;
let d : integer = UInt(Zd);
let vertical : boolean = V == '1';
```

### 32-bit class (FEAT_SME2p1)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16 | 15 | 14..13 | 12..10 | 9 | 8..7 | 6..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0 | 10 (size) | 000 | 0 | 1 | 0 (Q) | V | Rs | 000 | 1 | ZAn | off2 | Zd |

#### Encoding

```asm
MOVAZ <Zd>.S, <ZAn><HV>.S[<Ws>, <offs>]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2p1) then EndOfDecode(Decode_UNDEF); end;
let s : integer = UInt('011'::Rs);
let n : integer = UInt(ZAn);
let offset : integer = UInt(off2);
let esize : integer{} = 32;
let d : integer = UInt(Zd);
let vertical : boolean = V == '1';
```

### 64-bit class (FEAT_SME2p1)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16 | 15 | 14..13 | 12..10 | 9 | 8..6 | 5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0 | 11 (size) | 000 | 0 | 1 | 0 (Q) | V | Rs | 000 | 1 | ZAn | o1 | Zd |

#### Encoding

```asm
MOVAZ <Zd>.D, <ZAn><HV>.D[<Ws>, <offs>]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2p1) then EndOfDecode(Decode_UNDEF); end;
let s : integer = UInt('011'::Rs);
let n : integer = UInt(ZAn);
let offset : integer = UInt(o1);
let esize : integer{} = 64;
let d : integer = UInt(Zd);
let vertical : boolean = V == '1';
```

### 128-bit class (FEAT_SME2p1)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17 | 16 | 15 | 14..13 | 12..10 | 9 | 8..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0 | 11 (size) | 000 | 0 | 1 | 1 (Q) | V | Rs | 000 | 1 | ZAn | Zd |

#### Encoding

```asm
MOVAZ <Zd>.Q, <ZAn><HV>.Q[<Ws>, <offs>]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2p1) then EndOfDecode(Decode_UNDEF); end;
let s : integer = UInt('011'::Rs);
let n : integer = UInt(ZAn);
let offset : integer = 0;
let esize : integer{} = 128;
let d : integer = UInt(Zd);
let vertical : boolean = V == '1';
```

## Assembler Symbols

- **`<Zd>`**: Is the name of the destination scalable vector register, encoded in the "Zd" field.
- **`<HV>`**: Is the horizontal or vertical slice indicator, encoded in "V":

  | V | \<HV\> |
  | --- | --- |
  | 0 | H |
  | 1 | V |
- **`<Ws>`**: Is the 32-bit name of the slice index register W12-W15, encoded as "Rs" plus 12.
- **`<offs>`**: For the "8-bit" variant: is the slice index offset, in the range 0 to 15, encoded in the "off4" field.
- **`<offs>`**: For the "16-bit" variant: is the slice index offset, in the range 0 to 7, encoded in the "off3" field.
- **`<offs>`**: For the "32-bit" variant: is the slice index offset, in the range 0 to 3, encoded in the "off2" field.
- **`<offs>`**: For the "64-bit" variant: is the slice index offset, in the range 0 to 1, encoded in the "o1" field.
- **`<offs>`**: For the "128-bit" variant: is the slice index offset, with implicit value 0.
- **`<ZAn>`**: For the "16-bit" variant: is the name of the ZA tile ZA0-ZA1 to be accessed, encoded in the "ZAn" field.
- **`<ZAn>`**: For the "32-bit" variant: is the name of the ZA tile ZA0-ZA3 to be accessed, encoded in the "ZAn" field.
- **`<ZAn>`**: For the "64-bit" variant: is the name of the ZA tile ZA0-ZA7 to be accessed, encoded in the "ZAn" field.
- **`<ZAn>`**: For the "128-bit" variant: is the name of the ZA tile ZA0-ZA15 to be accessed, encoded in the "ZAn" field.

## Operation

```asl
CheckStreamingSVEAndZAEnabled();
let VL : integer{} = CurrentVL();
let dim : integer = VL DIV esize;
let index : bits(32) = X{32}(s);
let slice : integer = (UInt(index) + offset) MOD dim;
let operand : bits(VL) = ZAslice{VL}(n, esize, vertical, slice);
ZAslice{VL}(n, esize, vertical, slice) = Zeros{VL};
Z{VL}(d) = operand;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
