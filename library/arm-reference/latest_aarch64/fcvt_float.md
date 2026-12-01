# FCVT — Floating-point convert precision (scalar)

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/fcvt_float.html)

This instruction converts the floating-point value in the SIMD&FP source register to the precision for the destination register data type using the rounding mode that is determined by the FPCR and writes the result to the SIMD&FP destination register.

Depending on the settings in the CPACR_EL1, CPTR_EL2, and CPTR_EL3 registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

### Floating-point class (FEAT_FP)

| 31 | 30 | 29 | 28..24 | 23..22 | 21..17 | 16..15 | 14..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 (M) | 0 | 0 (S) | 11110 | ftype | 10001 | opc | 10000 | Rn | Rd |

#### Half-precision to single-precision encoding (ftype == 11 && opc == 00)

```asm
FCVT <Sd>, <Hn>
```

#### Half-precision to double-precision encoding (ftype == 11 && opc == 01)

```asm
FCVT <Dd>, <Hn>
```

#### Single-precision to half-precision encoding (ftype == 00 && opc == 11)

```asm
FCVT <Hd>, <Sn>
```

#### Single-precision to double-precision encoding (ftype == 00 && opc == 01)

```asm
FCVT <Dd>, <Sn>
```

#### Double-precision to half-precision encoding (ftype == 01 && opc == 11)

```asm
FCVT <Hd>, <Dn>
```

#### Double-precision to single-precision encoding (ftype == 01 && opc == 00)

```asm
FCVT <Sd>, <Dn>
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_FP) then EndOfDecode(Decode_UNDEF); end;
if ftype == opc || ftype == '10' || opc == '10' then EndOfDecode(Decode_UNDEF); end;

let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let srcsize : integer{} = 8 << UInt(ftype XOR '10');
let dstsize : integer{} = 8 << UInt(opc XOR '10');
```

## Assembler Symbols

- **`<Sd>`**: Is the 32-bit name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<Hn>`**: Is the 16-bit name of the SIMD&FP source register, encoded in the "Rn" field.
- **`<Dd>`**: Is the 64-bit name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<Hd>`**: Is the 16-bit name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<Sn>`**: Is the 32-bit name of the SIMD&FP source register, encoded in the "Rn" field.
- **`<Dn>`**: Is the 64-bit name of the SIMD&FP source register, encoded in the "Rn" field.

## Operation

```asl
AArch64_CheckFPEnabled();

let operand : bits(srcsize) = V{}(n);
var result : bits(128) = if IsMerging(FPCR()) then V{128}(d) else Zeros{128};

result[0+:dstsize] = FPConvert{dstsize, srcsize}(operand, FPCR());

V{128}(d) = result;
```
