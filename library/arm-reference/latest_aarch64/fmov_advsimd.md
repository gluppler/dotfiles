# FMOV (vector, immediate) — Floating-point move immediate (vector)

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/fmov_advsimd.html)

This instruction copies an immediate floating-point constant into every element of the SIMD&FP destination register.

Depending on the settings in the CPACR_EL1, CPTR_EL2, and CPTR_EL3 registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

It has encodings from 2 classes: Half-precision and Single-precision and double-precision

### Half-precision class (FEAT_AdvSIMD && FEAT_FP16)

| 31 | 30 | 29 | 28 | 27..25 | 24..23 | 22..19 | 18 | 17 | 16 | 15..12 | 11 | 10 | 9 | 8 | 7 | 6 | 5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | Q | 0 (op) | 0 | 111 | 10 | 0000 | a | b | c | 1111 (cmode) | 1 (o2) | 1 | d | e | f | g | h | Rd |

#### Encoding

```asm
FMOV <Vd>.<T>, #<imm>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_AdvSIMD) || !IsFeatureImplemented(FEAT_FP16) then
    EndOfDecode(Decode_UNDEF);
end;

let rd : integer = UInt(Rd);

let datasize : integer{} = 64 << UInt(Q);
let imm8 : bits(8) = a::b::c::d::e::f::g::h;
let imm16 : bits(16) = imm8[7]::NOT(imm8[6])::Replicate{2}(imm8[6])::imm8[5:0]::Zeros{6};
let imm : bits(datasize) = Replicate{}(imm16);
```

### Single-precision and double-precision class (FEAT_AdvSIMD)

| 31 | 30 | 29 | 28..19 | 18 | 17 | 16 | 15..12 | 11 | 10 | 9 | 8 | 7 | 6 | 5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | Q | op | 0111100000 | a | b | c | 1111 (cmode) | 0 (o2) | 1 | d | e | f | g | h | Rd |

#### Single-precision encoding (op == 0)

```asm
FMOV <Vd>.<T>, #<imm>
```

#### Double-precision encoding (Q == 1 && op == 1)

```asm
FMOV <Vd>.2D, #<imm>
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
if cmode::op == '11111' then
    // FMOV Dn,#imm is in main FP instruction set
    if Q == '0' then EndOfDecode(Decode_UNDEF); end;
end;

let rd : integer = UInt(Rd);
let datasize : integer{} = 64 << UInt(Q);
let imm64 : bits(64) = AdvSIMDExpandImm(op, cmode, a::b::c::d::e::f::g::h);
let imm : bits(datasize) = Replicate{}(imm64);
```

## Assembler Symbols

- **`<Vd>`**: Is the name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<T>`**: For the "Half-precision" variant: is an arrangement specifier, encoded in "Q":

  | Q | \<T\> |
  | --- | --- |
  | 0 | 4H |
  | 1 | 8H |
- **`<T>`**: For the "Single-precision" variant: is an arrangement specifier, encoded in "Q":

  | Q | \<T\> |
  | --- | --- |
  | 0 | 2S |
  | 1 | 4S |
- **`<imm>`**: Is a signed floating-point constant with 3-bit exponent and normalized 4 bits of precision, encoded in "a:b:c:d:e:f:g:h". For details of the range of constants available and the encoding of \<imm\>, see *Modified immediate constants in A64 floating-point instructions*.

## Operation

```asl
AArch64_CheckFPAdvSIMDEnabled();
V{datasize}(rd) = imm;
```
