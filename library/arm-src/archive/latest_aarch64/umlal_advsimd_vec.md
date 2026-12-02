# UMLAL, UMLAL2 (vector) — Unsigned multiply-add long (vector)

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/umlal_advsimd_vec.html)

This instruction multiplies the vector elements in the lower or upper half of the first source SIMD&FP register by the corresponding vector elements of the second source SIMD&FP register, and accumulates the results with the vector elements of the destination SIMD&FP register. The destination vector elements are twice as long as the elements that are multiplied.

The `UMLAL` instruction extracts vector elements from the lower half of the first source register. The `UMLAL2` instruction extracts vector elements from the upper half of the first source register.

Depending on the settings in the CPACR_EL1, CPTR_EL2, and CPTR_EL3 registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

### Three registers, not all the same type class (FEAT_AdvSIMD)

| 31 | 30 | 29 | 28 | 27..25 | 24 | 23..22 | 21 | 20..16 | 15..14 | 13 | 12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | Q | 1 (U) | 0 | 111 | 0 | size | 1 | Rm | 10 | 0 (o1) | 0 | 00 | Rn | Rd |

#### Encoding

```asm
UMLAL{2} <Vd>.<Ta>, <Vn>.<Tb>, <Vm>.<Tb>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
if size == '11' then EndOfDecode(Decode_UNDEF); end;
let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let m : integer{} = UInt(Rm);

let esize : integer{} = 8 << UInt(size);
let datasize : integer{} = 64;
let part : integer = UInt(Q);
let elements : integer = datasize DIV esize;
```

## Assembler Symbols

- **`2`**: Is the second and upper half specifier. If present, it causes the operation to be performed on the upper 64 bits of the registers holding the narrower elements, and is encoded in "Q":

  | Q | 2 |
  | --- | --- |
  | 0 | [absent] |
  | 1 | [present] |
- **`<Vd>`**: Is the name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<Ta>`**: Is an arrangement specifier, encoded in "size":

  | size | \<Ta\> |
  | --- | --- |
  | 00 | 8H |
  | 01 | 4S |
  | 10 | 2D |
  | 11 | RESERVED |
- **`<Vn>`**: Is the name of the first SIMD&FP source register, encoded in the "Rn" field.
- **`<Tb>`**: Is an arrangement specifier, encoded in "(size :: Q)":

  | size | Q | \<Tb\> |
  | --- | --- | --- |
  | 00 | 0 | 8B |
  | 00 | 1 | 16B |
  | 01 | 0 | 4H |
  | 01 | 1 | 8H |
  | 10 | 0 | 2S |
  | 10 | 1 | 4S |
  | 11 | x | RESERVED |
- **`<Vm>`**: Is the name of the second SIMD&FP source register, encoded in the "Rm" field.

## Operation

```asl
AArch64_CheckFPAdvSIMDEnabled();
let operand1 : bits(datasize) = Vpart{}(n, part);
let operand2 : bits(datasize) = Vpart{}(m, part);
let operand3 : bits(2*datasize) = V{}(d);
var result : bits(2*datasize);
var element1 : integer;
var element2 : integer;
var product : bits(2*esize);
var accum : bits(2*esize);

for e = 0 to elements-1 do
    element1 = UInt(operand1[e*:esize]);
    element2 = UInt(operand2[e*:esize]);
    product = (element1 * element2)[2*esize-1:0];
    accum = operand3[e*:(2*esize)] + product;
    result[e*:(2*esize)] = accum;
end;

V{2*datasize}(d) = result;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
