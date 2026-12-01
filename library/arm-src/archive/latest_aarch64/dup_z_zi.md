# DUP (indexed) — Broadcast indexed element to vector (unpredicated)

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/dup_z_zi.html)

This instruction unconditionally broadcasts the indexed source vector element into each element of the destination vector. This instruction is unpredicated.

The immediate element index is in the range of 0 to 63 (bytes), 31 (halfwords), 15 (words), 7 (doublewords) or 3 (quadwords). Selecting an element beyond the accessible vector length causes the destination vector to be set to zero.

This instruction is used by the alias [MOV (SIMD&FP scalar, unpredicated)](mov_dup_z_zi.md).

### SVE class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..16 | 15..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 1 | imm2 | 1 | tsz | 001000 | Zn | Zd |

#### Encoding

```asm
DUP <Zd>.<T>, <Zn>.<T>[<imm>]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
if tsz == '00000' then EndOfDecode(Decode_UNDEF); end;
let lsb : integer{} = LowestSetBit(tsz);
let esize : integer{} = 8 << lsb;
let imm : bits(7) = imm2::tsz;
let index : integer = UInt(imm[6:(lsb+1)]);
let n : integer = UInt(Zn);
let d : integer = UInt(Zd);
```

## Assembler Symbols

- **`<Zd>`**: Is the name of the destination scalable vector register, encoded in the "Zd" field.
- **`<T>`**: Is the size specifier, encoded in "tsz":

  | tsz | \<T\> |
  | --- | --- |
  | 00000 | RESERVED |
  | xxxx1 | B |
  | xxx10 | H |
  | xx100 | S |
  | x1000 | D |
  | 10000 | Q |
- **`<Zn>`**: Is the name of the source scalable vector register, encoded in the "Zn" field.
- **`<imm>`**: Is the immediate index, in the range 0 to one less than the number of elements in 512 bits, encoded in "imm2:tsz".

### Alias Conditions

| Alias | Is preferred when |
| --- | --- |
| [MOV (SIMD&FP scalar, unpredicated)](mov_dup_z_zi.md) | `BitCount(imm2 :: tsz) == 1` |
| [MOV (SIMD&FP scalar, unpredicated)](mov_dup_z_zi.md) | `BitCount(imm2 :: tsz) > 1` |

## Operation

```asl
CheckSVEEnabled();
let VL : integer{} = CurrentVL();
let elements : integer = VL DIV esize;
let operand1 : bits(VL) = if index < elements then Z{VL}(n) else Zeros{VL};
var result : bits(VL);
var element : bits(esize);

if index >= elements then
    element = Zeros{esize};
else
    element = operand1[index*:esize];
end;
result = Replicate{VL}(element);

Z{VL}(d) = result;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
