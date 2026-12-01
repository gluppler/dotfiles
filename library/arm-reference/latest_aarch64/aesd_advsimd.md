# AESD — AES single round decryption

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/aesd_advsimd.html)

This instruction reads a 16-byte state array from the first source vector, together with a round key from the second source vector. The state array undergoes a single round of the AddRoundKey(), InvShiftRows(), and InvSubBytes() transformations in accordance with the AES standard. The updated state array is destructively placed in the first source vector.

### Advanced SIMD class (FEAT_AES)

| 31..28 | 27..25 | 24 | 23..22 | 21..17 | 16..13 | 12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0100 | 111 | 0 | 00 (size) | 10100 | 0010 | 1 (D) | 10 | Rn | Rd |

#### Encoding

```asm
AESD <Vd>.16B, <Vn>.16B
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_AES) then EndOfDecode(Decode_UNDEF); end;
let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
```

## Assembler Symbols

- **`<Vd>`**: Is the name of the SIMD&FP source and destination register, encoded in the "Rd" field.
- **`<Vn>`**: Is the name of the second SIMD&FP source register, encoded in the "Rn" field.

## Operation

```asl
AArch64_CheckFPAdvSIMDEnabled();

let operand1 : bits(128) = V{}(d);
let operand2 : bits(128) = V{}(n);
var result : bits(128) = operand1 XOR operand2;
result = AESInvShiftRows(result);
V{128}(d) = AESInvSubBytes(result);
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
