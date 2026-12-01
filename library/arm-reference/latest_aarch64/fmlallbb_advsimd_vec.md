# FMLALLBB, FMLALLBT, FMLALLTB, FMLALLTT (vector) — 8-bit floating-point multiply-add to single-precision (vector)

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/fmlallbb_advsimd_vec.html)

This instruction widens the first (bottom bottom), second (bottom top), third (top bottom), or fourth (top top) 8-bit element of each 32-bit container in the first and second source vectors to single-precision format and multiplies the corresponding elements. The intermediate products are scaled by 2<sup>-UInt(FPMR.LSCALE)</sup>, before being destructively added without intermediate rounding to the single-precision elements of the destination vector that overlap with the corresponding 8-bit floating-point elements in the source vectors.

The 8-bit floating-point encoding format for the elements of the first source vector is selected by FPMR.F8S1. The 8-bit floating-point encoding format for the elements of the second source vector is selected by FPMR.F8S2.

### Advanced SIMD class (FEAT_FP8FMA)

| 31 | 30 | 29 | 28..24 | 23..22 | 21 | 20..16 | 15 | 14..11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | Q | 0 (U) | 01110 | 0x (size) | 0 | Rm | 1 | 1000 (opcode) | 1 | Rn | Rd |

#### FMLALLBB encoding (Q == 0 && size == 00)

```asm
FMLALLBB <Vd>.4S, <Vn>.16B, <Vm>.16B
```

#### FMLALLBT encoding (Q == 0 && size == 01)

```asm
FMLALLBT <Vd>.4S, <Vn>.16B, <Vm>.16B
```

#### FMLALLTB encoding (Q == 1 && size == 00)

```asm
FMLALLTB <Vd>.4S, <Vn>.16B, <Vm>.16B
```

#### FMLALLTT encoding (Q == 1 && size == 01)

```asm
FMLALLTT <Vd>.4S, <Vn>.16B, <Vm>.16B
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_FP8FMA) then EndOfDecode(Decode_UNDEF); end;
let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let m : integer{} = UInt(Rm);
let elements : integer = 128 DIV 32;
let sel : integer = UInt(Q::size[0]);
```

## Assembler Symbols

- **`<Vd>`**: Is the name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<Vn>`**: Is the name of the first SIMD&FP source register, encoded in the "Rn" field.
- **`<Vm>`**: Is the name of the second SIMD&FP source register, encoded in the "Rm" field.

## Operation

```asl
CheckFPMREnabled(); AArch64_CheckFPAdvSIMDEnabled();
let operand1 : bits(128) = V{}(n);
let operand2 : bits(128) = V{}(m);
let operand3 : bits(128) = V{}(d);
var result : bits(128);

for e = 0 to elements-1 do
    let element1 : bits(8)  = operand1[(4 * e + sel)*:8];
    let element2 : bits(8)  = operand2[(4 * e + sel)*:8];
    let element3 : bits(32) = operand3[e*:32];
    result[e*:32] = FP8MulAddFP{32}(element3, element1, element2, FPCR(), FPMR());
end;

V{128}(d) = result;
```
