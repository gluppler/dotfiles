# INS (general) — Insert vector element from general-purpose register

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/ins_advsimd_gen.html)

This instruction copies the contents of the source general-purpose register to the specified vector element in the destination SIMD&FP register.

This instruction can insert data into individual elements within a SIMD&FP register without clearing the remaining bits to zero.

Depending on the settings in the CPACR_EL1, CPTR_EL2, and CPTR_EL3 registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

This instruction is used by the alias [MOV (from general)](mov_ins_advsimd_gen.md).

### Advanced SIMD class (FEAT_AdvSIMD)

| 31 | 30 | 29 | 28 | 27..25 | 24..23 | 22..21 | 20..16 | 15 | 14..11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 (Q) | 0 (op) | 0 | 111 | 00 | 00 | imm5 | 0 | 0011 (imm4) | 1 | Rn | Rd |

#### Encoding

```asm
INS <Vd>.<Ts>[<index>], <R><n>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
if imm5 == 'x0000' then EndOfDecode(Decode_UNDEF); end;
let size : integer{} = LowestSetBitNZ(imm5[3:0]);

let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let index : integer = UInt(imm5[4:size+1]);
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
- **`<index>`**: Is the element index encoded in "imm5":

  | imm5 | \<index\> |
  | --- | --- |
  | x0000 | RESERVED |
  | xxxx1 | UInt(imm5[4:1]) |
  | xxx10 | UInt(imm5[4:2]) |
  | xx100 | UInt(imm5[4:3]) |
  | x1000 | UInt(imm5[4]) |
- **`<R>`**: Is the width specifier for the general-purpose source register, encoded in "imm5":

  | imm5 | \<R\> |
  | --- | --- |
  | x0000 | RESERVED |
  | xxxx1 | W |
  | xxx10 | W |
  | xx100 | W |
  | x1000 | X |
- **`<n>`**: Is the number [0-30] of the general-purpose source register or ZR (31), encoded in the "Rn" field.

## Operation

```asl
AArch64_CheckFPAdvSIMDEnabled();
let element : bits(esize) = X{esize}(n);
var result : bits(128) = V{128}(d);

result[index*:esize] = element;
V{128}(d) = result;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
