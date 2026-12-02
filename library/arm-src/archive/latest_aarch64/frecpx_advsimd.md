# FRECPX — Floating-point reciprocal exponent (scalar)

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/frecpx_advsimd.html)

This instruction finds an approximate reciprocal exponent for the source SIMD&FP register and writes the result to the destination SIMD&FP register.

This instruction can generate a floating-point exception. Depending on the settings in FPCR, the exception results in either a flag being set in FPSR or a synchronous exception being generated. For more information, see *Floating-point exceptions and exception traps*.

Depending on the settings in the CPACR_EL1, CPTR_EL2, and CPTR_EL3 registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

It has encodings from 2 classes: Half-precision and Single-precision and double-precision

### Half-precision class (FEAT_AdvSIMD && FEAT_FP16)

| 31..30 | 29 | 28 | 27..25 | 24 | 23 | 22..19 | 18..17 | 16..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 | 0 (U) | 1 | 111 | 0 | 1 (a) | 1111 | 00 | 11111 (opcode) | 10 | Rn | Rd |

#### Encoding

```asm
FRECPX <Hd>, <Hn>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_AdvSIMD) || !IsFeatureImplemented(FEAT_FP16) then
    EndOfDecode(Decode_UNDEF);
end;

let d : integer = UInt(Rd);
let n : integer = UInt(Rn);

let esize : integer{} = 16;
```

### Single-precision and double-precision class (FEAT_AdvSIMD)

| 31..30 | 29 | 28 | 27..25 | 24 | 23 | 22 | 21..17 | 16..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 | 0 (U) | 1 | 111 | 0 | 1 | sz | 10000 | 11111 (opcode) | 10 | Rn | Rd |

#### Encoding

```asm
FRECPX <V><d>, <V><n>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
let d : integer = UInt(Rd);
let n : integer = UInt(Rn);

let esize : integer{} = 32 << UInt(sz);
```

## Assembler Symbols

- **`<Hd>`**: Is the 16-bit name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<Hn>`**: Is the 16-bit name of the SIMD&FP source register, encoded in the "Rn" field.
- **`<V>`**: Is a width specifier, encoded in "sz":

  | sz | \<V\> |
  | --- | --- |
  | 0 | S |
  | 1 | D |
- **`<d>`**: Is the number of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<n>`**: Is the number of the SIMD&FP source register, encoded in the "Rn" field.

## Operation

```asl
AArch64_CheckFPEnabled();
let operand : bits(esize) = V{}(n);

let merge : boolean = IsMerging(FPCR());
var result : bits(128) = if merge then V{128}(d) else Zeros{128};

result[0+:esize] = FPRecpX{esize}(operand, FPCR());

V{128}(d) = result;
```
