# EOR3 — Three-way exclusive-OR

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/eor3_advsimd.html)

This instruction performs a three-way exclusive-OR of the values in the three source SIMD&FP registers, and writes the result to the destination SIMD&FP register.

### Advanced SIMD class (FEAT_SHA3)

| 31..28 | 27..25 | 24..23 | 22..21 | 20..16 | 15 | 14..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1100 | 111 | 00 | 00 (Op0) | Rm | 0 | Ra | Rn | Rd |

#### Encoding

```asm
EOR3 <Vd>.16B, <Vn>.16B, <Vm>.16B, <Va>.16B
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SHA3) then EndOfDecode(Decode_UNDEF); end;
let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let m : integer{} = UInt(Rm);
let a : integer{} = UInt(Ra);
```

## Assembler Symbols

- **`<Vd>`**: Is the name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<Vn>`**: Is the name of the first SIMD&FP source register, encoded in the "Rn" field.
- **`<Vm>`**: Is the name of the second SIMD&FP source register, encoded in the "Rm" field.
- **`<Va>`**: Is the name of the third SIMD&FP source register, encoded in the "Ra" field.

## Operation

```asl
AArch64_CheckFPAdvSIMDEnabled();

let operand1 : bits(128) = V{}(m);
let operand2 : bits(128) = V{}(n);
let operand3 : bits(128) = V{}(a);
V{128}(d) = operand2 XOR operand1 XOR operand3;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
