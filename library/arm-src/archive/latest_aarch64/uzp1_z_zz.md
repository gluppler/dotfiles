# UZP1, UZP2 (vectors) — Concatenate even or odd elements from two vectors

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/uzp1_z_zz.html)

This instruction concatenates adjacent even-numbered or odd-numbered elements from the first and second source vectors, and places the values in the destination vector. This instruction is unpredicated.

Note: UZP1 is equivalent to truncating and packing each element from two source vectors into a single destination vector with elements of half the size.

The Even (quadwords) and Odd (quadwords) variants require an Effective SVE vector length of at least 256 bits. ID_AA64ZFR0_EL1.F64MM or ID_AA64ZFR0_EL1.EltPerm indicates whether the Even (quadwords) and Odd (quadwords) variants are implemented. The Even (quadwords) and Odd (quadwords) variants are legal when executed in Streaming SVE mode if FEAT_SVE_PERM256 is implemented.

It has encodings from 4 classes: Even , Even (quadwords) , Odd and Odd (quadwords)

### Even class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..16 | 15..13 | 12..11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 1 | size | 1 | Zm | 011 | 01 | 0 (H) | Zn | Zd |

#### Encoding

```asm
UZP1 <Zd>.<T>, <Zn>.<T>, <Zm>.<T>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
let esize : integer{} = 8 << UInt(size);
let n : integer = UInt(Zn);
let m : integer = UInt(Zm);
let d : integer = UInt(Zd);
let part : integer = 0;
```

### Even (quadwords) class (FEAT_F64MM || FEAT_SVE_PERM256)

| 31..29 | 28..25 | 24..23 | 22 | 21 | 20..16 | 15..13 | 12..11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 11 | 0 | 1 | Zm | 000 | 01 (opc) | 0 (H) | Zn | Zd |

#### Encoding

```asm
UZP1 <Zd>.Q, <Zn>.Q, <Zm>.Q
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_F64MM) && !IsFeatureImplemented(FEAT_SVE_PERM256) then
    EndOfDecode(Decode_UNDEF);
end;
if MaxImplementedVL() < 256 then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 128;
let n : integer = UInt(Zn);
let m : integer = UInt(Zm);
let d : integer = UInt(Zd);
let part : integer = 0;
```

### Odd class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..16 | 15..13 | 12..11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 1 | size | 1 | Zm | 011 | 01 | 1 (H) | Zn | Zd |

#### Encoding

```asm
UZP2 <Zd>.<T>, <Zn>.<T>, <Zm>.<T>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
let esize : integer{} = 8 << UInt(size);
let n : integer = UInt(Zn);
let m : integer = UInt(Zm);
let d : integer = UInt(Zd);
let part : integer = 1;
```

### Odd (quadwords) class (FEAT_F64MM || FEAT_SVE_PERM256)

| 31..29 | 28..25 | 24..23 | 22 | 21 | 20..16 | 15..13 | 12..11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 11 | 0 | 1 | Zm | 000 | 01 (opc) | 1 (H) | Zn | Zd |

#### Encoding

```asm
UZP2 <Zd>.Q, <Zn>.Q, <Zm>.Q
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_F64MM) && !IsFeatureImplemented(FEAT_SVE_PERM256) then
    EndOfDecode(Decode_UNDEF);
end;
if MaxImplementedVL() < 256 then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 128;
let n : integer = UInt(Zn);
let m : integer = UInt(Zm);
let d : integer = UInt(Zd);
let part : integer = 1;
```

## Assembler Symbols

- **`<Zd>`**: Is the name of the destination scalable vector register, encoded in the "Zd" field.
- **`<T>`**: Is the size specifier, encoded in "size":

  | size | \<T\> |
  | --- | --- |
  | 00 | B |
  | 01 | H |
  | 10 | S |
  | 11 | D |
- **`<Zn>`**: Is the name of the first source scalable vector register, encoded in the "Zn" field.
- **`<Zm>`**: Is the name of the second source scalable vector register, encoded in the "Zm" field.

## Operation

```asl
if esize < 128 || IsFeatureImplemented(FEAT_SVE_PERM256) then
    CheckSVEEnabled();
else
    CheckNonStreamingSVEEnabled();
end;
let VL : integer{} = CurrentVL();
if VL < esize * 2 then EndOfDecode(Decode_UNDEF); end;
let pairs : integer = VL DIV (esize * 2);
let operand1 : bits(VL) = Z{}(n);
let operand2 : bits(VL) = Z{}(m);
var result : bits(VL) = Zeros{};

for p = 0 to pairs - 1 do
    result[p*:esize] = operand1[(2*p+part)*:esize];
end;

for p = 0 to pairs - 1 do
    result[(pairs+p)*:esize] = operand2[(2*p+part)*:esize];
end;

Z{VL}(d) = result;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
