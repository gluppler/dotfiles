# FDOT (2-way, vectors, FP16 to FP32) — Half-precision dot product to single-precision

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/fdot_z_zzz.html)

This instruction calculates the fused sum-of-products of a pair of half-precision values held in each 32-bit element of the first source and second source vectors, without intermediate rounding, and then destructively adds the single-precision sum-of-products to the corresponding single-precision element of the destination vector.

This instruction is unpredicated.

### SVE2 class (FEAT_SME2 || FEAT_SVE2p1)

| 31..29 | 28..25 | 24 | 23 | 22 | 21 | 20..16 | 15..14 | 13 | 12..11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 011 | 0010 | 0 | 0 | 0 (op) | 1 | Zm | 10 | 0 | 00 | 0 (o2) | Zn | Zda |

#### Encoding

```asm
FDOT <Zda>.S, <Zn>.H, <Zm>.H
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2) && !IsFeatureImplemented(FEAT_SVE2p1) then
    EndOfDecode(Decode_UNDEF);
end;
let n : integer = UInt(Zn);
let m : integer = UInt(Zm);
let da : integer = UInt(Zda);
```

## Assembler Symbols

- **`<Zda>`**: Is the name of the third source and destination scalable vector register, encoded in the "Zda" field.
- **`<Zn>`**: Is the name of the first source scalable vector register, encoded in the "Zn" field.
- **`<Zm>`**: Is the name of the second source scalable vector register, encoded in the "Zm" field.

## Operation

```asl
CheckSVEEnabled();
let VL : integer{} = CurrentVL();
let elements : integer = VL DIV 32;
let operand1 : bits(VL) = Z{}(n);
let operand2 : bits(VL) = Z{}(m);
let operand3 : bits(VL) = Z{}(da);
var result : bits(VL);

for e = 0 to elements-1 do
    let elt1_a : bits(16) = operand1[(2 * e + 0)*:16];
    let elt1_b : bits(16) = operand1[(2 * e + 1)*:16];
    let elt2_a : bits(16) = operand2[(2 * e + 0)*:16];
    let elt2_b : bits(16) = operand2[(2 * e + 1)*:16];
    var sum : bits(32) = operand3[e*:32];

    sum = FPDotAdd(sum, elt1_a, elt1_b, elt2_a, elt2_b, FPCR());
    result[e*:32] = sum;
end;

Z{VL}(da) = result;
```

## Operational information

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is **CONSTRAINED UNPREDICTABLE**:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
