# DUP (element) — Duplicate vector element to vector or scalar

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/dup_advsimd_elt.html)

This instruction duplicates the vector element at the specified element index in the source SIMD&FP register into a scalar or each element in a vector, and writes the result to the destination SIMD&FP register.

Depending on the settings in the CPACR_EL1, CPTR_EL2, and CPTR_EL3 registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

This instruction is used by the alias [MOV (scalar)](mov_dup_advsimd_elt.md).

It has encodings from 2 classes: Scalar and Vector

### Scalar class (FEAT_AdvSIMD)

| 31..30 | 29 | 28 | 27..25 | 24..23 | 22..21 | 20..16 | 15 | 14..11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 | 0 (op) | 1 | 111 | 00 | 00 | imm5 | 0 | 0000 (imm4) | 1 | Rn | Rd |

#### Encoding

```asm
DUP <V><d>, <Vn>.<T>[<index>]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
if imm5 == 'x0000' then EndOfDecode(Decode_UNDEF); end;
let size : integer{} = LowestSetBitNZ(imm5[3:0]);

let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let index : integer = UInt(imm5[4:size+1]);
let idxdsize : integer{} = 64 << UInt(imm5[4]);
let esize : integer{} = 8 << size;
let datasize : integer{} = esize;
let elements : integer = 1;
```

### Vector class (FEAT_AdvSIMD)

| 31 | 30 | 29 | 28 | 27..25 | 24..23 | 22..21 | 20..16 | 15 | 14..11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | Q | 0 (op) | 0 | 111 | 00 | 00 | imm5 | 0 | 0000 (imm4) | 1 | Rn | Rd |

#### Encoding

```asm
DUP <Vd>.<T>, <Vn>.<Ts>[<index>]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
if imm5 == 'x0000' then EndOfDecode(Decode_UNDEF); end;
if imm5 == 'x1000' && Q == '0' then EndOfDecode(Decode_UNDEF); end;
let size : integer{} = LowestSetBitNZ(imm5[3:0]);

let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let index : integer = UInt(imm5[4:size+1]);
let idxdsize : integer{} = 64 << UInt(imm5[4]);
let esize : integer{} = 8 << size;
let datasize : integer{} = 64 << UInt(Q);
let elements : integer = datasize DIV esize;
```

## Assembler Symbols

- **`<V>`**: Is the destination width specifier, encoded in "imm5":

  | imm5 | \<V\> |
  | --- | --- |
  | x0000 | RESERVED |
  | xxxx1 | B |
  | xxx10 | H |
  | xx100 | S |
  | x1000 | D |
- **`<d>`**: Is the number of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<Vn>`**: Is the name of the SIMD&FP source register, encoded in the "Rn" field.
- **`<T>`**: For the "Scalar" variant: is the element width specifier, encoded in "imm5":

  | imm5 | \<T\> |
  | --- | --- |
  | x0000 | RESERVED |
  | xxxx1 | B |
  | xxx10 | H |
  | xx100 | S |
  | x1000 | D |
- **`<T>`**: For the "Vector" variant: is an arrangement specifier, encoded in "(imm5 :: Q)":

  | imm5 | Q | \<T\> |
  | --- | --- | --- |
  | x0000 | x | RESERVED |
  | xxxx1 | 0 | 8B |
  | xxxx1 | 1 | 16B |
  | xxx10 | 0 | 4H |
  | xxx10 | 1 | 8H |
  | xx100 | 0 | 2S |
  | xx100 | 1 | 4S |
  | x1000 | 0 | RESERVED |
  | x1000 | 1 | 2D |
- **`<index>`**: Is the element index encoded in "imm5":

  | imm5 | \<index\> |
  | --- | --- |
  | x0000 | RESERVED |
  | xxxx1 | UInt(imm5[4:1]) |
  | xxx10 | UInt(imm5[4:2]) |
  | xx100 | UInt(imm5[4:3]) |
  | x1000 | UInt(imm5[4]) |
- **`<Vd>`**: Is the name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<Ts>`**: Is an element size specifier, encoded in "imm5":

  | imm5 | \<Ts\> |
  | --- | --- |
  | x0000 | RESERVED |
  | xxxx1 | B |
  | xxx10 | H |
  | xx100 | S |
  | x1000 | D |

## Operation

```asl
AArch64_CheckFPAdvSIMDEnabled();
let operand : bits(idxdsize) = V{idxdsize}(n);
var result : bits(datasize);
let element : bits(esize) = operand[index*:esize];

for e = 0 to elements-1 do
    result[e*:esize] = element;
end;
V{datasize}(d) = result;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
