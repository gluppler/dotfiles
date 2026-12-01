# SHLL, SHLL2 — Shift left long (by element size)

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/shll_advsimd.html)

This instruction reads each vector element in the lower or upper half of the source SIMD&FP register, left shifts each result by the element size, writes the final result to a vector, and writes the vector to the destination SIMD&FP register. The destination vector elements are twice as long as the source vector elements.

The `SHLL` instruction extracts vector elements from the lower half of the source register. The `SHLL2` instruction extracts vector elements from the upper half of the source register.

Depending on the settings in the CPACR_EL1, CPTR_EL2, and CPTR_EL3 registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

### Vector class (FEAT_AdvSIMD)

| 31 | 30 | 29 | 28 | 27..25 | 24 | 23..22 | 21..17 | 16..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | Q | 1 (U) | 0 | 111 | 0 | size | 10000 | 10011 (opcode) | 10 | Rn | Rd |

#### Encoding

```asm
SHLL{2} <Vd>.<Ta>, <Vn>.<Tb>, #<shift>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);

if size == '11' then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << UInt(size);
let datasize : integer{} = 64;
let part : integer = UInt(Q);
let elements : integer = datasize DIV esize;

let shift : integer = esize;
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
- **`<Vn>`**: Is the name of the SIMD&FP source register, encoded in the "Rn" field.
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
- **`<shift>`**: Is the left shift amount, which must be equal to the source element width in bits, encoded in "size":

  | size | \<shift\> |
  | --- | --- |
  | 00 | 8 |
  | 01 | 16 |
  | 10 | 32 |
  | 11 | RESERVED |

## Operation

```asl
AArch64_CheckFPAdvSIMDEnabled();
let operand : bits(datasize) = Vpart{}(n, part);
var result : bits(2*datasize);
var element : integer;

for e = 0 to elements-1 do
    element = SInt(operand[e*:esize]) << shift;
    result[e*:(2*esize)] = element[2*esize-1:0];
end;

V{2*datasize}(d) = result;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
