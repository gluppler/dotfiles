# SUBPT (unpredicated) — Subtract checked pointer vectors (unpredicated)

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/subpt_z_zz.html)

This instruction subtracts, with pointer check, all elements of the second source vector from corresponding elements of the first source vector and places the results in the corresponding elements of the destination vector. This instruction is unpredicated.

This instruction is illegal when executed in Streaming SVE mode, unless FEAT_SME_FA64 is implemented and enabled.

### SVE2 class (FEAT_SVE && FEAT_CPA)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..16 | 15..13 | 12..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 0 | 11 (size) | 1 | Zm | 000 | 011 (opc) | Zn | Zd |

#### Encoding

```asm
SUBPT <Zd>.D, <Zn>.D, <Zm>.D
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) || !IsFeatureImplemented(FEAT_CPA) then
    EndOfDecode(Decode_UNDEF);
end;
let n : integer = UInt(Zn);
let m : integer = UInt(Zm);
let d : integer = UInt(Zd);
```

## Assembler Symbols

- **`<Zd>`**: Is the name of the destination scalable vector register, encoded in the "Zd" field.
- **`<Zn>`**: Is the name of the first source scalable vector register, encoded in the "Zn" field.
- **`<Zm>`**: Is the name of the second source scalable vector register, encoded in the "Zm" field.

## Operation

```asl
CheckNonStreamingSVEEnabled();
let VL : integer{} = CurrentVL();
let elements : integer = VL DIV 64;
let operand1 : bits(VL) = Z{}(n);
let operand2 : bits(VL) = Z{}(m);
var result : bits(VL);

for e = 0 to elements-1 do
    let element1 : bits(64) = operand1[e*:64];
    let element2 : bits(64) = operand2[e*:64];
    let res : bits(64) = element1 - element2;
    result[e*:64] = PointerAddCheck(res, element1);
end;

Z{VL}(d) = result;
```
