# BFMLALB, BFMLALT (vector) — BFloat16 multiply-add to single-precision (vector)

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/bfmlal_advsimd_vec.html)

This instruction widens the even-numbered (bottom) or odd-numbered (top) 16-bit elements in the first and second source vectors from Bfloat16 to single-precision format. The instruction then multiplies and adds these values without intermediate rounding to the single-precision elements of the destination vector that overlap with the corresponding BFloat16 elements in the source vectors.

ID_AA64ISAR1_EL1.BF16 indicates whether this instruction is supported.

### Vector class (FEAT_BF16)

| 31 | 30 | 29 | 28 | 27..25 | 24 | 23..22 | 21 | 20..16 | 15 | 14..11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | Q | 1 (U) | 0 | 111 | 0 | 11 (size) | 0 | Rm | 1 | 1111 (opcode) | 1 | Rn | Rd |

#### Encoding

```asm
BFMLAL<bt> <Vd>.4S, <Vn>.8H, <Vm>.8H
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_BF16) then EndOfDecode(Decode_UNDEF); end;
let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let m : integer{} = UInt(Rm);

let elements : integer = 128 DIV 32;
let sel : integer = UInt(Q);
```

## Assembler Symbols

- **`<bt>`**: Is the bottom or top element specifier, encoded in "Q":

  | Q | \<bt\> |
  | --- | --- |
  | 0 | B |
  | 1 | T |
- **`<Vd>`**: Is the name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<Vn>`**: Is the name of the first SIMD&FP source register, encoded in the "Rn" field.
- **`<Vm>`**: Is the name of the second SIMD&FP source register, encoded in the "Rm" field.

## Operation

```asl
AArch64_CheckFPAdvSIMDEnabled();
let operand1 : bits(128) = V{}(n);
let operand2 : bits(128) = V{}(m);
let operand3 : bits(128) = V{}(d);
var result : bits(128);

for e = 0 to elements-1 do
    let element1 : bits(16) = operand1[(2 * e + sel)*:16];
    let element2 : bits(16) = operand2[(2 * e + sel)*:16];
    let addend : bits(32)   = operand3[e*:32];
    result[e*:32] = BFMulAddH(addend, element1, element2, FPCR());
end;

V{128}(d) = result;
```
