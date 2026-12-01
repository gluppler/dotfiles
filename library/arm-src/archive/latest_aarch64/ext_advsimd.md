# EXT — Extract vector from pair of vectors

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/ext_advsimd.html)

This instruction extracts the lowest vector elements from the second source SIMD&FP register and the highest vector elements from the first source SIMD&FP register, concatenates the results into a vector, and writes the vector to the destination SIMD&FP register vector. The index value specifies the lowest vector element to extract from the first source register, and consecutive elements are extracted from the first, then second, source registers until the destination vector is filled.

The following figure shows an example of the operation of EXT doubleword operation for Q = 0 and imm4\<2:0\> = 3. 


![EXT doubleword operation for Q = 0 and imm4\<2:0\> = 3](A64.ext_doubleword_operation_for_imm3.svg)

Depending on the settings in the CPACR_EL1, CPTR_EL2, and CPTR_EL3 registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

### Advanced SIMD class (FEAT_AdvSIMD)

| 31 | 30 | 29..28 | 27..25 | 24 | 23..22 | 21 | 20..16 | 15 | 14..11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | Q | 10 | 111 | 0 | 00 (op2) | 0 | Rm | 0 | imm4 | 0 | Rn | Rd |

#### Encoding

```asm
EXT <Vd>.<T>, <Vn>.<T>, <Vm>.<T>, #<index>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
if Q == '0' && imm4[3] == '1' then EndOfDecode(Decode_UNDEF); end;

let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let m : integer{} = UInt(Rm);

let datasize : integer{} = 64 << UInt(Q);
let position : integer{} = 8 * UInt(imm4);
```

## Assembler Symbols

- **`<Vd>`**: Is the name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<T>`**: Is an arrangement specifier, encoded in "Q":

  | Q | \<T\> |
  | --- | --- |
  | 0 | 8B |
  | 1 | 16B |
- **`<Vn>`**: Is the name of the first SIMD&FP source register, encoded in the "Rn" field.
- **`<Vm>`**: Is the name of the second SIMD&FP source register, encoded in the "Rm" field.
- **`<index>`**: Is the lowest numbered byte element to be extracted, encoded in "(Q :: imm4)":

  | Q | imm4[3] | \<index\> |
  | --- | --- | --- |
  | 0 | 0 | UInt(imm4[2:0]) |
  | 0 | 1 | RESERVED |
  | 1 | x | UInt(imm4) |

## Operation

```asl
AArch64_CheckFPAdvSIMDEnabled();
let hi : bits(datasize) = V{datasize}(m);
let lo : bits(datasize) = V{datasize}(n);
let concat : bits(datasize*2) = hi :: lo;

V{datasize}(d) = concat[(position+datasize)-1:position];
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
