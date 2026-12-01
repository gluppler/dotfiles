# FRINTX (scalar) — Floating-point round to integral exact, using current rounding mode (scalar)

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/frintx_float.html)

This instruction rounds a floating-point value in the SIMD&FP source register to an integral floating-point value of the same size using the rounding mode that is determined by the FPCR, and writes the result to the SIMD&FP destination register.

When the result value is not numerically equal to the input value, an Inexact exception is raised. A zero input gives a zero result with the same sign, an infinite input gives an infinite result with the same sign, and a NaN is propagated as for normal arithmetic.

This instruction can generate a floating-point exception. Depending on the settings in FPCR, the exception results in either a flag being set in FPSR or a synchronous exception being generated. For more information, see *Floating-point exceptions and exception traps*.

Depending on the settings in the CPACR_EL1, CPTR_EL2, and CPTR_EL3 registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

| 31 | 30 | 29 | 28..24 | 23..22 | 21..18 | 17..15 | 14..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 (M) | 0 | 0 (S) | 11110 | ftype | 1001 | 110 (rmode) | 10000 | Rn | Rd |

#### Half-precision encoding (FEAT_FP16) (ftype == 11)

```asm
FRINTX <Hd>, <Hn>
```

#### Single-precision encoding (FEAT_FP) (ftype == 00)

```asm
FRINTX <Sd>, <Sn>
```

#### Double-precision encoding (FEAT_FP) (ftype == 01)

```asm
FRINTX <Dd>, <Dn>
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_FP) then EndOfDecode(Decode_UNDEF); end;
if ftype == '10' then EndOfDecode(Decode_UNDEF); end;
if ftype == '11' && !IsFeatureImplemented(FEAT_FP16) then EndOfDecode(Decode_UNDEF); end;

let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);

let esize : integer{} = 8 << UInt(ftype XOR '10');
let exact : boolean = TRUE;
```

## Assembler Symbols

- **`<Hd>`**: Is the 16-bit name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<Hn>`**: Is the 16-bit name of the SIMD&FP source register, encoded in the "Rn" field.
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

result[0+:esize] = FPRoundInt{esize}(operand, FPCR(), rounding, exact);

V{128}(d) = result;
```
