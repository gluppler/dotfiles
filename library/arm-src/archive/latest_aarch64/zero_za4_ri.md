# ZERO (quad-vector) — Zero ZA quad-vector groups

[Archive index](../README.md) · [SME instructions](mortlachindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/zero_za4_ri.html)

This instruction zeroes one, two, or four ZA quad-vector groups.

The quad-vector group within all of, each half of, or each quarter of the ZA array is selected by the sum of the vector select register and offset range, modulo all, half, or quarter the number of ZA array vectors.

The vector group symbol, VGx2 or VGx4, indicates that the ZA operand consists of two or four ZA quad-vector groups respectively.

It has encodings from 3 classes: One ZA quad-vector , Two ZA quad-vectors and Four ZA quad-vectors

### One ZA quad-vector class (FEAT_SME2p1)

| 31 | 30..29 | 28..25 | 24..18 | 17..15 | 14..13 | 12..3 | 2 | 1..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0000011 | 101 (opc) | Rv | 0000000000 | 0 | off2 |

#### Encoding

```asm
ZERO ZA.D[<Wv>, <offs1>:<offs4>]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2p1) then EndOfDecode(Decode_UNDEF); end;
let v : integer = UInt('010'::Rv);
let offset : integer = UInt(off2::'00');
let ngrp : integer = 1;
let nvec : integer = 4;
```

### Two ZA quad-vectors class (FEAT_SME2p1)

| 31 | 30..29 | 28..25 | 24..18 | 17..15 | 14..13 | 12..3 | 2..1 | 0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0000011 | 110 (opc) | Rv | 0000000000 | 00 | o1 |

#### Encoding

```asm
ZERO ZA.D[<Wv>, <offs1>:<offs4>, VGx2]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2p1) then EndOfDecode(Decode_UNDEF); end;
let v : integer = UInt('010'::Rv);
let offset : integer = UInt(o1::'00');
let ngrp : integer = 2;
let nvec : integer = 4;
```

### Four ZA quad-vectors class (FEAT_SME2p1)

| 31 | 30..29 | 28..25 | 24..18 | 17..15 | 14..13 | 12..3 | 2..1 | 0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0000011 | 111 (opc) | Rv | 0000000000 | 00 | o1 |

#### Encoding

```asm
ZERO ZA.D[<Wv>, <offs1>:<offs4>, VGx4]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2p1) then EndOfDecode(Decode_UNDEF); end;
let v : integer = UInt('010'::Rv);
let offset : integer = UInt(o1::'00');
let ngrp : integer = 4;
let nvec : integer = 4;
```

## Assembler Symbols

- **`<Wv>`**: Is the 32-bit name of the vector select register W8-W11, encoded as "Rv" plus 8.
- **`<offs1>`**: For the "One ZA quad-vector" variant: is the first vector select offset, encoded as "off2" field times 4.
- **`<offs1>`**: For the "Four ZA quad-vectors" and "Two ZA quad-vectors" variants: is the first vector select offset, encoded as "o1" field times 4.
- **`<offs4>`**: For the "One ZA quad-vector" variant: is the fourth vector select offset, encoded as "off2" field times 4 plus 3.
- **`<offs4>`**: For the "Four ZA quad-vectors" and "Two ZA quad-vectors" variants: is the fourth vector select offset, encoded as "o1" field times 4 plus 3.

## Operation

```asl
CheckStreamingSVEAndZAEnabled();
let VL : integer{} = CurrentVL();
let vectors : integer = VL DIV 8;
let vstride : integer = vectors DIV ngrp;
let vbase : bits(32) = X{32}(v);
var vec : integer = (UInt(vbase) + offset) MOD vstride;
vec = vec - vec MOD nvec;
for r = 0 to ngrp-1 do
    for i = 0 to nvec-1 do
        ZAvector{VL}(vec + i) = Zeros{VL};
    end;
    vec = vec + vstride;
end;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
