# BF1CVTL, BF2CVTL — Multi-vector 8-bit floating-point convert to deinterleaved BFloat16

[Archive index](../README.md) · [SME instructions](mortlachindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/bf1cvtl_mz2_z8.html)

This instruction converts each 8-bit floating-point element of the source vector to BFloat16 while downscaling the value, and places the two-way deinterleaved results in the corresponding 16-bit elements of the destination vectors. BF1CVTL scales the values by 2<sup>-UInt(FPMR.LSCALE[5:0])</sup>. BF2CVTL scales the values by 2<sup>-UInt(FPMR.LSCALE2[5:0])</sup>. The 8-bit floating-point encoding format for BF1CVTL is selected by FPMR.F8S1. The 8-bit floating-point encoding format for BF2CVTL is selected by FPMR.F8S2.

This instruction is unpredicated.

It has encodings from 2 classes: BF1CVTL and BF2CVTL

### BF1CVTL class (FEAT_SME2 && FEAT_FP8)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21 | 20..18 | 17..16 | 15..10 | 9..5 | 4..1 | 0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 1 | 01 (opc) | 1 | 001 | 10 | 111000 | Zn | Zd | 1 (L) |

#### Encoding

```asm
BF1CVTL { <Zd1>.H-<Zd2>.H }, <Zn>.B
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

### BF2CVTL class (FEAT_SME2 && FEAT_FP8)

| 31 | 30..29 | 28..25 | 24 | 23..22 | 21 | 20..18 | 17..16 | 15..10 | 9..5 | 4..1 | 0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 1 | 11 (opc) | 1 | 001 | 10 | 111000 | Zn | Zd | 1 (L) |

#### Encoding

```asm
BF2CVTL { <Zd1>.H-<Zd2>.H }, <Zn>.B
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
let pairs : integer = VL DIV 16;
let operand : bits(VL) = Z{VL}(n);
var result1 : bits(VL);
var result2 : bits(VL);

for p = 0 to pairs-1 do
    let element1 : bits(8) = operand[(2*p + 0)*:8];
    let element2 : bits(8) = operand[(2*p + 1)*:8];
    result1[p*:16] = FP8ConvertBF(element1, issrc2, FPCR(), FPMR());
    result2[p*:16] = FP8ConvertBF(element2, issrc2, FPCR(), FPMR());
end;

Z{VL}(d+0) = result1;
Z{VL}(d+1) = result2;
```
