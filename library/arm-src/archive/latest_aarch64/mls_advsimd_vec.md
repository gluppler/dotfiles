# MLS (vector) — Multiply-subtract from accumulator (vector)

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/mls_advsimd_vec.html)

This instruction multiplies corresponding elements in the vectors of the two source SIMD&FP registers, and subtracts the results from the vector elements of the destination SIMD&FP register.

Depending on the settings in the CPACR_EL1, CPTR_EL2, and CPTR_EL3 registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

### Three registers of the same type class (FEAT_AdvSIMD)

| 31 | 30 | 29 | 28 | 27..25 | 24 | 23..22 | 21 | 20..16 | 15..11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | Q | 1 (U) | 0 | 111 | 0 | size | 1 | Rm | 10010 (opcode) | 1 | Rn | Rd |

#### Encoding

```asm
MLS <Vd>.<T>, <Vn>.<T>, <Vm>.<T>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let m : integer{} = UInt(Rm);
if size == '11' then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << UInt(size);
let datasize : integer{} = 64 << UInt(Q);
let elements : integer = datasize DIV esize;
```

## Assembler Symbols

- **`<Vd>`**: Is the name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<T>`**: Is an arrangement specifier, encoded in "(size :: Q)":

  | size | Q | \<T\> |
  | --- | --- | --- |
  | 00 | 0 | 8B |
  | 00 | 1 | 16B |
  | 01 | 0 | 4H |
  | 01 | 1 | 8H |
  | 10 | 0 | 2S |
  | 10 | 1 | 4S |
  | 11 | x | RESERVED |
- **`<Vn>`**: Is the name of the first SIMD&FP source register, encoded in the "Rn" field.
- **`<Vm>`**: Is the name of the second SIMD&FP source register, encoded in the "Rm" field.

## Operation

```asl
AArch64_CheckFPAdvSIMDEnabled();
let operand1 : bits(datasize) = V{}(n);
let operand2 : bits(datasize) = V{}(m);
let operand3 : bits(datasize) = V{}(d);
var result : bits(datasize);
var element1 : bits(esize);
var element2 : bits(esize);
var product : bits(esize);

for e = 0 to elements-1 do
    element1 = operand1[e*:esize];
    element2 = operand2[e*:esize];
    product = (UInt(element1) * UInt(element2))[esize-1:0];
    result[e*:esize] = operand3[e*:esize] - product;
end;

V{datasize}(d) = result;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
