# SQRSHRN — Signed saturating rounding shift right narrow by immediate to interleaved integer

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/sqrshrn_z_mz2.html)

This instruction shifts right by an immediate value the signed integer value in each element of the two source vectors, and places the two-way interleaved rounded results in the half-width destination elements. Each result element is saturated to the half-width N-bit element's signed integer range -2<sup>(N-1)</sup> to (2<sup>(N-1)</sup>)-1. The immediate shift amount is an unsigned value in the range 1 to number of bits per destination element.

This instruction is unpredicated.

It has encodings from 2 classes: 8-bit and 16-bit

### 8-bit class (FEAT_SVE2p3 || FEAT_SME2p3)

| 31..29 | 28..25 | 24 | 23 | 22 | 21 | 20..19 | 18..16 | 15 | 14 | 13 | 12 | 11 | 10 | 9..6 | 5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 010 | 0010 | 1 | 1 | 0 (op0) | 1 | 01 | imm3 | 0 | 0 | 1 (op1) | 0 (U) | 1 (R) | 0 | Zn | 0 | Zd |

#### Encoding

```asm
SQRSHRN <Zd>.B, { <Zn1>.H-<Zn2>.H }, #<const>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE2p3) && !IsFeatureImplemented(FEAT_SME2p3) then
    EndOfDecode(Decode_UNDEF);
end;
let esize : integer{} = 8;
let n : integer = UInt(Zn::'0');
let d : integer = UInt(Zd);
let shift : integer = esize - UInt(imm3);
```

### 16-bit class (FEAT_SME2 || FEAT_SVE2p1)

| 31..29 | 28..25 | 24 | 23 | 22 | 21 | 20 | 19..16 | 15 | 14 | 13 | 12 | 11 | 10 | 9..6 | 5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 010 | 0010 | 1 | 1 | 0 (op0) | 1 | 1 | imm4 | 0 | 0 | 1 (op1) | 0 (U) | 1 (R) | 0 | Zn | 0 | Zd |

#### Encoding

```asm
SQRSHRN <Zd>.H, { <Zn1>.S-<Zn2>.S }, #<const>
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2) && !IsFeatureImplemented(FEAT_SVE2p1) then
    EndOfDecode(Decode_UNDEF);
end;
let esize : integer{} = 16;
let n : integer = UInt(Zn::'0');
let d : integer = UInt(Zd);
let shift : integer = esize - UInt(imm4);
```

## Assembler Symbols

- **`<Zd>`**: Is the name of the destination scalable vector register, encoded in the "Zd" field.
- **`<Zn1>`**: Is the name of the first scalable vector register of the source multi-vector group, encoded as "Zn" times 2.
- **`<Zn2>`**: Is the name of the second scalable vector register of the source multi-vector group, encoded as "Zn" times 2 plus 1.
- **`<const>`**: For the "8-bit" variant: is the immediate shift amount, in the range 1 to 8, encoded as 8 minus "imm3".
- **`<const>`**: For the "16-bit" variant: is the immediate shift amount, in the range 1 to 16, encoded as 16 minus "imm4".

## Operation

```asl
CheckSVEEnabled();
let VL : integer{} = CurrentVL();
let elements : integer = VL DIV (2 * esize);
var result : bits(VL);

for e = 0 to elements-1 do
    for i = 0 to 1 do
        let operand : bits(VL) = Z{}(n+i);
        let element : bits(2 * esize) = operand[e*:(2 * esize)];
        let res : integer = (SInt(element) + (1 << (shift-1))) >> shift;
        result[(2*e + i)*:esize] = SignedSat{esize}(res);
    end;
end;

Z{VL}(d) = result;
```
