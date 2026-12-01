# SQDMULLB (vectors) — Signed saturating doubling multiply (bottom)

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/sqdmullb_z_zz.html)

This instruction multiplies the even-numbered signed elements of the first source vector by the corresponding elements of the second source vector, and then doubles the result and places the results in the overlapping double-width elements of the destination vector. Each result element is saturated to the double-width N-bit element's signed integer range -2<sup>(N-1)</sup> to (2<sup>(N-1)</sup>)-1. This instruction is unpredicated.

### SVE2 class (FEAT_SVE2 || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..16 | 15 | 14..13 | 12 | 11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 010 | 0010 | 1 | size | 0 | Zm | 0 | 11 | 0 (op) | 0 (U) | 0 (T) | Zn | Zd |

#### Encoding

```asm
SQDMULLB <Zd>.<T>, <Zn>.<Tb>, <Zm>.<Tb>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
if size == '00' then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << UInt(size);
let n : integer = UInt(Zn);
let m : integer = UInt(Zm);
let d : integer = UInt(Zd);
```

## Assembler Symbols

- **`<Zd>`**: Is the name of the destination scalable vector register, encoded in the "Zd" field.
- **`<T>`**: Is the size specifier, encoded in "size":

  | size | \<T\> |
  | --- | --- |
  | 00 | RESERVED |
  | 01 | H |
  | 10 | S |
  | 11 | D |
- **`<Zn>`**: Is the name of the first source scalable vector register, encoded in the "Zn" field.
- **`<Tb>`**: Is the size specifier, encoded in "size":

  | size | \<Tb\> |
  | --- | --- |
  | 00 | RESERVED |
  | 01 | B |
  | 10 | H |
  | 11 | S |
- **`<Zm>`**: Is the name of the second source scalable vector register, encoded in the "Zm" field.

## Operation

```asl
CheckSVEEnabled();
let VL : integer{} = CurrentVL();
let elements : integer = VL DIV esize;
let operand1 : bits(VL) = Z{}(n);
let operand2 : bits(VL) = Z{}(m);
var result : bits(VL);

for e = 0 to elements-1 do
    let element1 : integer = SInt(operand1[(2*e + 0)*:(esize DIV 2)]);
    let element2 : integer = SInt(operand2[(2*e + 0)*:(esize DIV 2)]);
    let res : integer = 2 * element1 * element2;
    result[e*:esize] = SignedSat{esize}(res);
end;

Z{VL}(d) = result;
```
