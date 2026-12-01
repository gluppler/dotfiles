# FDOT (2-way, multiple and single vector, FP16 to FP32) — Multi-vector half-precision dot product by vector to single-precision

[Archive index](../README.md) · [SME instructions](mortlachindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/fdot_za_zzv.html)

This instruction calculates the fused sum-of-products of a pair of half-precision values held in the corresponding 32-bit elements of the two or four first source vectors and the second source vector, without intermediate rounding. The single-precision sum-of-products are destructively added to the corresponding single-precision elements of the ZA single-vector groups.

The single-vector group within each half of or each quarter of the ZA array is selected by the sum of the vector select register and offset, modulo half or quarter the number of ZA array vectors.

The vector group symbol, VGx2 or VGx4, indicates that the ZA operand consists of two or four ZA single-vector groups respectively. The vector group symbol is preferred for disassembly, but optional in assembler source code.

This instruction follows SME ZA-targeting floating-point behaviors.

This instruction is unpredicated.

It has encodings from 2 classes: Two ZA single-vectors and Four ZA single-vectors

### Two ZA single-vectors class (FEAT_SME2)

| 31 | 30..29 | 28..25 | 24..23 | 22 | 21..20 | 19..16 | 15 | 14..13 | 12..10 | 9..5 | 4..3 | 2..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 10 | 0 | 10 | Zm | 0 | Rv | 100 | Zn | 00 (opc) | off3 |

#### Encoding

```asm
FDOT ZA.S[<Wv>, <offs>{, VGx2}], { <Zn1>.H-<Zn2>.H }, <Zm>.H
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
let v : integer = UInt('010'::Rv);
let n : integer = UInt(Zn);
let m : integer = UInt('0'::Zm);
let offset : integer = UInt(off3);
let nreg : integer{} = 2;
let esize : integer{} = 32;
let hsize : integer{} = esize DIV 2;
```

### Four ZA single-vectors class (FEAT_SME2)

| 31 | 30..29 | 28..25 | 24..23 | 22 | 21..20 | 19..16 | 15 | 14..13 | 12..10 | 9..5 | 4..3 | 2..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 10 | 0 | 11 | Zm | 0 | Rv | 100 | Zn | 00 (opc) | off3 |

#### Encoding

```asm
FDOT ZA.S[<Wv>, <offs>{, VGx4}], { <Zn1>.H-<Zn4>.H }, <Zm>.H
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
let v : integer = UInt('010'::Rv);
let n : integer = UInt(Zn);
let m : integer = UInt('0'::Zm);
let offset : integer = UInt(off3);
let nreg : integer{} = 4;
let esize : integer{} = 32;
let hsize : integer{} = esize DIV 2;
```

## Assembler Symbols

- **`<Wv>`**: Is the 32-bit name of the vector select register W8-W11, encoded as "Rv" plus 8.
- **`<offs>`**: Is the vector select offset, in the range 0 to 7, encoded in the "off3" field.
- **`<Zn1>`**: Is the name of the first scalable vector register of the first source multi-vector group, encoded as "Zn".
- **`<Zn2>`**: Is the name of the second scalable vector register of the first source multi-vector group, encoded as "Zn" plus 1 modulo 32.
- **`<Zm>`**: Is the name of the second source scalable vector register Z0-Z15, encoded in the "Zm" field.
- **`<Zn4>`**: Is the name of the fourth scalable vector register of the first source multi-vector group, encoded as "Zn" plus 3 modulo 32.

## Operation

```asl
CheckStreamingSVEAndZAEnabled();
let VL : integer{} = CurrentVL();
let elements : integer = VL DIV esize;
let vectors : integer = VL DIV 8;
let vstride : integer = vectors DIV nreg;
let vbase : bits(32) = X{32}(v);
var vec : integer = (UInt(vbase) + offset) MOD vstride;
var result : bits(VL);

for r = 0 to nreg-1 do
    let operand1 : bits(VL) = Z{VL}((n+r) MOD 32);
    let operand2 : bits(VL) = Z{VL}(m);
    let operand3 : bits(VL) = ZAvector{VL}(vec);
    for e = 0 to elements-1 do
        let elt1_a : bits(hsize) = operand1[(2 * e + 0)*:hsize];
        let elt1_b : bits(hsize) = operand1[(2 * e + 1)*:hsize];
        let elt2_a : bits(hsize) = operand2[(2 * e + 0)*:hsize];
        let elt2_b : bits(hsize) = operand2[(2 * e + 1)*:hsize];
        var sum : bits(esize) = operand3[e*:esize];
        sum = FPDotAdd_ZA(sum, elt1_a, elt1_b, elt2_a, elt2_b, FPCR());
        result[e*:esize] = sum;
    end;
    ZAvector{VL}(vec) = result;
    vec = vec + vstride;
end;
```
