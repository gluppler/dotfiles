# SHA512H2 — SHA-512 hash update part 2

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/sha512h2_advsimd.html)

This instruction takes the values from the three 128-bit source SIMD&FP registers and produces a 128-bit output value that combines the sigma0 and majority functions of two iterations of the SHA-512 calculation. It returns this value to the destination SIMD&FP register.

### Advanced SIMD class (FEAT_SHA512)

| 31..28 | 27..25 | 24..23 | 22..21 | 20..16 | 15 | 14 | 13..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1100 | 111 | 00 | 11 | Rm | 1 | 0 (O) | 00 | 01 (opcode) | Rn | Rd |

#### Encoding

```asm
SHA512H2 <Qd>, <Qn>, <Vm>.2D
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SHA512) then EndOfDecode(Decode_UNDEF); end;
let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let m : integer{} = UInt(Rm);
```

## Assembler Symbols

- **`<Qd>`**: Is the 128-bit name of the SIMD&FP source and destination register, encoded in the "Rd" field.
- **`<Qn>`**: Is the 128-bit name of the second SIMD&FP source register, encoded in the "Rn" field.
- **`<Vm>`**: Is the name of the third SIMD&FP source register, encoded in the "Rm" field.

## Operation

```asl
AArch64_CheckFPAdvSIMDEnabled();

var Vtmp : bits(128);
var NSigma0 : bits(64);
let x : bits(128) = V{}(n);
let y : bits(128) = V{}(m);
let w : bits(128) = V{}(d);

NSigma0 =  ROR(y[63:0], 28) XOR ROR(y[63:0], 34) XOR ROR(y[63:0], 39);
Vtmp[127:64] = SHAmajority{64}(x[63:0], y[127:64], y[63:0]);
Vtmp[127:64] = (Vtmp[127:64] + NSigma0 +  w[127:64]);
NSigma0 =  ROR(Vtmp[127:64], 28) XOR ROR(Vtmp[127:64], 34) XOR ROR(Vtmp[127:64], 39);
Vtmp[63:0] = SHAmajority{64}(Vtmp[127:64], y[63:0], y[127:64]);
Vtmp[63:0] =   (Vtmp[63:0] + NSigma0 + w[63:0]);

V{128}(d) = Vtmp;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
