# FADDP (scalar) — Floating-point add pair of elements (scalar)

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/faddp_advsimd_pair.html)

This instruction adds two floating-point vector elements in the source SIMD&FP register and writes the scalar result into the destination SIMD&FP register.

This instruction can generate a floating-point exception. Depending on the settings in FPCR, the exception results in either a flag being set in FPSR or a synchronous exception being generated. For more information, see *Floating-point exceptions and exception traps*.

Depending on the settings in the CPACR_EL1, CPTR_EL2, and CPTR_EL3 registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

It has encodings from 2 classes: Half-precision and Single-precision and double-precision

### Half-precision class (FEAT_AdvSIMD && FEAT_FP16)

| 31..30 | 29 | 28 | 27..25 | 24 | 23 | 22 | 21..17 | 16..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 | 0 (U) | 1 | 111 | 0 | 0 | 0 (sz) | 11000 | 01101 (opcode) | 10 | Rn | Rd |

#### Encoding

```asm
FADDP H<d>, <Vn>.2H
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_AdvSIMD) || !IsFeatureImplemented(FEAT_FP16) then
    EndOfDecode(Decode_UNDEF);
end;
if sz == '1' then EndOfDecode(Decode_UNDEF); end;

let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let esize : integer{} = 16;
let datasize : integer{} = 32;
```

### Single-precision and double-precision class (FEAT_AdvSIMD)

| 31..30 | 29 | 28 | 27..25 | 24 | 23 | 22 | 21..17 | 16..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 | 1 (U) | 1 | 111 | 0 | 0 | sz | 11000 | 01101 (opcode) | 10 | Rn | Rd |

#### Encoding

```asm
FADDP <V><d>, <Vn>.<T>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let esize : integer{} = 32 << UInt(sz);
let datasize : integer{} = esize * 2;
```

## Assembler Symbols

- **`<d>`**: Is the number of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<Vn>`**: Is the name of the SIMD&FP source register, encoded in the "Rn" field.
- **`<V>`**: Is the destination width specifier, encoded in "sz":

  | sz | \<V\> |
  | --- | --- |
  | 0 | S |
  | 1 | D |
- **`<T>`**: Is the source arrangement specifier, encoded in "sz":

  | sz | \<T\> |
  | --- | --- |
  | 0 | 2S |
  | 1 | 2D |

## Operation

```asl
AArch64_CheckFPAdvSIMDEnabled();
let operand :  bits(datasize) = V{}(n);
let element1 :  bits(esize) = operand[0*:esize];
let element2 : bits(esize) = operand[1*:esize];
V{esize}(d) = FPAdd{esize}(element1, element2, FPCR());
```
