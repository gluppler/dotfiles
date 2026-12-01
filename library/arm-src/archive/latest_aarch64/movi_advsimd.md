# MOVI — Move immediate (vector)

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/movi_advsimd.html)

This instruction places an immediate constant into every vector element of the destination SIMD&FP register.

Depending on the settings in the CPACR_EL1, CPTR_EL2, and CPTR_EL3 registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

### Advanced SIMD class (FEAT_AdvSIMD)

| 31 | 30 | 29 | 28..19 | 18 | 17 | 16 | 15..12 | 11 | 10 | 9 | 8 | 7 | 6 | 5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | Q | op | 0111100000 | a | b | c | cmode | 0 (o2) | 1 | d | e | f | g | h | Rd |

#### 8-bit encoding (op == 0 && cmode == 1110)

```asm
MOVI <Vd>.<T>, #<imm8>{, LSL #0}
```

#### 16-bit shifted immediate encoding (op == 0 && cmode == 10x0)

```asm
MOVI <Vd>.<T>, #<imm8>{, LSL #<amount>}
```

#### 32-bit shifted immediate encoding (op == 0 && cmode == 0xx0)

```asm
MOVI <Vd>.<T>, #<imm8>{, LSL #<amount>}
```

#### 32-bit shifting ones encoding (op == 0 && cmode == 110x)

```asm
MOVI <Vd>.<T>, #<imm8>, MSL #<amount>
```

#### 64-bit scalar encoding (Q == 0 && op == 1 && cmode == 1110)

```asm
MOVI <Dd>, #<imm>
```

#### 64-bit vector encoding (Q == 1 && op == 1 && cmode == 1110)

```asm
MOVI <Vd>.2D, #<imm>
```

#### Decode (all encodings)

```asl
if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
let rd : integer = UInt(Rd);
let datasize : integer{} = 64 << UInt(Q);
let imm64 : bits(64) = AdvSIMDExpandImm(op, cmode, a::b::c::d::e::f::g::h);
let imm : bits(datasize) = Replicate{}(imm64);
```

## Assembler Symbols

- **`<Vd>`**: Is the name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<T>`**: For the "8-bit" variant: is an arrangement specifier, encoded in "Q":

  | Q | \<T\> |
  | --- | --- |
  | 0 | 8B |
  | 1 | 16B |
- **`<T>`**: For the "16-bit shifted immediate" variant: is an arrangement specifier, encoded in "Q":

  | Q | \<T\> |
  | --- | --- |
  | 0 | 4H |
  | 1 | 8H |
- **`<T>`**: For the "32-bit shifted immediate" and "32-bit shifting ones" variants: is an arrangement specifier, encoded in "Q":

  | Q | \<T\> |
  | --- | --- |
  | 0 | 2S |
  | 1 | 4S |
- **`<imm8>`**: Is an 8-bit immediate encoded in "a:b:c:d:e:f:g:h".
- **`<amount>`**: For the "16-bit shifted immediate" variant: is the shift amount encoded in "cmode[1]":

  | cmode[1] | \<amount\> |
  | --- | --- |
  | 0 | 0 |
  | 1 | 8 |

  defaulting to 0 if LSL is omitted.
- **`<amount>`**: For the "32-bit shifted immediate" variant: is the shift amount encoded in "cmode[2:1]":

  | cmode[2:1] | \<amount\> |
  | --- | --- |
  | 00 | 0 |
  | 01 | 8 |
  | 10 | 16 |
  | 11 | 24 |

  defaulting to 0 if LSL is omitted.
- **`<amount>`**: For the "32-bit shifting ones" variant: is the shift amount encoded in "cmode[0]":

  | cmode[0] | \<amount\> |
  | --- | --- |
  | 0 | 8 |
  | 1 | 16 |
- **`<Dd>`**: Is the 64-bit name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<imm>`**: Is a 64-bit immediate 'aaaaaaaabbbbbbbbccccccccddddddddeeeeeeeeffffffffgggggggghhhhhhhh', encoded in "a:b:c:d:e:f:g:h".

## Operation

```asl
AArch64_CheckFPAdvSIMDEnabled();
V{datasize}(rd) = imm;
```
