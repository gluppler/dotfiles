# AESIMC — AES inverse mix columns

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/aesimc_advsimd.html)

This instruction reads a 16-byte state array from the source vector and performs a single round of the InvMixColumns() transformation on the state array in accordance with the AES standard. The updated state array is placed in the destination vector.

### Advanced SIMD class (FEAT_AES)

| 31..28 | 27..25 | 24 | 23..22 | 21..17 | 16..13 | 12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0100 | 111 | 0 | 00 (size) | 10100 | 0011 | 1 (D) | 10 | Rn | Rd |

#### Encoding

```asm
AESIMC <Vd>.16B, <Vn>.16B
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_AES) then EndOfDecode(Decode_UNDEF); end;
let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
```

## Assembler Symbols

- **`<Vd>`**: Is the name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<Vn>`**: Is the name of the SIMD&FP source register, encoded in the "Rn" field.

## Operation

```asl
AArch64_CheckFPAdvSIMDEnabled();

let operand : bits(128) = V{}(n);
V{128}(d) = AESInvMixColumns(operand);
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
