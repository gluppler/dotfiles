# FVDOT (FP16 to FP32) — Multi-vector half-precision vertical dot product by indexed element to single-precision

[Archive index](../README.md) · [SME instructions](mortlachindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/fvdot_za_zzi.html)

This instruction calculates the fused sum-of-products of each vertical pair of half-precision values in the corresponding elements of the two first source vectors with the pair of half-precision values in the indexed 32-bit group of the corresponding 128-bit segment of the second source vector, without intermediate rounding. The single-precision sum-of-products are destructively added to the corresponding single-precision elements of the two ZA single-vector groups.

The half-precision pairs within the second source vector are specified using an immediate index that selects the same pair position within each 128-bit vector segment. The element index range is from 0 to 3.

The single-vector group within each half of the ZA array is selected by the sum of the vector select register and offset, modulo half the number of ZA array vectors.

The vector group symbol VGx2 indicates that the ZA operand consists of two ZA single-vector groups. The vector group symbol is preferred for disassembly, but optional in assembler source code.

This instruction follows SME ZA-targeting floating-point behaviors.

This instruction is unpredicated.

### SME2 class (FEAT_SME2)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21..20 | 19..16 | 15 | 14..13 | 12 | 11..10 | 9..6 | 5..3 | 2..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 1 | 01 | 01 | Zm | 0 | Rv | 0 (op) | i2 | Zn | 001 (opc2) | off3 |

#### Encoding

```asm
FVDOT ZA.S[<Wv>, <offs>{, VGx2}], { <Zn1>.H-<Zn2>.H }, <Zm>.H[<index>]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
let v : integer = UInt('010'::Rv);
let n : integer = UInt(Zn::'0');
let m : integer = UInt('0'::Zm);
let offset : integer = UInt(off3);
let index : integer = UInt(i2);
let esize : integer{} = 32;
let hsize : integer{} = esize DIV 2;
```

## Assembler Symbols

- **`<Wv>`**: Is the 32-bit name of the vector select register W8-W11, encoded as "Rv" plus 8.
- **`<offs>`**: Is the vector select offset, in the range 0 to 7, encoded in the "off3" field.
- **`<Zn1>`**: Is the name of the first scalable vector register of the first source multi-vector group, encoded as "Zn" times 2.
- **`<Zn2>`**: Is the name of the second scalable vector register of the first source multi-vector group, encoded as "Zn" times 2 plus 1.
- **`<Zm>`**: Is the name of the second source scalable vector register Z0-Z15, encoded in the "Zm" field.
- **`<index>`**: Is the immediate index of a pair of 16-bit elements within each 128-bit vector segment, in the range 0 to 3, encoded in the "i2" field.

## Operation

```asl
CheckStreamingSVEAndZAEnabled();
let VL : integer{} = CurrentVL();
let elements : integer = VL DIV esize;
let vectors : integer = VL DIV 8;
let vstride : integer = vectors DIV 2;
let segmentsize : integer{} = 128;
let eltspersegment : integer = segmentsize DIV esize;
let vbase : bits(32) = X{32}(v);
var vec : integer = (UInt(vbase) + offset) MOD vstride;
var result : bits(VL);

for r = 0 to 1 do
    let operand1a : bits(VL) = Z{VL}(n);
    let operand1b : bits(VL) = Z{VL}(n+1);
    let operand2 : bits(VL) = Z{VL}(m);
    let operand3 : bits(VL) = ZAvector{VL}(vec);
    for e = 0 to elements-1 do
        let segmentbase : integer = e - e MOD eltspersegment;
        let s : integer = segmentbase + index;
        let elt1_a : bits(hsize) = operand1a[(2 * e + r)*:hsize];
        let elt1_b : bits(hsize) = operand1b[(2 * e + r)*:hsize];
        let elt2_a : bits(hsize) = operand2[(2 * s + 0)*:hsize];
        let elt2_b : bits(hsize) = operand2[(2 * s + 1)*:hsize];
        var sum : bits(esize) = operand3[e*:esize];
        sum = FPDotAdd_ZA(sum, elt1_a, elt1_b, elt2_a, elt2_b, FPCR());
        result[e*:esize] = sum;
    end;
    ZAvector{VL}(vec) = result;
    vec = vec + vstride;
end;
```
