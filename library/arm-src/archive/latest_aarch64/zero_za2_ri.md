# ZERO (double-vector) — Zero ZA double-vector groups

[Archive index](../README.md) · [SME instructions](mortlachindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/zero_za2_ri.html)

This instruction zeroes one, two, or four ZA double-vector groups.

The double-vector group within all of, each half of, or each quarter of the ZA array is selected by the sum of the vector select register and offset range, modulo all, half, or quarter the number of ZA array vectors.

The vector group symbol, VGx2 or VGx4, indicates that the ZA operand consists of two or four ZA double-vector groups respectively.

It has encodings from 3 classes: One ZA double-vector , Two ZA double-vectors and Four ZA double-vectors

### One ZA double-vector class (FEAT_SME2p1)

| 31 | 30..29 | 28..25 | 24..18 | 17..15 | 14..13 | 12..3 | 2..0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0000011 | 001 (opc) | Rv | 0000000000 | off3 |

#### Encoding

```asm
ZERO ZA.D[<Wv>, <offs1>:<offs2>]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2p1) then EndOfDecode(Decode_UNDEF); end;
let v : integer = UInt('010'::Rv);
let offset : integer = UInt(off3::'0');
let ngrp : integer = 1;
let nvec : integer = 2;
```

### Two ZA double-vectors class (FEAT_SME2p1)

| 31 | 30..29 | 28..25 | 24..18 | 17..15 | 14..13 | 12..3 | 2 | 1..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0000011 | 010 (opc) | Rv | 0000000000 | 0 | off2 |

#### Encoding

```asm
ZERO ZA.D[<Wv>, <offs1>:<offs2>, VGx2]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2p1) then EndOfDecode(Decode_UNDEF); end;
let v : integer = UInt('010'::Rv);
let offset : integer = UInt(off2::'0');
let ngrp : integer = 2;
let nvec : integer = 2;
```

### Four ZA double-vectors class (FEAT_SME2p1)

| 31 | 30..29 | 28..25 | 24..18 | 17..15 | 14..13 | 12..3 | 2 | 1..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0000011 | 011 (opc) | Rv | 0000000000 | 0 | off2 |

#### Encoding

```asm
ZERO ZA.D[<Wv>, <offs1>:<offs2>, VGx4]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2p1) then EndOfDecode(Decode_UNDEF); end;
let v : integer = UInt('010'::Rv);
let offset : integer = UInt(off2::'0');
let ngrp : integer = 4;
let nvec : integer = 2;
```

## Assembler Symbols

- **`<Wv>`**: Is the 32-bit name of the vector select register W8-W11, encoded as "Rv" plus 8.
- **`<offs1>`**: For the "One ZA double-vector" variant: is the first vector select offset, encoded as "off3" field times 2.
- **`<offs1>`**: For the "Four ZA double-vectors" and "Two ZA double-vectors" variants: is the first vector select offset, encoded as "off2" field times 2.
- **`<offs2>`**: For the "One ZA double-vector" variant: is the second vector select offset, encoded as "off3" field times 2 plus 1.
- **`<offs2>`**: For the "Four ZA double-vectors" and "Two ZA double-vectors" variants: is the second vector select offset, encoded as "off2" field times 2 plus 1.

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
