# FMLALB, FMLALT (by element) — 8-bit floating-point multiply-add to half-precision (vector, by element)

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/fmlalb_advsimd_elem.html)

This instruction widens the even-numbered (bottom) or odd-numbered (top) 8-bit elements in the first source vector and the indexed element from the second source vector to half-precision format and multiplies the corresponding elements. The intermediate products are scaled by 2<sup>-UInt(FPMR.LSCALE[3:0])</sup>, before being destructively added without intermediate rounding to the half-precision elements of the destination vector that overlap with the corresponding 8-bit floating-point elements in the first source vector.

The 8-bit floating-point encoding format for the elements of the first source vector is selected by FPMR.F8S1. The 8-bit floating-point encoding format for the elements of the second source vector is selected by FPMR.F8S2.

### Advanced SIMD class (FEAT_FP8FMA)

| 31 | 30 | 29 | 28..24 | 23..22 | 21 | 20 | 19..16 | 15..12 | 11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | Q | 0 (U) | 01111 | 11 (size) | L | M | Rm | 0000 (opcode) | H | 0 | Rn | Rd |

#### FMLALB encoding (Q == 0)

```asm
FMLALB <Vd>.8H, <Vn>.16B, <Vm>.B[<index>]
```

#### FMLALT encoding (Q == 1)

```asm
FMLALT <Vd>.8H, <Vn>.16B, <Vm>.B[<index>]
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_FP8FMA) then EndOfDecode(Decode_UNDEF); end;
let n : integer = UInt(Rn);
let m : integer = UInt('00'::Rm[2:0]);
let d : integer = UInt(Rd);
let index : integer = UInt(H::L::M::Rm[3]);
let elements : integer = 128 DIV 16;
let sel : integer = UInt(Q);
```

## Assembler Symbols

- **`<Vd>`**: Is the name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<Vn>`**: Is the name of the first SIMD&FP source register, encoded in the "Rn" field.
- **`<Vm>`**: Is the name of the second SIMD&FP source register, in the range V0 to V7, encoded in the "Rm\<2:0\>" field.
- **`<index>`**: Is the element index, in the range 0 to 15, encoded in the "H:L:M:Rm\<3\>" fields.

## Operation

```asl
CheckFPMREnabled(); AArch64_CheckFPAdvSIMDEnabled();
let operand1 : bits(128) = V{}(n);
let operand2 : bits(128) = V{}(m);
let operand3 : bits(128) = V{}(d);
var result : bits(128);

for e = 0 to elements-1 do
    let element1 : bits(8) = operand1[(2 * e + sel)*:8];
    let element2 : bits(8) = operand2[index*:8];
    let element3 : bits(16) = operand3[e*:16];
    result[e*:16] = FP8MulAddFP{16}(element3, element1, element2, FPCR(), FPMR());
end;

V{128}(d) = result;
```
