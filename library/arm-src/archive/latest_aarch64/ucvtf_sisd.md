# UCVTF (scalar SIMD&FP) — Unsigned integer convert to floating-point (scalar SIMD&FP)

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/ucvtf_sisd.html)

This instruction converts the unsigned integer value in the SIMD&FP source register to a floating-point value using the rounding mode that is specified by the FPCR, and writes the result to the SIMD&FP destination register.

This instruction can generate a floating-point exception. Depending on the settings in FPCR, the exception results in either a flag being set in FPSR or a synchronous exception being generated. For more information, see *Floating-point exceptions and exception traps*.

Depending on the settings in the CPACR_EL1, CPTR_EL2, and CPTR_EL3 registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

### Integer class (FEAT_FPRCVT)

| 31 | 30 | 29 | 28..24 | 23..22 | 21 | 20..19 | 18..16 | 15..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 0 | 0 (S) | 11110 | ftype | 1 | 11 (rmode) | 101 (opcode) | 000000 | Rn | Rd |

#### 32-bit to half-precision encoding (sf == 0 && ftype == 11)

```asm
UCVTF <Hd>, <Sn>
```

#### 32-bit to double-precision encoding (sf == 0 && ftype == 01)

```asm
UCVTF <Dd>, <Sn>
```

#### 64-bit to half-precision encoding (sf == 1 && ftype == 11)

```asm
UCVTF <Hd>, <Dn>
```

#### 64-bit to single-precision encoding (sf == 1 && ftype == 00)

```asm
UCVTF <Sd>, <Dn>
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_FPRCVT) then EndOfDecode(Decode_UNDEF); end;
if ftype == '10' then EndOfDecode(Decode_UNDEF); end;
if (sf == '0' && ftype == '00') || (sf == '1' && ftype == '01') then EndOfDecode(Decode_UNDEF); end;

let d : integer = UInt(Rd);
let n : integer = UInt(Rn);

let intsize : integer{} = 32 << UInt(sf);
let fltsize : integer{} = 8 << UInt(ftype XOR '10');
let rounding : FPRounding = FPRoundingMode(FPCR());
```

## Assembler Symbols

- **`<Hd>`**: Is the 16-bit name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<Sn>`**: Is the 32-bit name of the SIMD&FP source register, encoded in the "Rn" field.
- **`<Dd>`**: Is the 64-bit name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<Dn>`**: Is the 64-bit name of the SIMD&FP source register, encoded in the "Rn" field.
- **`<Sd>`**: Is the 32-bit name of the SIMD&FP destination register, encoded in the "Rd" field.

## Operation

```asl
AArch64_CheckFPEnabled();

var fltval : bits(fltsize);
var intval : bits(intsize);
let merge : boolean = IsMerging(FPCR());
var result : bits(128) = if merge then V{128}(d) else Zeros{128};

intval = V{intsize}(n);
fltval = FixedToFP{fltsize, intsize}(intval, 0, TRUE, FPCR(), rounding);
result[0+:fltsize] = fltval;

V{128}(d) = result;
```
