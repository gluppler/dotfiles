# UMLSL (multiple and single vector) — Multi-vector unsigned 16-bit integer multiply-subtract by vector from 32-bit integer

[Archive index](../README.md) · [SME instructions](mortlachindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/umlsl_za_zzv.html)

This instruction multiplies each unsigned 16-bit element in the one, two, or four first source vectors by each unsigned 16-bit element in the second source vector, widens each product to 32 bits, and destructively subtracts these values from the corresponding 32-bit elements of the ZA double-vector groups.

The double-vector group within all of, each half of, or each quarter of the ZA array is selected by the sum of the vector select register and offset range, modulo all, half, or quarter the number of ZA array vectors.

The vector group symbol, VGx2 or VGx4, indicates that the ZA operand consists of two or four ZA double-vector groups respectively. The vector group symbol is preferred for disassembly, but optional in assembler source code.

This instruction is unpredicated.

It has encodings from 3 classes: One ZA double-vector , Two ZA double-vectors and Four ZA double-vectors

### One ZA double-vector class (FEAT_SME2)

| 31 | 30..29 | 28..25 | 24..23 | 22 | 21..20 | 19..16 | 15 | 14..13 | 12..10 | 9..5 | 4 | 3 | 2..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 10 | 1 | 10 | Zm | 0 | Rv | 011 | Zn | 1 (U) | 1 (S) | off3 |

#### Encoding

```asm
UMLSL ZA.S[<Wv>, <offs1>:<offs2>], <Zn>.H, <Zm>.H
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 32;
let v : integer = UInt('010'::Rv);
let n : integer = UInt(Zn);
let m : integer = UInt('0'::Zm);
let offset : integer = UInt(off3::'0');
let nreg : integer{} = 1;
```

### Two ZA double-vectors class (FEAT_SME2)

| 31 | 30..29 | 28..25 | 24..23 | 22 | 21..20 | 19..16 | 15 | 14..13 | 12..10 | 9..5 | 4 | 3 | 2 | 1..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 10 | 1 | 10 | Zm | 0 | Rv | 010 | Zn | 1 (U) | 1 (S) | 0 (op) | off2 |

#### Encoding

```asm
UMLSL ZA.S[<Wv>, <offs1>:<offs2>{, VGx2}], { <Zn1>.H-<Zn2>.H }, <Zm>.H
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 32;
let v : integer = UInt('010'::Rv);
let n : integer = UInt(Zn);
let m : integer = UInt('0'::Zm);
let offset : integer = UInt(off2::'0');
let nreg : integer{} = 2;
```

### Four ZA double-vectors class (FEAT_SME2)

| 31 | 30..29 | 28..25 | 24..23 | 22 | 21..20 | 19..16 | 15 | 14..13 | 12..10 | 9..5 | 4 | 3 | 2 | 1..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 10 | 1 | 11 | Zm | 0 | Rv | 010 | Zn | 1 (U) | 1 (S) | 0 (op) | off2 |

#### Encoding

```asm
UMLSL ZA.S[<Wv>, <offs1>:<offs2>{, VGx4}], { <Zn1>.H-<Zn4>.H }, <Zm>.H
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
let esize : integer{} = 32;
let v : integer = UInt('010'::Rv);
let n : integer = UInt(Zn);
let m : integer = UInt('0'::Zm);
let offset : integer = UInt(off2::'0');
let nreg : integer{} = 4;
```

## Assembler Symbols

- **`<Wv>`**: Is the 32-bit name of the vector select register W8-W11, encoded as "Rv" plus 8.
- **`<offs1>`**: For the "One ZA double-vector" variant: is the first vector select offset, encoded as "off3" field times 2.
- **`<offs1>`**: For the "Four ZA double-vectors" and "Two ZA double-vectors" variants: is the first vector select offset, encoded as "off2" field times 2.
- **`<offs2>`**: For the "One ZA double-vector" variant: is the second vector select offset, encoded as "off3" field times 2 plus 1.
- **`<offs2>`**: For the "Four ZA double-vectors" and "Two ZA double-vectors" variants: is the second vector select offset, encoded as "off2" field times 2 plus 1.
- **`<Zn>`**: Is the name of the first source scalable vector register, encoded in the "Zn" field.
- **`<Zm>`**: Is the name of the second source scalable vector register Z0-Z15, encoded in the "Zm" field.
- **`<Zn1>`**: Is the name of the first scalable vector register of the first source multi-vector group, encoded as "Zn".
- **`<Zn2>`**: Is the name of the second scalable vector register of the first source multi-vector group, encoded as "Zn" plus 1 modulo 32.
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
vec = vec - vec MOD 2;

for r = 0 to nreg-1 do
    let operand1 : bits(VL) = Z{VL}((n+r) MOD 32);
    let operand2 : bits(VL) = Z{VL}(m);
    for i = 0 to 1 do
        let operand3 : bits(VL) = ZAvector{VL}(vec+i);
        for e = 0 to elements-1 do
            let element1 : integer = UInt(operand1[(2*e+i)*:(esize DIV 2)]);
            let element2 : integer = UInt(operand2[(2*e+i)*:(esize DIV 2)]);
            let product : bits(esize) = (element1 * element2)[esize-1:0];
            result[e*:esize] = operand3[e*:esize] - product;
        end;
        ZAvector{VL}(vec+i) = result;
    end;
    vec = vec + vstride;
end;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
