# FCVTN (half-precision to 8-bit floating-point) — Half-precision convert to 8-bit floating-point (vector)

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/fcvtn_advsimd_168.html)

This instruction converts half-precision elements of the two source vectors to 8-bit floating-point while scaling the values by 2<sup>SInt(FPMR.NSCALE[4:0])</sup>, and places the in-order results in the 8-bit elements of the destination vector.

The 8-bit floating-point encoding format is selected by FPMR.F8D.

### Advanced SIMD class (FEAT_FP8)

| 31 | 30 | 29 | 28 | 27..25 | 24 | 23..22 | 21 | 20..16 | 15 | 14..11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | Q | 0 (U) | 0 | 111 | 0 | 01 (size) | 0 | Rm | 1 | 1110 (opcode) | 1 | Rn | Rd |

#### Encoding

```asm
FCVTN <Vd>.<Ta>, <Vn>.<Tb>, <Vm>.<Tb>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_FP8) then EndOfDecode(Decode_UNDEF); end;
let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let m : integer{} = UInt(Rm);
let datasize : integer{} = if Q == '1' then 128 else 64;
let elements : integer = datasize DIV 16;
```

## Assembler Symbols

- **`<Vd>`**: Is the name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<Ta>`**: Is an arrangement specifier, encoded in "Q":

  | Q | \<Ta\> |
  | --- | --- |
  | 0 | 8B |
  | 1 | 16B |
- **`<Vn>`**: Is the name of the first SIMD&FP source register, encoded in the "Rn" field.
- **`<Tb>`**: Is an arrangement specifier, encoded in "Q":

  | Q | \<Tb\> |
  | --- | --- |
  | 0 | 4H |
  | 1 | 8H |
- **`<Vm>`**: Is the name of the second SIMD&FP source register, encoded in the "Rm" field.

## Operation

```asl
CheckFPMREnabled(); AArch64_CheckFPAdvSIMDEnabled();
let operand1 : bits(datasize) = V{}(n);
let operand2 : bits(datasize) = V{}(m);
var result : bits(datasize);

for e = 0 to elements-1 do
    result[(0*elements + e)*:8] = FPConvertFP8{8, 16}(operand1[e*:16], FPCR(), FPMR());
    result[(1*elements + e)*:8] = FPConvertFP8{8, 16}(operand2[e*:16], FPCR(), FPMR());
end;

V{datasize}(d) = result;
```
