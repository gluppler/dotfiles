# ZERO (single-vector) — Zero ZA single-vector groups

[Archive index](../README.md) · [SME instructions](mortlachindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/zero_za1_ri.html)

This instruction zeroes two or four ZA single-vector groups.

The single-vector group within each half of or each quarter of the ZA array is selected by the sum of the vector select register and offset, modulo half or quarter the number of ZA array vectors.

The vector group symbol, VGx2 or VGx4, indicates that the ZA operand consists of two or four ZA single-vector groups respectively.

It has encodings from 2 classes: Two ZA single-vectors and Four ZA single-vectors

### Two ZA single-vectors class (FEAT_SME2p1)

| 31 | 30..29 | 28..25 | 24..18 | 17..15 | 14..13 | 12..3 | 2..0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0000011 | 000 (opc) | Rv | 0000000000 | off3 |

#### Encoding

```asm
ZERO ZA.D[<Wv>, <offs>, VGx2]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2p1) then EndOfDecode(Decode_UNDEF); end;
let v : integer = UInt('010'::Rv);
let offset : integer = UInt(off3);
let ngrp : integer = 2;
```

### Four ZA single-vectors class (FEAT_SME2p1)

| 31 | 30..29 | 28..25 | 24..18 | 17..15 | 14..13 | 12..3 | 2..0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 0000011 | 100 (opc) | Rv | 0000000000 | off3 |

#### Encoding

```asm
ZERO ZA.D[<Wv>, <offs>, VGx4]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2p1) then EndOfDecode(Decode_UNDEF); end;
let v : integer = UInt('010'::Rv);
let offset : integer = UInt(off3);
let ngrp : integer = 4;
```

## Assembler Symbols

- **`<Wv>`**: Is the 32-bit name of the vector select register W8-W11, encoded as "Rv" plus 8.
- **`<offs>`**: Is the vector select offset, in the range 0 to 7, encoded in the "off3" field.

## Operation

```asl
CheckStreamingSVEAndZAEnabled();
let VL : integer{} = CurrentVL();
let vectors : integer = VL DIV 8;
let vstride : integer = vectors DIV ngrp;
let vbase : bits(32) = X{32}(v);
var vec : integer = (UInt(vbase) + offset) MOD vstride;
for r = 0 to ngrp-1 do
    ZAvector{VL}(vec) = Zeros{VL};
    vec = vec + vstride;
end;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
