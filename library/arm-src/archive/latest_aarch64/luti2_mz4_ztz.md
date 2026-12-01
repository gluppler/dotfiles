# LUTI2 (four registers) — Lookup table read with 2-bit indexes (four registers)

[Archive index](../README.md) · [SME instructions](mortlachindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/luti2_mz4_ztz.html)

This instruction copies 8-bit, 16-bit or 32-bit elements from ZT0 to four destination vectors using packed 2-bit indices from a segment of the source vector register. A segment corresponds to a portion of the source vector that is consumed in order to fill the destination vector. The segment is selected by the vector segment index modulo the total number of segments.

This instruction is unpredicated.

It has encodings from 2 classes: Consecutive and Strided

### Consecutive class (FEAT_SME2)

| 31 | 30..29 | 28..25 | 24..23 | 22 | 21..19 | 18 | 17..16 | 15..14 | 13..12 | 11..10 | 9..5 | 4..2 | 1..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 01 | 0 | 001 | 1 | i2 | 10 | size | 00 (opc2) | Zn | Zd | 00 |

#### Encoding

```asm
LUTI2 { <Zd1>.<T>-<Zd4>.<T> }, ZT0, <Zn>[<index>]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
if size == '11' then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << UInt(size);
let isize : integer{} = 2;
let n : integer = UInt(Zn);
let dstride : integer = 1;
let d : integer = UInt(Zd::'00');
let imm : integer = UInt(i2);
let nreg : integer{} = 4;
```

### Strided class (FEAT_SME2p1)

| 31 | 30..29 | 28..25 | 24..19 | 18 | 17..16 | 15..14 | 13..12 | 11..10 | 9..5 | 4 | 3..2 | 1..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 010011 | 1 | i2 | 10 | size | 00 (opc2) | Zn | D | 00 | Zd |

#### Encoding

```asm
LUTI2 { <Zd1>.<T>, <Zd2>.<T>, <Zd3>.<T>, <Zd4>.<T> }, ZT0, <Zn>[<index>]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2p1) then EndOfDecode(Decode_UNDEF); end;
if size == '10' || size == '11' then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8 << UInt(size);
let isize : integer{} = 2;
let n : integer = UInt(Zn);
let dstride : integer = 4;
let d : integer = UInt(D::'00'::Zd);
let imm : integer = UInt(i2);
let nreg : integer{} = 4;
```

## Assembler Symbols

- **`<Zd1>`**: For the "Consecutive" variant: is the name of the first scalable vector register of the destination multi-vector group, encoded as "Zd" times 4.
- **`<Zd1>`**: For the "Strided" variant: is the name of the first scalable vector register Z0-Z3 or Z16-Z19 of the destination multi-vector group, encoded as "D:'00':Zd".
- **`<T>`**: For the "Consecutive" variant: is the size specifier, encoded in "size":

  | size | \<T\> |
  | --- | --- |
  | 00 | B |
  | 01 | H |
  | 10 | S |
  | 11 | RESERVED |
- **`<T>`**: For the "Strided" variant: is the size specifier, encoded in "size[0]":

  | size[0] | \<T\> |
  | --- | --- |
  | 0 | B |
  | 1 | H |
- **`<Zd4>`**: For the "Consecutive" variant: is the name of the fourth scalable vector register of the destination multi-vector group, encoded as "Zd" times 4 plus 3.
- **`<Zd4>`**: For the "Strided" variant: is the name of the fourth scalable vector register Z12-Z15 or Z28-Z31 of the destination multi-vector group, encoded as "D:'11':Zd".
- **`<Zn>`**: Is the name of the source scalable vector register, encoded in the "Zn" field.
- **`<index>`**: Is the vector segment index, in the range 0 to 3, encoded in the "i2" field.
- **`<Zd2>`**: Is the name of the second scalable vector register Z4-Z7 or Z20-Z23 of the destination multi-vector group, encoded as "D:'01':Zd".
- **`<Zd3>`**: Is the name of the third scalable vector register Z8-Z11 or Z24-Z27 of the destination multi-vector group, encoded as "D:'10':Zd".

## Operation

```asl
CheckStreamingSVEEnabled();
CheckSMEZT0Enabled();
let VL : integer{} = CurrentVL();
let elements : integer = VL DIV esize;
let segments : integer = (esize DIV (isize * nreg)) as integer{1, 2, 4, 8, 16};
let segment : integer = imm MOD segments;
let indexes : bits(VL) = Z{VL}(n);
var dst : integer = d;
let table : bits(512) = ZT0{}();

for r = 0 to nreg-1 do
    let base : integer = (segment * nreg + r) * elements;
    var result : bits(VL);
    for e = 0 to elements-1 do
        let index : integer = UInt(indexes[(base+e)*:isize]);
        result[e*:esize] = table[index*:32][esize-1:0];
    end;
    Z{VL}(dst) = result;
    dst = dst + dstride;
end;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
