# FDOT (half-precision to single-precision, by element) — Half-precision dot product to single-precision (vector, by element)

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/fdot_advsimd_elt_fp16fp32.html)

This instruction calculates the fused sum-of-products of a pair of half-precision values held in each 32-bit element of the first source vector and a pair of half-precision values held in an indexed 32-bit element of the second source vector, without intermediate rounding, and then destructively adds the single-precision sum-of-products to the corresponding single-precision element of the destination vector.

### Advanced SIMD class (FEAT_F16F32DOT)

| 31 | 30 | 29 | 28 | 27..25 | 24 | 23..22 | 21 | 20 | 19..16 | 15..12 | 11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | Q | 0 (U) | 0 | 111 | 1 | 01 (size) | L | M | Rm | 1001 (opcode) | H | 0 | Rn | Rd |

#### Encoding

```asm
FDOT <Vd>.<Ta>, <Vn>.<Tb>, <Vm>.2H[<index>]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_F16F32DOT) then EndOfDecode(Decode_UNDEF); end;
let n : integer = UInt(Rn);
let m : integer = UInt(M::Rm);
let d : integer = UInt(Rd);
let i : integer = UInt(H::L);
let datasize : integer{} = 64 << UInt(Q);
let elements : integer = datasize DIV 32;
```

## Assembler Symbols

- **`<Vd>`**: Is the name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<Ta>`**: Is an arrangement specifier, encoded in "Q":

  | Q | \<Ta\> |
  | --- | --- |
  | 0 | 2S |
  | 1 | 4S |
- **`<Vn>`**: Is the name of the first SIMD&FP source register, encoded in the "Rn" field.
- **`<Tb>`**: Is an arrangement specifier, encoded in "Q":

  | Q | \<Tb\> |
  | --- | --- |
  | 0 | 4H |
  | 1 | 8H |
- **`<Vm>`**: Is the name of the second SIMD&FP source register, encoded in the "M:Rm" fields.
- **`<index>`**: Is the immediate index of a pair of 16-bit elements in the range 0 to 3, encoded in the "H:L" fields.

## Operation

```asl
AArch64_CheckFPAdvSIMDEnabled();
let operand1 : bits(datasize) = V{}(n);
let operand2 : bits(128) = V{}(m);
let operand3 : bits(datasize) = V{}(d);
var result : bits(datasize);

for e = 0 to elements-1 do
    let elt1_a : bits(16) = operand1[(2 * e + 0)*:16];
    let elt1_b : bits(16) = operand1[(2 * e + 1)*:16];
    let elt2_a : bits(16) = operand2[(2 * i + 0)*:16];
    let elt2_b : bits(16) = operand2[(2 * i + 1)*:16];

    let sum : bits(32) = operand3[e*:32];
    result[e*:32] = FPDotAdd(sum, elt1_a, elt1_b, elt2_a, elt2_b, FPCR());
end;

V{datasize}(d) = result;
```
