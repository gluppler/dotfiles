# BF1CVT, BF2CVT — Multi-vector 8-bit floating-point convert to BFloat16

[Archive index](../README.md) · [SME instructions](mortlachindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/bf1cvt_mz2_z8.html)

This instruction converts each 8-bit floating-point element of the source vector to BFloat16 while downscaling the value, and places the results in the corresponding 16-bit elements of the destination vectors. BF1CVT scales the values by 2<sup>-UInt(FPMR.LSCALE[5:0])</sup>. BF2CVT scales the values by 2<sup>-UInt(FPMR.LSCALE2[5:0])</sup>. The 8-bit floating-point encoding format for BF1CVT is selected by FPMR.F8S1. The 8-bit floating-point encoding format for BF2CVT is selected by FPMR.F8S2.

This instruction is unpredicated.

It has encodings from 2 classes: BF1CVT and BF2CVT

### BF1CVT class (FEAT_SME2 && FEAT_FP8)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21 | 20..18 | 17..16 | 15..10 | 9..5 | 4..1 | 0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 1 | 01 (opc) | 1 | 001 | 10 | 111000 | Zn | Zd | 0 (L) |

#### Encoding

```asm
BF1CVT { <Zd1>.H-<Zd2>.H }, <Zn>.B
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2) || !IsFeatureImplemented(FEAT_FP8) then
    EndOfDecode(Decode_UNDEF);
end;
let n : integer = UInt(Zn);
let d : integer = UInt(Zd::'0');
let issrc2 : boolean = FALSE;
```

### BF2CVT class (FEAT_SME2 && FEAT_FP8)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21 | 20..18 | 17..16 | 15..10 | 9..5 | 4..1 | 0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 1 | 11 (opc) | 1 | 001 | 10 | 111000 | Zn | Zd | 0 (L) |

#### Encoding

```asm
BF2CVT { <Zd1>.H-<Zd2>.H }, <Zn>.B
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2) || !IsFeatureImplemented(FEAT_FP8) then
    EndOfDecode(Decode_UNDEF);
end;
let n : integer = UInt(Zn);
let d : integer = UInt(Zd::'0');
let issrc2 : boolean = TRUE;
```

## Assembler Symbols

- **`<Zd1>`**: Is the name of the first scalable vector register of the destination multi-vector group, encoded as "Zd" times 2.
- **`<Zd2>`**: Is the name of the second scalable vector register of the destination multi-vector group, encoded as "Zd" times 2 plus 1.
- **`<Zn>`**: Is the name of the source scalable vector register, encoded in the "Zn" field.

## Operation

```asl
CheckFPMREnabled();
CheckStreamingSVEEnabled();
let VL : integer{} = CurrentVL();
let elements : integer = VL DIV 8;
let operand : bits(VL) = Z{VL}(n);
var result : bits(2*VL);

for e = 0 to elements-1 do
    let element : bits(8) = operand[e*:8];
    result[e*:16] = FP8ConvertBF(element, issrc2, FPCR(), FPMR());
end;

Z{VL}(d+0) = result[VL-1:0];
Z{VL}(d+1) = result[2*VL-1:VL];
```
