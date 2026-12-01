# FMMLA (non-widening) — Half-precision matrix multiply-accumulate

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/fmmla_advsimd_fp16fp16.html)

This instruction multiplies the 2x2 matrix of half-precision values in each 64-bit segment of the first source vector by the 2x2 matrix of half-precision values in the corresponding 64-bit segment of the second source vector. The intermediate products are rounded before they are summed, and the intermediate sum is rounded before accumulation into the 2x2 half-precision matrix held in the corresponding 64-bit segment of the addend and destination vector. This is equivalent to performing a 2-way dot product per destination element.

### Advanced SIMD class (FEAT_F16MM)

| 31 | 30 | 29 | 28 | 27..25 | 24 | 23..22 | 21 | 20..16 | 15 | 14..11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 (Q) | 0 (U) | 0 | 111 | 0 | 11 (size) | 0 | Rm | 1 | 1101 (opcode) | 1 | Rn | Rd |

#### Encoding

```asm
FMMLA <Vd>.8H, <Vn>.8H, <Vm>.8H
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_F16MM) then EndOfDecode(Decode_UNDEF); end;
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
let operand1 : bits(128) = V{}(n);
let operand2 : bits(128) = V{}(m);
let operand3 : bits(128) = V{}(d);

var result : bits(128);

for s = 0 to 1 do
    let op1 : bits(64) = operand1[s*:64];
    let op2 : bits(64) = operand2[s*:64];
    let acc : bits(64) = operand3[s*:64];
    result[s*:64] = FPMatMulAdd{64}(acc, op1, op2, 16, FPCR());
end;

V{128}(d) = result;
```
