# PMULLB — Polynomial multiply long (bottom)

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/pmullb_z_zz.html)

This instruction performs a polynomial multiplication over [0, 1] of the even-numbered elements of the first source vector by the corresponding elements of the second source vector, and places the results in the overlapping double-width elements of the destination vector. This instruction is unpredicated.

ID_AA64ZFR0_EL1.AES indicates whether the 128-bit element variant is implemented. The 128-bit element variant is legal when executed in Streaming SVE mode if one of the following is true:

- Both FEAT_SSVE_AES and FEAT_SVE_PMULL128 are implemented.
- FEAT_SME_FA64 is implemented and enabled.

It has encodings from 2 classes: 16-bit or 64-bit elements and 128-bit element

### 16-bit or 64-bit elements class (FEAT_SVE2 || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..16 | 15 | 14..13 | 12 | 11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 010 | 0010 | 1 | != 00 (size) | 0 | Zm | 0 | 11 | 0 (op) | 1 (U) | 0 (T) | Zn | Zd |

#### Encoding

```asm
PMULLB <Zd>.<T>, <Zn>.<Tb>, <Zm>.<Tb>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
if size == '10' then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << UInt(size);
let n : integer = UInt(Zn);
let m : integer = UInt(Zm);
let d : integer = UInt(Zd);
```

### 128-bit element class (FEAT_SVE_PMULL128)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..16 | 15 | 14..13 | 12 | 11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 010 | 0010 | 1 | 00 (size) | 0 | Zm | 0 | 11 | 0 (op) | 1 (U) | 0 (T) | Zn | Zd |

#### Encoding

```asm
PMULLB <Zd>.Q, <Zn>.D, <Zm>.D
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE_PMULL128) then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 128;
let n : integer = UInt(Zn);
let m : integer = UInt(Zm);
let d : integer = UInt(Zd);
```

## Assembler Symbols

- **`<Zd>`**: Is the name of the destination scalable vector register, encoded in the "Zd" field.
- **`<T>`**: Is the size specifier, encoded in "size":

  | size | \<T\> |
  | --- | --- |
  | 01 | H |
  | 10 | RESERVED |
  | 11 | D |
- **`<Zn>`**: Is the name of the first source scalable vector register, encoded in the "Zn" field.
- **`<Tb>`**: Is the size specifier, encoded in "size":

  | size | \<Tb\> |
  | --- | --- |
  | 01 | B |
  | 10 | RESERVED |
  | 11 | S |
- **`<Zm>`**: Is the name of the second source scalable vector register, encoded in the "Zm" field.

## Operation

```asl
if esize == 128 then
    if IsFeatureImplemented(FEAT_SSVE_AES) then
        CheckSVEEnabled();
    else
        CheckNonStreamingSVEEnabled();
    end;
else
    CheckSVEEnabled();
end;
let VL : integer{} = CurrentVL();
let elements : integer = VL DIV esize;
let operand1 : bits(VL) = Z{}(n);
let operand2 : bits(VL) = Z{}(m);
var result : bits(VL);

for e = 0 to elements-1 do
    let element1 : bits(esize DIV 2) = operand1[(2*e + 0)*:(esize DIV 2)];
    let element2 : bits(esize DIV 2) = operand2[(2*e + 0)*:(esize DIV 2)];
    result[e*:esize] = PolynomialMult{esize DIV 2, esize DIV 2}(element1, element2);
end;

Z{VL}(d) = result;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
