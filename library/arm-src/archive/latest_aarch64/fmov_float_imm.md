# FMOV (scalar, immediate) — Floating-point move immediate (scalar)

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/fmov_float_imm.html)

This instruction copies a floating-point immediate constant into the SIMD&FP destination register.

Depending on the settings in the CPACR_EL1, CPTR_EL2, and CPTR_EL3 registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

| 31 | 30 | 29 | 28..24 | 23..22 | 21 | 20..13 | 12..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 (M) | 0 | 0 (S) | 11110 | ftype | 1 | imm8 | 100 | 00000 (imm5) | Rd |

#### Half-precision encoding (FEAT_FP16) (ftype == 11)

```asm
FMOV <Hd>, #<imm>
```

#### Single-precision encoding (FEAT_FP) (ftype == 00)

```asm
FMOV <Sd>, #<imm>
```

#### Double-precision encoding (FEAT_FP) (ftype == 01)

```asm
FMOV <Dd>, #<imm>
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_FP) then EndOfDecode(Decode_UNDEF); end;
if ftype == '10' then EndOfDecode(Decode_UNDEF); end;
if ftype == '11' && !IsFeatureImplemented(FEAT_FP16) then EndOfDecode(Decode_UNDEF); end;

let d : integer{} = UInt(Rd);

let datasize : integer{} = 8 << UInt(ftype XOR '10');
let imm : bits(datasize) = VFPExpandImm{}(imm8);
```

## Assembler Symbols

- **`<Hd>`**: Is the 16-bit name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<imm>`**: Is a signed floating-point constant with 3-bit exponent and normalized 4 bits of precision, encoded in the "imm8" field. For details of the range of constants available and the encoding of \<imm\>, see *Modified immediate constants in A64 floating-point instructions*.
- **`<Sd>`**: Is the 32-bit name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<Dd>`**: Is the 64-bit name of the SIMD&FP destination register, encoded in the "Rd" field.

## Operation

```asl
AArch64_CheckFPEnabled();

V{datasize}(d) = imm;
```
