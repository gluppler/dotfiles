# RSHRN, RSHRN2 — Rounding shift right narrow (immediate)

[Archive index](../README.md) · [SIMD&FP instructions](fpsimdindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/rshrn_advsimd.html)

This instruction reads each unsigned integer value from the vector in the source SIMD&FP register, right shifts each result by an immediate value, writes the final result to a vector, and writes the vector to the lower or upper half of the destination SIMD&FP register. The destination vector elements are half as long as the source vector elements. The results are rounded. For truncated results, see *SHRN*.

The `RSHRN` instruction writes the vector to the lower half of the destination register and clears the upper half. The `RSHRN2` instruction writes the vector to the upper half of the destination register without affecting the other bits of the register.

Depending on the settings in the CPACR_EL1, CPTR_EL2, and CPTR_EL3 registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

### Vector class (FEAT_AdvSIMD)

| 31 | 30 | 29 | 28 | 27..25 | 24..23 | 22..19 | 18..16 | 15..12 | 11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | Q | 0 (U) | 0 | 111 | 10 | != 0000 (immh) | immb | 1000 | 1 (op) | 1 | Rn | Rd |

#### Encoding

```asm
RSHRN{2} <Vd>.<Tb>, <Vn>.<Ta>, #<shift>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
if immh[3] == '1' then EndOfDecode(Decode_UNDEF); end;

let d : integer{} = UInt(Rd);
let n : integer{} = UInt(Rn);
let esize : integer{} = 8 << HighestSetBitNZ(immh[2:0]);
let datasize : integer{} = 64;
let part : integer = UInt(Q);
let elements : integer = datasize DIV esize;

let shift : integer = (2 * esize) - UInt(immh::immb);
let round : boolean = TRUE;
```

## Assembler Symbols

- **`2`**: Is the second and upper half specifier. If present, it causes the operation to be performed on the upper 64 bits of the registers holding the narrower elements, and is encoded in "Q":

  | Q | 2 |
  | --- | --- |
  | 0 | [absent] |
  | 1 | [present] |
- **`<Vd>`**: Is the name of the SIMD&FP destination register, encoded in the "Rd" field.
- **`<Tb>`**: Is an arrangement specifier, encoded in "(immh :: Q)":

  | immh | Q | \<Tb\> |
  | --- | --- | --- |
  | 0001 | 0 | 8B |
  | 0001 | 1 | 16B |
  | 001x | 0 | 4H |
  | 001x | 1 | 8H |
  | 01xx | 0 | 2S |
  | 01xx | 1 | 4S |
  | 1xxx | x | RESERVED |
- **`<Vn>`**: Is the name of the SIMD&FP source register, encoded in the "Rn" field.
- **`<Ta>`**: Is an arrangement specifier, encoded in "immh":

  | immh | \<Ta\> |
  | --- | --- |
  | 0001 | 8H |
  | 001x | 4S |
  | 01xx | 2D |
  | 1xxx | RESERVED |
- **`<shift>`**: Is the right shift amount, in the range 1 to the destination element width in bits, encoded in "(immh :: immb)":

  | immh | \<shift\> |
  | --- | --- |
  | 0001 | 16 - UInt(immh :: immb) |
  | 001x | 32 - UInt(immh :: immb) |
  | 01xx | 64 - UInt(immh :: immb) |
  | 1xxx | RESERVED |

## Operation

```asl
AArch64_CheckFPAdvSIMDEnabled();
let operand : bits(datasize*2) = V{}(n);
var result : bits(datasize);
var element : integer;

for e = 0 to elements-1 do
    element = RShr(UInt(operand[e*:(2*esize)]), shift, round);
    result[e*:esize] = element[esize-1:0];
end;

Vpart{datasize}(d, part) = result;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
