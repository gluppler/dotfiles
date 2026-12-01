# SHA1H — SHA1 fixed rotate

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/sha1h_advsimd.html)

This instruction reads a 32-bit value from the source vector. The value undergoes the fixed 30-bit left rotate operation defined by the SHA-1 standard. The resulting 32-bit value is placed in the destination vector.

### Advanced SIMD class (FEAT_SHA1)

| 31..28 | 27..25 | 24 | 23..22 | 21..17 | 16..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0101 | 111 | 0 | 00 (size) | 10100 | 00000 (opcode) | 10 | Rn | Rd |

#### Encoding

```asm
SHA1H <Sd>, <Sn>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SHA1) then EndOfDecode(Decode_UNDEF); end;
let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
```

## Assembler Symbols

- **`<Sd>`**: Is the 32-bit name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<Sn>`**: Is the 32-bit name of the SIMD&FP source register, encoded in the "Rn" field.

## Operation

```asl
AArch64_CheckFPAdvSIMDEnabled();

let operand : bits(32) = V{}(n);        // read element [0] only,  [1-3] zeroed
V{32}(d) = ROL(operand, 30);
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
