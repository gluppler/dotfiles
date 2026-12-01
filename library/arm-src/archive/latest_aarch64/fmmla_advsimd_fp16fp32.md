# FMMLA (widening, half-precision to single-precision) — Half-precision matrix multiply-accumulate to single-precision

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/fmmla_advsimd_fp16fp32.html)

This instruction multiplies the 2×4 matrix of half-precision values held in the first source vector by the 4×2 matrix of half-precision values in the second source vector. The intermediate single-precision results are calculated as a sum of two fused sum-of-products using two pairs of adjacent half-precision values from each of the source vectors, and rounded before accumulation into the 2×2 matrix of single-precision results in the destination vector. This is equivalent to performing a 4-way dot product per destination element.

### Advanced SIMD class (FEAT_F16F32MM)

| 31 | 30 | 29 | 28 | 27..25 | 24 | 23..22 | 21 | 20..16 | 15 | 14..11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 (Q) | 0 (U) | 0 | 111 | 0 | 01 (size) | 0 | Rm | 1 | 1101 (opcode) | 1 | Rn | Rd |

#### Encoding

```asm
FMMLA <Vd>.4S, <Vn>.8H, <Vm>.8H
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_F16F32MM) then EndOfDecode(Decode_UNDEF); end;
let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let m : integer{} = UInt(Rm);
```

## Assembler Symbols

- **`<Vd>`**: Is the name of the SIMD&FP third source and destination register, encoded in the "Rd" field.
- **`<Vn>`**: Is the name of the first SIMD&FP source register, encoded in the "Rn" field.
- **`<Vm>`**: Is the name of the second SIMD&FP source register, encoded in the "Rm" field.

## Operation

```asl
AArch64_CheckFPAdvSIMDEnabled();
let op1 : bits(128) = V{}(n);
let op2 : bits(128) = V{}(m);
let acc : bits(128) = V{}(d);

V{128}(d) = FPMatMulAddH{128}(acc, op1, op2, FPCR());
```
