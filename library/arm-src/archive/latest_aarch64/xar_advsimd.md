# XAR — Exclusive-OR and rotate

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/xar_advsimd.html)

This instruction performs a bitwise exclusive-OR between the 128-bit vector in the first source SIMD&FP register and the 128-bit vector in the second source SIMD&FP register, rotates each 64-bit element of the resulting 128-bit vector right by the value specified by a 6-bit immediate value, and writes the result to the destination SIMD&FP register.

### Advanced SIMD class (FEAT_SHA3)

| 31..28 | 27..25 | 24..23 | 22..21 | 20..16 | 15..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1100 | 111 | 01 | 00 | Rm | imm6 | Rn | Rd |

#### Encoding

```asm
XAR <Vd>.2D, <Vn>.2D, <Vm>.2D, #<imm6>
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
- **`<imm6>`**: Is a rotation right, encoded in "imm6".

## Operation

```asl
AArch64_CheckFPAdvSIMDEnabled();

let Vm : bits(128) = V{}(m);
let Vn : bits(128) = V{}(n);
let tmp : bits(128) = Vn XOR Vm;
V{128}(d) = ROR(tmp[127:64], UInt(imm6))::ROR(tmp[63:0], UInt(imm6));
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
