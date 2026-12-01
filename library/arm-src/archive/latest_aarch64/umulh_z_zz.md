# UMULH (unpredicated) — Unsigned multiply returning high half (unpredicated)

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/umulh_z_zz.html)

This instruction performs a widening multiplication of unsigned integer values of all elements of the first source vector by the corresponding elements of the second source vector and places the high half of the result in the corresponding elements of the destination vector. This instruction is unpredicated.

### SVE2 class (FEAT_SVE2 || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..16 | 15..13 | 12 | 11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 0 | size | 1 | Zm | 011 | 0 | 1 | 1 (U) | Zn | Zd |

#### Encoding

```asm
UMULH <Zd>.<T>, <Zn>.<T>, <Zm>.<T>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
let esize : integer{} = 8 << UInt(size);
let n : integer = UInt(Zn);
let m : integer = UInt(Zm);
let d : integer = UInt(Zd);
let unsigned : boolean = TRUE;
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
CheckSVEEnabled();
let VL : integer{} = CurrentVL();
let elements : integer = VL DIV esize;
let operand1 : bits(VL) = Z{}(n);
let operand2 : bits(VL) = Z{}(m);
var result : bits(VL);

for e = 0 to elements-1 do
    let op1elt : bits(esize) = operand1[e*:esize];
    let op2elt : bits(esize) = operand2[e*:esize];
    let element1 : integer = if unsigned then UInt(op1elt) else SInt(op1elt);
    let element2 : integer = if unsigned then UInt(op2elt) else SInt(op2elt);
    let product : integer = (element1 * element2) >> esize;
    result[e*:esize] = product[esize-1:0];
end;

Z{VL}(d) = result;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
