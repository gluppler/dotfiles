# FRINT32X (scalar) — Floating-point round to 32-bit integer, using current rounding mode (scalar)

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/frint32x_float.html)

This instruction rounds a floating-point value in the SIMD&FP source register to an integral floating-point value that fits into a 32-bit integer size using the rounding mode that is determined by the FPCR, and writes the result to the SIMD&FP destination register.

A zero input returns a zero result with the same sign. When the result value is not numerically equal to the input value, an Inexact exception is raised. When the input is infinite, NaN or out-of-range, the instruction returns the most negative integer representable in the destination size, and an Invalid Operation floating-point exception is raised.

This instruction can generate a floating-point exception. Depending on the settings in FPCR, the exception results in either a flag being set in FPSR or a synchronous exception being generated. For more information, see *Floating-point exceptions and exception traps*.

Depending on the settings in the CPACR_EL1, CPTR_EL2, and CPTR_EL3 registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

### Floating-point class (FEAT_FRINTTS)

| 31 | 30 | 29 | 28..24 | 23..22 | 21..17 | 16..15 | 14..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 (M) | 0 | 0 (S) | 11110 | 0x (ftype) | 10100 | 01 (op) | 10000 | Rn | Rd |

#### Single-precision encoding (ftype == 00)

```asm
FRINT32X <Sd>, <Sn>
```

#### Double-precision encoding (ftype == 01)

```asm
FRINT32X <Dd>, <Dn>
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_FRINTTS) then EndOfDecode(Decode_UNDEF); end;
if ftype IN {'1x'} then EndOfDecode(Decode_UNDEF); end;

let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let esize : integer{} = 32 << UInt(ftype[0]);
let intsize : integer{} = 32;
```

## Assembler Symbols

- **`<Sd>`**: Is the 32-bit name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<Sn>`**: Is the 32-bit name of the SIMD&FP source register, encoded in the "Rn" field.
- **`<Dd>`**: Is the 64-bit name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<Dn>`**: Is the 64-bit name of the SIMD&FP source register, encoded in the "Rn" field.

## Operation

```asl
AArch64_CheckFPEnabled();

let operand : bits(esize) = V{}(n);
let rounding : FPRounding = FPRoundingMode(FPCR());
var result : bits(128) = if IsMerging(FPCR()) then V{128}(d) else Zeros{128};

result[0+:esize] = FPRoundIntN{esize}(operand, FPCR(), rounding, intsize);

V{128}(d) = result;
```
