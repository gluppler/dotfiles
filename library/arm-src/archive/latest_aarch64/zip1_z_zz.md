# ZIP1, ZIP2 (vectors) — Interleave elements from two half vectors

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/zip1_z_zz.html)

This instruction interleaves alternating elements from the lowest or highest halves of the first and second source vectors, and places the values in the destination vector. This instruction is unpredicated.

The High halves (quadwords) and Low halves (quadwords) variants require an Effective SVE vector length of at least 256 bits. ID_AA64ZFR0_EL1.F64MM or ID_AA64ZFR0_EL1.EltPerm indicates whether the High halves (quadwords) and Low halves (quadwords) variants are implemented. The High halves (quadwords) and Low halves (quadwords) variants are legal when executed in Streaming SVE mode if FEAT_SVE_PERM256 is implemented.

It has encodings from 4 classes: High halves , High halves (quadwords) , Low halves and Low halves (quadwords)

### High halves class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..16 | 15..13 | 12..11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 1 | size | 1 | Zm | 011 | 00 | 1 (H) | Zn | Zd |

#### Encoding

```asm
ZIP2 <Zd>.<T>, <Zn>.<T>, <Zm>.<T>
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

### High halves (quadwords) class (FEAT_F64MM || FEAT_SVE_PERM256)

| 31..29 | 28..25 | 24..23 | 22 | 21 | 20..16 | 15..13 | 12..11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 11 | 0 | 1 | Zm | 000 | 00 (opc) | 1 (H) | Zn | Zd |

#### Encoding

```asm
ZIP2 <Zd>.Q, <Zn>.Q, <Zm>.Q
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

### Low halves class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..16 | 15..13 | 12..11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 1 | size | 1 | Zm | 011 | 00 | 0 (H) | Zn | Zd |

#### Encoding

```asm
ZIP1 <Zd>.<T>, <Zn>.<T>, <Zm>.<T>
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

### Low halves (quadwords) class (FEAT_F64MM || FEAT_SVE_PERM256)

| 31..29 | 28..25 | 24..23 | 22 | 21 | 20..16 | 15..13 | 12..11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 11 | 0 | 1 | Zm | 000 | 00 (opc) | 0 (H) | Zn | Zd |

#### Encoding

```asm
ZIP1 <Zd>.Q, <Zn>.Q, <Zm>.Q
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

let base : integer = part * pairs;
for p = 0 to pairs-1 do
    result[(2*p+0)*:esize] = operand1[(base+p)*:esize];
    result[(2*p+1)*:esize] = operand2[(base+p)*:esize];
end;

Z{VL}(d) = result;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
