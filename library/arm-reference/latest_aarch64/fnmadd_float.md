# FNMADD — Floating-point negated fused multiply-add (scalar)

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/fnmadd_float.html)

This instruction multiplies the values of the first two SIMD&FP source registers, negates the product, subtracts the value of the third SIMD&FP source register, and writes the result to the destination SIMD&FP register.

This instruction can generate a floating-point exception. Depending on the settings in FPCR, the exception results in either a flag being set in FPSR or a synchronous exception being generated. For more information, see *Floating-point exceptions and exception traps*.

Depending on the settings in the CPACR_EL1, CPTR_EL2, and CPTR_EL3 registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

| 31 | 30 | 29 | 28..24 | 23..22 | 21 | 20..16 | 15 | 14..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 (M) | 0 | 0 (S) | 11111 | ftype | 1 (o1) | Rm | 0 (o0) | Ra | Rn | Rd |

#### Half-precision encoding (FEAT_FP16) (ftype == 11)

```asm
FNMADD <Hd>, <Hn>, <Hm>, <Ha>
```

#### Single-precision encoding (FEAT_FP) (ftype == 00)

```asm
FNMADD <Sd>, <Sn>, <Sm>, <Sa>
```

#### Double-precision encoding (FEAT_FP) (ftype == 01)

```asm
FNMADD <Dd>, <Dn>, <Dm>, <Da>
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_FP) then EndOfDecode(Decode_UNDEF); end;
if ftype == '10' then EndOfDecode(Decode_UNDEF); end;
if ftype == '11' && !IsFeatureImplemented(FEAT_FP16) then EndOfDecode(Decode_UNDEF); end;

let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let m : integer{} = UInt(Rm);
let a : integer{} = UInt(Ra);

let esize : integer{} = 8 << UInt(ftype XOR '10');
```

## Assembler Symbols

- **`<Hd>`**: Is the 16-bit name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<Hn>`**: Is the 16-bit name of the first SIMD&FP source register holding the multiplicand, encoded in the "Rn" field.
- **`<Hm>`**: Is the 16-bit name of the second SIMD&FP source register holding the multiplier, encoded in the "Rm" field.
- **`<Ha>`**: Is the 16-bit name of the third SIMD&FP source register holding the addend, encoded in the "Ra" field.
- **`<Sd>`**: Is the 32-bit name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<Sn>`**: Is the 32-bit name of the first SIMD&FP source register holding the multiplicand, encoded in the "Rn" field.
- **`<Sm>`**: Is the 32-bit name of the second SIMD&FP source register holding the multiplier, encoded in the "Rm" field.
- **`<Sa>`**: Is the 32-bit name of the third SIMD&FP source register holding the addend, encoded in the "Ra" field.
- **`<Dd>`**: Is the 64-bit name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<Dn>`**: Is the 64-bit name of the first SIMD&FP source register holding the multiplicand, encoded in the "Rn" field.
- **`<Dm>`**: Is the 64-bit name of the second SIMD&FP source register holding the multiplier, encoded in the "Rm" field.
- **`<Da>`**: Is the 64-bit name of the third SIMD&FP source register holding the addend, encoded in the "Ra" field.

## Operation

```asl
AArch64_CheckFPEnabled();

let addend : bits(esize)   = FPNeg{esize}(V{esize}(a), FPCR());
let operand1 : bits(esize) = FPNeg{esize}(V{esize}(n), FPCR());
let operand2 : bits(esize) = V{}(m);

var result : bits(128) = if IsMerging(FPCR()) then V{128}(a) else Zeros{128};

result[0+:esize] = FPMulAdd{esize}(addend, operand1, operand2, FPCR());
V{128}(d) = result;
```
