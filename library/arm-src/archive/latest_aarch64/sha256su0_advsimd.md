# SHA256SU0 — SHA-256 schedule update 0

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/sha256su0_advsimd.html)

This instruction reads previously computed SHA-256 message schedule words from the first and second source vectors. The values undergo the first part of four successive SHA-256 message schedule updates, applying the sigma0 function and additions defined by the SHA-256 standard. The resulting four 32-bit intermediate values are destructively placed in the first source vector.

### Advanced SIMD class (FEAT_SHA256)

| 31..28 | 27..25 | 24 | 23..22 | 21..17 | 16..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0101 | 111 | 0 | 00 (size) | 10100 | 00010 (opcode) | 10 | Rn | Rd |

#### Encoding

```asm
SHA256SU0 <Vd>.4S, <Vn>.4S
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SHA256) then EndOfDecode(Decode_UNDEF); end;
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
let T : bits(128) = operand2[31:0] :: operand1[127:32];
var result : bits(128);
var elt : bits(32);

for e = 0 to 3 do
    elt = T[e*:32];
    elt = ROR(elt, 7) XOR ROR(elt, 18) XOR LSR(elt, 3);
    result[e*:32] = elt + operand1[e*:32];
end;
V{128}(d) = result;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
