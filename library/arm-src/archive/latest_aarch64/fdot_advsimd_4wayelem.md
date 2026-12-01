# FDOT (8-bit floating-point to single-precision, by element) — 8-bit floating-point dot product to single-precision (vector, by element)

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/fdot_advsimd_4wayelem.html)

This instruction calculates the fused sum-of-products of a group of four 8-bit floating-point values held in each 32-bit element of the first source vector and a group of four 8-bit floating-point values in an indexed 32-bit element of the second source vector. The single-precision sum-of-products are scaled by 2<sup>-UInt(FPMR.LSCALE)</sup>, before being destructively added without intermediate rounding to the corresponding single-precision elements of the destination vector.

The 8-bit floating-point groups within the second source vector are specified using an immediate index.

The 8-bit floating-point encoding format for the elements of the first source vector is selected by FPMR.F8S1. The 8-bit floating-point encoding format for the elements of the second source vector is selected by FPMR.F8S2.

### Advanced SIMD class (FEAT_FP8DOT4)

| 31 | 30 | 29 | 28 | 27..25 | 24 | 23..22 | 21 | 20 | 19..16 | 15..12 | 11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | Q | 0 (U) | 0 | 111 | 1 | 00 (size) | L | M | Rm | 0000 (opcode) | H | 0 | Rn | Rd |

#### Encoding

```asm
FDOT <Vd>.<Ta>, <Vn>.<Tb>, <Vm>.4B[<index>]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_FP8DOT4) then
    EndOfDecode(Decode_UNDEF);
end;
let n : integer = UInt(Rn);
let d : integer = UInt(Rd);
let m : integer = UInt(M::Rm);
let i : integer = UInt(H::L);

let datasize : integer{} = if Q == '1' then 128 else 64;
let esize : integer{} = 32;
let elements : integer = datasize DIV esize;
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
  | 0 | 8B |
  | 1 | 16B |
- **`<Vm>`**: Is the name of the second SIMD&FP source register, encoded in the "M:Rm" fields.
- **`<index>`**: Is the immediate index of a group of four 8-bit values, in the range 0 to 3, encoded in the "H:L" fields.

## Operation

```asl
CheckFPMREnabled(); AArch64_CheckFPAdvSIMDEnabled();
let operand1 : bits(datasize) = V{}(n);
let operand2 : bits(128) = V{}(m);
let operand3 : bits(datasize) = V{}(d);
var result : bits(datasize);

for e = 0 to elements-1 do
    let op1 : bits(esize) = operand1[e*:esize];
    let op2 : bits(esize) = operand2[i*:esize];
    let sum : bits(esize) = operand3[e*:esize];

    result[e*:esize] = FP8DotAddFP{esize, esize}(sum, op1, op2, FPCR(), FPMR());
end;

V{datasize}(d) = result;
```
