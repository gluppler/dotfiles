# LUTI6 (table, four registers, 8-bit) — Lookup table read with 6-bit indices (8-bit)

[Archive index](../README.md) · [SME instructions](mortlachindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/luti6_mz4_ztz.html)

This instruction copies indexed 8-bit elements from ZT0 to four destination vectors using packed 6-bit indices in the three source vectors. This instruction is unpredicated.

It has encodings from 2 classes: Consecutive and Strided

### Consecutive class (FEAT_SME2p3)

| 31 | 30..29 | 28..25 | 24..23 | 22 | 21..19 | 18..14 | 13..12 | 11..10 | 9..7 | 6 | 5 | 4..2 | 1..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 01 | 0 | 001 | 01000 | 00 (size) | 00 (opc) | Zn | 0 | 0 | Zd | 00 |

#### Encoding

```asm
LUTI6 { <Zd1>.B-<Zd4>.B }, ZT0, { <Zn1>-<Zn3> }
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2p3) then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8;
let isize : integer{} = 6;
let n : integer = UInt('00'::Zn);
let dstride : integer = 1;
let d : integer = UInt(Zd::'00');
```

### Strided class (FEAT_SME2p3)

| 31 | 30..29 | 28..25 | 24..19 | 18..16 | 15..14 | 13..12 | 11..10 | 9..7 | 6 | 5 | 4 | 3..2 | 1..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 010011 | 010 | 00 | 00 (size) | 00 (opc) | Zn | 0 | 0 | D | 00 | Zd |

#### Encoding

```asm
LUTI6 { <Zd1>.B, <Zd2>.B, <Zd3>.B, <Zd4>.B }, ZT0, { <Zn1>-<Zn3> }
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2p3) then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 8;
let isize : integer{} = 6;
let n : integer = UInt('00'::Zn);
let dstride : integer = 4;
let d : integer = UInt(D::'00'::Zd);
```

## Assembler Symbols

- **`<Zd1>`**: For the "Consecutive" variant: is the name of the first scalable vector register of the destination multi-vector group, encoded as "Zd" times 4.
- **`<Zd1>`**: For the "Strided" variant: is the name of the first scalable vector register Z0-Z3 or Z16-Z19 of the destination multi-vector group, encoded as "D:'00':Zd".
- **`<Zd4>`**: For the "Consecutive" variant: is the name of the fourth scalable vector register of the destination multi-vector group, encoded as "Zd" times 4 plus 3.
- **`<Zd4>`**: For the "Strided" variant: is the name of the fourth scalable vector register Z12-Z15 or Z28-Z31 of the destination multi-vector group, encoded as "D:'11':Zd".
- **`<Zn1>`**: Is the name of the first scalable vector register of the source multi-vector group Z0-Z7, encoded in the "Zn" field.
- **`<Zn3>`**: Is the name of the third scalable vector register of the source multi-vector group Z2-Z9, encoded as "Zn" plus 2.
- **`<Zd2>`**: Is the name of the second scalable vector register Z4-Z7 or Z20-Z23 of the destination multi-vector group, encoded as "D:'01':Zd".
- **`<Zd3>`**: Is the name of the third scalable vector register Z8-Z11 or Z24-Z27 of the destination multi-vector group, encoded as "D:'10':Zd".

## Operation

```asl
CheckStreamingSVEEnabled();
CheckSMEZT0Enabled();
let VL : integer{} = CurrentVL();
let elements : integer = VL DIV esize;
let indexes : bits(3 * VL) = Z{VL}(n+2) :: Z{VL}(n+1) :: Z{VL}(n);
var dst : integer = d;
let table : bits(512) = ZT0{}();
for r = 0 to 3 do
    let base : integer = r * elements;
    var result : bits(VL);
    for e = 0 to elements-1 do
        let index : integer = UInt(indexes[(base+e)*:isize]);
        result[e*:esize] = table[index*:esize];
    end;
    Z{VL}(dst) = result;
    dst = dst + dstride;
end;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
