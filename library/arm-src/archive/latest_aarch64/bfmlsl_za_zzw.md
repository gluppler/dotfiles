# BFMLSL (multiple vectors) — Multi-vector BFloat16 multiply-subtract from single-precision

[Archive index](../README.md) · [SME instructions](mortlachindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/bfmlsl_za_zzw.html)

This instruction widens all 16-bit BFloat16 elements in the two or four first and second source vectors to single-precision format, then multiplies the corresponding elements and destructively subtracts these values without intermediate rounding from the overlapping 32-bit single-precision elements of the ZA double-vector groups.

The double-vector group within each half of or each quarter of the ZA array is selected by the sum of the vector select register and offset range, modulo half or quarter the number of ZA array vectors.

The vector group symbol, VGx2 or VGx4, indicates that the ZA operand consists of two or four ZA double-vector groups respectively. The vector group symbol is preferred for disassembly, but optional in assembler source code.

This instruction follows SME ZA-targeting floating-point behaviors.

This instruction is unpredicated.

It has encodings from 2 classes: Two ZA double-vectors and Four ZA double-vectors

### Two ZA double-vectors class (FEAT_SME2)

| 31 | 30..29 | 28..25 | 24..23 | 22 | 21 | 20..17 | 16..15 | 14..13 | 12..10 | 9..6 | 5 | 4 | 3 | 2 | 1..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 11 | 0 | 1 | Zm | 00 | Rv | 010 | Zn | 0 | 1 (op) | 1 (S) | 0 | off2 |

#### Encoding

```asm
BFMLSL ZA.S[<Wv>, <offs1>:<offs2>{, VGx2}], { <Zn1>.H-<Zn2>.H }, { <Zm1>.H-<Zm2>.H }
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
let v : integer = UInt('010'::Rv);
let n : integer = UInt(Zn::'0');
let m : integer = UInt(Zm::'0');
let offset : integer = UInt(off2::'0');
let nreg : integer{} = 2;
let esize : integer{} = 32;
let hsize : integer{} = esize DIV 2;
```

### Four ZA double-vectors class (FEAT_SME2)

| 31 | 30..29 | 28..25 | 24..23 | 22 | 21 | 20..18 | 17 | 16..15 | 14..13 | 12..10 | 9..7 | 6..5 | 4 | 3 | 2 | 1..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 11 | 0 | 1 | Zm | 0 | 10 | Rv | 010 | Zn | 00 | 1 (op) | 1 (S) | 0 | off2 |

#### Encoding

```asm
BFMLSL ZA.S[<Wv>, <offs1>:<offs2>{, VGx4}], { <Zn1>.H-<Zn4>.H }, { <Zm1>.H-<Zm4>.H }
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
let v : integer = UInt('010'::Rv);
let n : integer = UInt(Zn::'00');
let m : integer = UInt(Zm::'00');
let offset : integer = UInt(off2::'0');
let nreg : integer{} = 4;
let esize : integer{} = 32;
let hsize : integer{} = esize DIV 2;
```

## Assembler Symbols

- **`<Wv>`**: Is the 32-bit name of the vector select register W8-W11, encoded as "Rv" plus 8.
- **`<offs1>`**: Is the first vector select offset, encoded as "off2" field times 2.
- **`<offs2>`**: Is the second vector select offset, encoded as "off2" field times 2 plus 1.
- **`<Zn1>`**: For the "Two ZA double-vectors" variant: is the name of the first scalable vector register of the first source multi-vector group, encoded as "Zn" times 2.
- **`<Zn1>`**: For the "Four ZA double-vectors" variant: is the name of the first scalable vector register of the first source multi-vector group, encoded as "Zn" times 4.
- **`<Zn2>`**: Is the name of the second scalable vector register of the first source multi-vector group, encoded as "Zn" times 2 plus 1.
- **`<Zm1>`**: For the "Two ZA double-vectors" variant: is the name of the first scalable vector register of the second source multi-vector group, encoded as "Zm" times 2.
- **`<Zm1>`**: For the "Four ZA double-vectors" variant: is the name of the first scalable vector register of the second source multi-vector group, encoded as "Zm" times 4.
- **`<Zm2>`**: Is the name of the second scalable vector register of the second source multi-vector group, encoded as "Zm" times 2 plus 1.
- **`<Zn4>`**: Is the name of the fourth scalable vector register of the first source multi-vector group, encoded as "Zn" times 4 plus 3.
- **`<Zm4>`**: Is the name of the fourth scalable vector register of the second source multi-vector group, encoded as "Zm" times 4 plus 3.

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
vec = vec - vec MOD 2;

for r = 0 to nreg-1 do
    let op1 : bits(VL) = Z{VL}(n+r);
    let op2 : bits(VL) = Z{VL}(m+r);
    for i = 0 to 1 do
        let op3 : bits(VL) = ZAvector{VL}(vec + i);
        for e = 0 to elements-1 do
            let elem1 : bits(hsize) = BFNeg(op1[(2 * e + i)*:hsize]);
            let elem2 : bits(hsize) = op2[(2 * e + i)*:hsize];
            let elem3 : bits(esize) = op3[e*:esize];
            result[e*:esize] = BFMulAddH_ZA(elem3, elem1, elem2, FPCR());
        end;
        ZAvector{VL}(vec + i) = result;
    end;
    vec = vec + vstride;
end;
```
