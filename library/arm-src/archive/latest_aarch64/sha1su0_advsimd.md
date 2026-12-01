# SHA1SU0 — SHA1 schedule update 0

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/sha1su0_advsimd.html)

This instruction reads previously computed SHA-1 message schedule words from the three source vectors. The values undergo the first part of four successive SHA-1 message schedule updates, applying the exclusive-OR operations defined by the SHA-1 standard. The resulting four 32-bit intermediate values are destructively placed in the first source vector.

### Advanced SIMD class (FEAT_SHA1)

| 31..28 | 27..25 | 24 | 23..22 | 21 | 20..16 | 15 | 14..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0101 | 111 | 0 | 00 (size) | 0 | Rm | 0 | 011 (opcode) | 00 | Rn | Rd |

#### Encoding

```asm
SHA1SU0 <Vd>.4S, <Vn>.4S, <Vm>.4S
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SHA1) then EndOfDecode(Decode_UNDEF); end;
let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let m : integer{} = UInt(Rm);
```

## Assembler Symbols

- **`<Vd>`**: Is the name of the SIMD&FP source and destination register, encoded in the "Rd" field.
- **`<Vn>`**: Is the name of the second SIMD&FP source register, encoded in the "Rn" field.
- **`<Vm>`**: Is the name of the third SIMD&FP source register, encoded in the "Rm" field.

## Operation

```asl
AArch64_CheckFPAdvSIMDEnabled();

let operand1 : bits(128) = V{}(d);
let operand2 : bits(128) = V{}(n);
let operand3 : bits(128) = V{}(m);
var result : bits(128) = operand2[63:0] :: operand1[127:64];
result = result XOR operand1 XOR operand3;
V{128}(d) = result;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
