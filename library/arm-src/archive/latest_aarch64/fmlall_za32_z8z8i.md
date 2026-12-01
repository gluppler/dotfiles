# FMLALL (multiple and indexed vector) — Multi-vector 8-bit floating-point multiply-add by indexed element to single-precision

[Archive index](../README.md) · [SME instructions](mortlachindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/fmlall_za32_z8z8i.html)

This instruction widens all 8-bit floating-point elements in the one, two, or four first source vectors and the indexed element of the second source vector to single-precision format and multiplies the corresponding elements. The intermediate products are scaled by 2<sup>-UInt(FPMR.LSCALE)</sup> before being destructively added without intermediate rounding to the overlapping 32-bit single-precision elements of the ZA quad-vector groups.

The 8-bit floating-point elements within the second source vector are specified using a 4-bit immediate index that selects the same element position within each 128-bit vector segment.

The quad-vector group within all of, each half of, or each quarter of the ZA array is selected by the sum of the vector select register and offset range, modulo all, half, or quarter the number of ZA array vectors.

The vector group symbol, VGx2 or VGx4, indicates that the ZA operand consists of two or four ZA quad-vector groups respectively. The vector group symbol is preferred for disassembly, but optional in assembler source code.

The 8-bit floating-point encoding format for the elements of the first source vector and the second source vector is selected by FPMR.F8S1 and FPMR.F8S2 respectively.

This instruction is unpredicated.

It has encodings from 3 classes: One ZA quad-vector , Two ZA quad-vectors and Four ZA quad-vectors

### One ZA quad-vector class (FEAT_SME_F8F32)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21..20 | 19..16 | 15 | 14..13 | 12..10 | 9..5 | 4..2 | 1..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 1 | 01 | 00 | Zm | i4h | Rv | i4l | Zn | 000 | off2 |

#### Encoding

```asm
FMLALL ZA.S[<Wv>, <offs1>:<offs4>], <Zn>.B, <Zm>.B[<index>]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME_F8F32) then EndOfDecode(Decode_UNDEF); end;
let v : integer = UInt('010'::Rv);
let n : integer = UInt(Zn);
let m : integer = UInt('0'::Zm);
let offset : integer = UInt(off2::'00');
let esize : integer{} = 32;
let qsize : integer{} = esize DIV 4;
let index : integer = UInt(i4h::i4l);
let nreg : integer{} = 1;
```

### Two ZA quad-vectors class (FEAT_SME_F8F32)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21..20 | 19..16 | 15 | 14..13 | 12 | 11..10 | 9..6 | 5 | 4..3 | 2..1 | 0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 1 | 10 | 01 | Zm | 0 | Rv | 0 | i4h | Zn | 1 | 00 | i4l | o1 |

#### Encoding

```asm
FMLALL ZA.S[<Wv>, <offs1>:<offs4>{, VGx2}], { <Zn1>.B-<Zn2>.B }, <Zm>.B[<index>]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME_F8F32) then EndOfDecode(Decode_UNDEF); end;
let v : integer = UInt('010'::Rv);
let n : integer = UInt(Zn::'0');
let m : integer = UInt('0'::Zm);
let offset : integer = UInt(o1::'00');
let esize : integer{} = 32;
let qsize : integer{} = esize DIV 4;
let index : integer = UInt(i4h::i4l);
let nreg : integer{} = 2;
```

### Four ZA quad-vectors class (FEAT_SME_F8F32)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21..20 | 19..16 | 15 | 14..13 | 12 | 11..10 | 9..7 | 6..4 | 3 | 2..1 | 0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 1 | 00 | 01 | Zm | 1 | Rv | 0 | i4h | Zn | 100 | 0 | i4l | o1 |

#### Encoding

```asm
FMLALL ZA.S[<Wv>, <offs1>:<offs4>{, VGx4}], { <Zn1>.B-<Zn4>.B }, <Zm>.B[<index>]
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME_F8F32) then EndOfDecode(Decode_UNDEF); end;
let v : integer = UInt('010'::Rv);
let n : integer = UInt(Zn::'00');
let m : integer = UInt('0'::Zm);
let offset : integer = UInt(o1::'00');
let esize : integer{} = 32;
let qsize : integer{} = esize DIV 4;
let index : integer = UInt(i4h::i4l);
let nreg : integer{} = 4;
```

## Assembler Symbols

- **`<Wv>`**: Is the 32-bit name of the vector select register W8-W11, encoded as "Rv" plus 8.
- **`<offs1>`**: For the "One ZA quad-vector" variant: is the first vector select offset, encoded as "off2" field times 4.
- **`<offs1>`**: For the "Four ZA quad-vectors" and "Two ZA quad-vectors" variants: is the first vector select offset, encoded as "o1" field times 4.
- **`<offs4>`**: For the "One ZA quad-vector" variant: is the fourth vector select offset, encoded as "off2" field times 4 plus 3.
- **`<offs4>`**: For the "Four ZA quad-vectors" and "Two ZA quad-vectors" variants: is the fourth vector select offset, encoded as "o1" field times 4 plus 3.
- **`<Zn>`**: Is the name of the first source scalable vector register, encoded in the "Zn" field.
- **`<Zm>`**: Is the name of the second source scalable vector register Z0-Z15, encoded in the "Zm" field.
- **`<index>`**: Is the element index, in the range 0 to 15, encoded in the "i4h:i4l" fields.
- **`<Zn1>`**: For the "Two ZA quad-vectors" variant: is the name of the first scalable vector register of the first source multi-vector group, encoded as "Zn" times 2.
- **`<Zn1>`**: For the "Four ZA quad-vectors" variant: is the name of the first scalable vector register of the first source multi-vector group, encoded as "Zn" times 4.
- **`<Zn2>`**: Is the name of the second scalable vector register of the first source multi-vector group, encoded as "Zn" times 2 plus 1.
- **`<Zn4>`**: Is the name of the fourth scalable vector register of the first source multi-vector group, encoded as "Zn" times 4 plus 3.

## Operation

```asl
CheckFPMREnabled();
CheckStreamingSVEAndZAEnabled();
let VL : integer{} = CurrentVL();
let elements : integer = VL DIV esize;
let vectors : integer = VL DIV 8;
let vstride : integer = vectors DIV nreg;
let segmentsize : integer = 128;
let eltspersegment : integer = segmentsize DIV esize;
let vbase : bits(32) = X{32}(v);
var vec : integer = (UInt(vbase) + offset) MOD vstride;
var result : bits(VL);
vec = vec - vec MOD 4;

for r = 0 to nreg-1 do
    let operand1 : bits(VL) = Z{VL}(n+r);
    let operand2 : bits(VL) = Z{VL}(m);
    for i = 0 to 3 do
        let operand3 : bits(VL) = ZAvector{VL}(vec + i);
        for e = 0 to elements-1 do
            let segmentbase : integer = e - e MOD eltspersegment;
            let s : integer = 4 * segmentbase + index;
            let element1 : bits(qsize) = operand1[(4 * e + i)*:qsize];
            let element2 : bits(qsize) = operand2[s*:qsize];
            let element3 : bits(esize) = operand3[e*:esize];
            result[e*:esize] = FP8MulAddFP{32}(element3, element1, element2,
                                               FPCR(), FPMR());
        end;
        ZAvector{VL}(vec + i) = result;
    end;
    vec = vec + vstride;
end;
```
