# RAX1 — Rotate and exclusive-OR

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/rax1_advsimd.html)

This instruction rotates each 64-bit element of the 128-bit vector in a source SIMD&FP register left by 1, performs a bitwise exclusive-OR of the resulting 128-bit vector and the vector in another source SIMD&FP register, and writes the result to the destination SIMD&FP register.

### Advanced SIMD class (FEAT_SHA3)

| 31..28 | 27..25 | 24..23 | 22..21 | 20..16 | 15 | 14 | 13..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1100 | 111 | 00 | 11 | Rm | 1 | 0 (O) | 00 | 11 (opcode) | Rn | Rd |

#### Encoding

```asm
RAX1 <Vd>.2D, <Vn>.2D, <Vm>.2D
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SHA3) then EndOfDecode(Decode_UNDEF); end;
let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let m : integer{} = UInt(Rm);
```

## Assembler Symbols

- **`<Vd>`**: Is the name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<Vn>`**: Is the name of the first SIMD&FP source register, encoded in the "Rn" field.
- **`<Vm>`**: Is the name of the second SIMD&FP source register, encoded in the "Rm" field.

## Operation

```asl
AArch64_CheckFPAdvSIMDEnabled();

let Vm : bits(128) = V{}(m);
let Vn : bits(128) = V{}(n);
V{128}(d) = Vn XOR (ROL(Vm[127:64], 1)::ROL(Vm[63:0], 1));
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
