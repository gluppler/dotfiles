# USHLLB — Unsigned shift left long by immediate (bottom)

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/ushllb_z_zi.html)

This instruction shifts left by immediate each even-numbered unsigned element of the source vector, and places the results in the overlapping double-width elements of the destination vector. The immediate shift amount is an unsigned value in the range 0 to number of bits per element minus 1. This instruction is unpredicated.

### SVE2 class (FEAT_SVE2 || FEAT_SME)

| 31..29 | 28..25 | 24 | 23 | 22 | 21 | 20..19 | 18..16 | 15..14 | 13..12 | 11 | 10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 010 | 0010 | 1 | 0 | tszh | 0 | tszl | imm3 | 10 | 10 | 1 (U) | 0 (T) | Zn | Zd |

#### Encoding

```asm
USHLLB <Zd>.<T>, <Zn>.<Tb>, #<const>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
let tsize : bits(3) = tszh::tszl;
if tsize == '000' then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << HighestSetBitNZ(tsize);
let n : integer = UInt(Zn);
let d : integer = UInt(Zd);
let shift : integer = UInt(tsize::imm3) - esize;
```

## Assembler Symbols

- **`<Zd>`**: Is the name of the destination scalable vector register, encoded in the "Zd" field.
- **`<T>`**: Is the size specifier, encoded in "(tszh :: tszl)":

  | tszh | tszl | \<T\> |
  | --- | --- | --- |
  | 0 | 00 | RESERVED |
  | 0 | 01 | H |
  | 0 | 1x | S |
  | 1 | xx | D |
- **`<Zn>`**: Is the name of the source scalable vector register, encoded in the "Zn" field.
- **`<Tb>`**: Is the size specifier, encoded in "(tszh :: tszl)":

  | tszh | tszl | \<Tb\> |
  | --- | --- | --- |
  | 0 | 00 | RESERVED |
  | 0 | 01 | B |
  | 0 | 1x | H |
  | 1 | xx | S |
- **`<const>`**: Is the immediate shift amount, in the range 0 to number of bits per element minus 1, encoded in "tszh:tszl:imm3".

## Operation

```asl
CheckSVEEnabled();
let VL : integer{} = CurrentVL();
let elements : integer = VL DIV (2 * esize);
let operand : bits(VL) = Z{}(n);
var result : bits(VL);

for e = 0 to elements-1 do
    let element : bits(esize) = operand[(2*e + 0)*:esize];
    let shifted_value : integer = UInt(element) << shift;
    result[e*:(2*esize)] = shifted_value[2*esize-1:0];
end;

Z{VL}(d) = result;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
