# SHA1SU1 — SHA1 schedule update 1

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/sha1su1_advsimd.html)

This instruction reads four intermediate values for SHA-1 message schedule updates from the first source vector, together with previously computed SHA-1 message schedule words from the second source vector. The values undergo the second part of four successive SHA-1 message schedule updates, applying the exclusive-OR and rotate operations defined by the SHA-1 standard. The resulting four 32-bit message schedule words are destructively placed in the first source vector.

### Advanced SIMD class (FEAT_SHA1)

| 31..28 | 27..25 | 24 | 23..22 | 21..17 | 16..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0101 | 111 | 0 | 00 (size) | 10100 | 00001 (opcode) | 10 | Rn | Rd |

#### Encoding

```asm
SHA1SU1 <Vd>.4S, <Vn>.4S
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SHA1) then EndOfDecode(Decode_UNDEF); end;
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
let T : bits(128) = operand1 XOR LSR(operand2, 32);

var result : bits(128);
result[31:0]   = ROL(T[31:0],   1);
result[63:32]  = ROL(T[63:32],  1);
result[95:64]  = ROL(T[95:64],  1);
result[127:96] = ROL(T[127:96], 1) XOR ROL(T[31:0], 2);
V{128}(d) = result;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
