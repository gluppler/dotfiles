# DUPQ — Broadcast indexed element within each quadword vector segment (unpredicated)

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/dupq_z_zi.html)

This instruction unconditionally broadcasts the indexed element within each 128-bit source vector segment to all elements of the corresponding destination vector segment. This instruction is unpredicated.

The immediate element index is in the range of 0 to 15 (bytes), 7 (halfwords), 3 (words) or 1 (doublewords).

### SVE2 class (FEAT_SVE2p1 || FEAT_SME2p1)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20 | 19..16 | 15..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 1 | 00 | 1 | i1 | tsz | 001001 | Zn | Zd |

#### Encoding

```asm
DUPQ <Zd>.<T>, <Zn>.<T>[<imm>]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE2p1) && !IsFeatureImplemented(FEAT_SME2p1) then
    EndOfDecode(Decode_UNDEF);
end;
if tsz == '0000' then EndOfDecode(Decode_UNDEF); end;
let lsb : integer{} = LowestSetBit(tsz);
let esize : integer{} = 8 << lsb;
let imm : bits(5) = i1::tsz;
let index : integer = UInt(imm[4:(lsb+1)]);
let n : integer = UInt(Zn);
let d : integer = UInt(Zd);
```

## Assembler Symbols

- **`<Zd>`**: Is the name of the destination scalable vector register, encoded in the "Zd" field.
- **`<T>`**: Is the size specifier, encoded in "tsz":

  | tsz | \<T\> |
  | --- | --- |
  | 0000 | RESERVED |
  | xxx1 | B |
  | xx10 | H |
  | x100 | S |
  | 1000 | D |
- **`<Zn>`**: Is the name of the source scalable vector register, encoded in the "Zn" field.
- **`<imm>`**: Is the immediate index, in the range 0 to one less than the number of elements in 128 bits, encoded in "i1:tsz".

## Operation

```asl
CheckSVEEnabled();
let VL : integer{} = CurrentVL();
let segments : integer = VL DIV 128;
let elements : integer = 128 DIV esize;
let operand : bits(VL) = Z{}(n);
var result : bits(VL);
var element : bits(esize);

for s = 0 to segments-1 do
    element = operand[(s * elements + index)*:esize];
    result[s*:128] = Replicate{128}(element);
end;

Z{VL}(d) = result;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
