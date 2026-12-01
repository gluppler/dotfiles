# FCVTZU (scalar, fixed-point) — Floating-point convert to unsigned fixed-point, rounding toward zero (scalar)

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/fcvtzu_float_fix.html)

This instruction converts the floating-point value in the SIMD&FP source register to a 32-bit or 64-bit fixed-point unsigned integer using the Round towards Zero rounding mode, and writes the result to the general-purpose destination register.

This instruction can generate a floating-point exception. Depending on the settings in FPCR, the exception results in either a flag being set in FPSR or a synchronous exception being generated. For more information, see *Floating-point exceptions and exception traps*.

Depending on the settings in the CPACR_EL1, CPTR_EL2, and CPTR_EL3 registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

| 31 | 30 | 29 | 28..24 | 23..22 | 21 | 20..19 | 18..16 | 15..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sf | 0 | 0 (S) | 11110 | ftype | 0 | 11 (rmode) | 001 (opcode) | scale | Rn | Rd |

#### Half-precision to 32-bit encoding (FEAT_FP16) (sf == 0 && ftype == 11)

```asm
FCVTZU <Wd>, <Hn>, #<fbits>
```

#### Half-precision to 64-bit encoding (FEAT_FP16) (sf == 1 && ftype == 11)

```asm
FCVTZU <Xd>, <Hn>, #<fbits>
```

#### Single-precision to 32-bit encoding (FEAT_FP) (sf == 0 && ftype == 00)

```asm
FCVTZU <Wd>, <Sn>, #<fbits>
```

#### Single-precision to 64-bit encoding (FEAT_FP) (sf == 1 && ftype == 00)

```asm
FCVTZU <Xd>, <Sn>, #<fbits>
```

#### Double-precision to 32-bit encoding (FEAT_FP) (sf == 0 && ftype == 01)

```asm
FCVTZU <Wd>, <Dn>, #<fbits>
```

#### Double-precision to 64-bit encoding (FEAT_FP) (sf == 1 && ftype == 01)

```asm
FCVTZU <Xd>, <Dn>, #<fbits>
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_FP) then EndOfDecode(Decode_UNDEF); end;
if ftype == '10' then EndOfDecode(Decode_UNDEF); end;
if ftype == '11' && !IsFeatureImplemented(FEAT_FP16) then EndOfDecode(Decode_UNDEF); end;
if sf == '0' && scale[5] == '0' then EndOfDecode(Decode_UNDEF); end;

let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);

let intsize : integer{} = 32 << UInt(sf);
let decode_fltsize : integer{} = 8 << UInt(ftype XOR '10');

let fracbits : integer = 64 - UInt(scale);

let rounding : FPRounding = FPRounding_ZERO;
let unsigned : boolean = TRUE;
```

## Assembler Symbols

- **`<Wd>`**: Is the 32-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Hn>`**: Is the 16-bit name of the SIMD&FP source register, encoded in the "Rn" field.
- **`<fbits>`**: For the "Double-precision to 32-bit", "Half-precision to 32-bit", and "Single-precision to 32-bit" variants: is the number of bits after the binary point in the fixed-point destination, in the range 1 to 32, encoded as 64 minus "scale".
- **`<fbits>`**: For the "Double-precision to 64-bit", "Half-precision to 64-bit", and "Single-precision to 64-bit" variants: is the number of bits after the binary point in the fixed-point destination, in the range 1 to 64, encoded as 64 minus "scale".
- **`<Xd>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rd" field.
- **`<Sn>`**: Is the 32-bit name of the SIMD&FP source register, encoded in the "Rn" field.
- **`<Dn>`**: Is the 64-bit name of the SIMD&FP source register, encoded in the "Rn" field.

## Operation

```asl
AArch64_CheckFPEnabled();

let fltval : bits(decode_fltsize) = V{}(n);
X{intsize}(d) = FPToFixed{intsize, decode_fltsize}(fltval, fracbits, unsigned, FPCR(), rounding);
```

## Operational information

If FEAT_SME is implemented and the PE is in Streaming SVE mode, then any subsequent instruction that is dependent on the general-purpose register written by this instruction might be significantly delayed.
