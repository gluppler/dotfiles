# INS (element) — Insert vector element from another vector element

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/ins_advsimd_elt.html)

This instruction copies the vector element of the source SIMD&FP register to the specified vector element of the destination SIMD&FP register.

This instruction can insert data into individual elements within a SIMD&FP register without clearing the remaining bits to zero.

Depending on the settings in the CPACR_EL1, CPTR_EL2, and CPTR_EL3 registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

This instruction is used by the alias [MOV (element)](mov_ins_advsimd_elt.md).

### Advanced SIMD class (FEAT_AdvSIMD)

| 31 | 30 | 29 | 28 | 27..25 | 24..23 | 22..21 | 20..16 | 15 | 14..11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 (Q) | 1 (op) | 0 | 111 | 00 | 00 | imm5 | 0 | imm4 | 1 | Rn | Rd |

#### Encoding

```asm
INS <Vd>.<Ts>[<index1>], <Vn>.<Ts>[<index2>]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
if imm5 == 'x0000' then EndOfDecode(Decode_UNDEF); end;
let size : integer{} = LowestSetBitNZ(imm5[3:0]);

let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let dst_index : integer = UInt(imm5[4:size+1]);
let src_index : integer = UInt(imm4[3:size]);
let idxdsize : integer{} = 64 << UInt(imm4[3]);
// imm4[size-1:0] is IGNORED
let esize : integer{} = 8 << size;
```

## Assembler Symbols

- **`<Vd>`**: Is the name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<Ts>`**: Is an element size specifier, encoded in "imm5":

  | imm5 | \<Ts\> |
  | --- | --- |
  | x0000 | RESERVED |
  | xxxx1 | B |
  | xxx10 | H |
  | xx100 | S |
  | x1000 | D |
- **`<index1>`**: Is the destination element index encoded in "imm5":

  | imm5 | \<index1\> |
  | --- | --- |
  | x0000 | RESERVED |
  | xxxx1 | UInt(imm5[4:1]) |
  | xxx10 | UInt(imm5[4:2]) |
  | xx100 | UInt(imm5[4:3]) |
  | x1000 | UInt(imm5[4]) |
- **`<Vn>`**: Is the name of the SIMD&FP source register, encoded in the "Rn" field.
- **`<index2>`**: Is the source element index encoded in "(imm5 :: imm4)":

  | imm5 | \<index2\> |
  | --- | --- |
  | x0000 | RESERVED |
  | xxxx1 | UInt(imm4) |
  | xxx10 | UInt(imm4[3:1]) |
  | xx100 | UInt(imm4[3:2]) |
  | x1000 | UInt(imm4[3]) |

  Unspecified bits in "imm4" are ignored but should be set to zero by an assembler.

## Operation

```asl
AArch64_CheckFPAdvSIMDEnabled();
let operand : bits(idxdsize) = V{idxdsize}(n);
var result : bits(128) = V{128}(d);

result[dst_index*:esize] = operand[src_index*:esize];
V{128}(d) = result;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
