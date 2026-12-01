# FCVTAU (scalar SIMD&FP) — Floating-point convert to unsigned integer, rounding to nearest with ties to away (scalar SIMD&FP)

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/fcvtau_sisd.html)

This instruction converts the floating-point value in the SIMD&FP source register to a 32-bit or 64-bit unsigned integer using the Round to Nearest with Ties to Away rounding mode, and writes the result to the SIMD&FP destination register.

This instruction can generate a floating-point exception. Depending on the settings in FPCR, the exception results in either a flag being set in FPSR or a synchronous exception being generated. For more information, see *Floating-point exceptions and exception traps*.

Depending on the settings in the CPACR_EL1, CPTR_EL2, and CPTR_EL3 registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

### Floating-point class (FEAT_FPRCVT)

| 31 | 30 | 29 | 28..24 | 23..22 | 21 | 20..19 | 18..16 | 15..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 0 | 0 (S) | 11110 | ftype | 1 | 11 (rmode) | 011 (opcode) | 000000 | Rn | Rd |

#### Half-precision to 32-bit encoding (sf == 0 && ftype == 11)

```asm
FCVTAU <Sd>, <Hn>
```

#### Half-precision to 64-bit encoding (sf == 1 && ftype == 11)

```asm
FCVTAU <Dd>, <Hn>
```

#### Single-precision to 64-bit encoding (sf == 1 && ftype == 00)

```asm
FCVTAU <Dd>, <Sn>
```

#### Double-precision to 32-bit encoding (sf == 0 && ftype == 01)

```asm
FCVTAU <Sd>, <Dn>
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
```

## Assembler Symbols

- **`<Sd>`**: Is the 32-bit name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<Hn>`**: Is the 16-bit name of the SIMD&FP source register, encoded in the "Rn" field.
- **`<Dd>`**: Is the 64-bit name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<Sn>`**: Is the 32-bit name of the SIMD&FP source register, encoded in the "Rn" field.
- **`<Dn>`**: Is the 64-bit name of the SIMD&FP source register, encoded in the "Rn" field.

## Operation

```asl
AArch64_CheckFPEnabled();

var fltval : bits(fltsize);
var intval : bits(intsize);
let merge : boolean = IsMerging(FPCR());
var result : bits(128) = if merge then V{128}(d) else Zeros{128};

fltval = V{fltsize}(n);
intval = FPToFixed{intsize, fltsize}(fltval, 0, TRUE, FPCR(), FPRounding_TIEAWAY);
result[0+:intsize] = intval;

V{128}(d) = result;
```
