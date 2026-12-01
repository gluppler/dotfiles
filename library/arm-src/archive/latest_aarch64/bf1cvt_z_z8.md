# BF1CVT, BF2CVT — 8-bit floating-point convert to BFloat16

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/bf1cvt_z_z8.html)

This instruction converts each even-numbered 8-bit floating-point element of the source vector to BFloat16 while downscaling the value, and places the results in the overlapping 16-bit elements of the destination vector. BF1CVT scales the values by 2<sup>-UInt(FPMR.LSCALE[5:0])</sup>. BF2CVT scales the values by 2<sup>-UInt(FPMR.LSCALE2[5:0])</sup>.

The 8-bit floating-point encoding format for BF1CVT is selected by FPMR.F8S1. The 8-bit floating-point encoding format for BF2CVT is selected by FPMR.F8S2.

This instruction is unpredicated.

It has encodings from 2 classes: BF1CVT and BF2CVT

### BF1CVT class ((FEAT_SVE2 || FEAT_SME2) && FEAT_FP8)

| 31..29 | 28..25 | 24 | 23..22 | 21..19 | 18..17 | 16 | 15..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 011 | 0010 | 1 | 00 | 001 | 00 | 0 (L) | 0011 | 10 (opc) | Zn | Zd |

#### Encoding

```asm
BF1CVT <Zd>.H, <Zn>.B
```

#### Decode

```asl
if ((!IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME2)) ||
      !IsFeatureImplemented(FEAT_FP8)) then EndOfDecode(Decode_UNDEF);
end;
let esize : integer{} = 16;
let n : integer = UInt(Zn);
let d : integer = UInt(Zd);
let s_esize : integer{} = 8;
let d_esize : integer{} = 16;
let issrc2 : boolean = FALSE;
```

### BF2CVT class ((FEAT_SVE2 || FEAT_SME2) && FEAT_FP8)

| 31..29 | 28..25 | 24 | 23..22 | 21..19 | 18..17 | 16 | 15..12 | 11..10 | 9..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 011 | 0010 | 1 | 00 | 001 | 00 | 0 (L) | 0011 | 11 (opc) | Zn | Zd |

#### Encoding

```asm
BF2CVT <Zd>.H, <Zn>.B
```

#### Decode

```asl
if ((!IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME2)) ||
      !IsFeatureImplemented(FEAT_FP8)) then EndOfDecode(Decode_UNDEF);
end;
let esize : integer{} = 16;
let n : integer = UInt(Zn);
let d : integer = UInt(Zd);
let s_esize : integer{} = 8;
let d_esize : integer{} = 16;
let issrc2 : boolean = TRUE;
```

## Assembler Symbols

- **`<Zd>`**: Is the name of the destination scalable vector register, encoded in the "Zd" field.
- **`<Zn>`**: Is the name of the source scalable vector register, encoded in the "Zn" field.

## Operation

```asl
CheckFPMREnabled();
if IsFeatureImplemented(FEAT_SME2) then CheckSVEEnabled(); else CheckNonStreamingSVEEnabled(); end;
let VL : integer{} = CurrentVL();
let elements : integer = VL DIV esize;
let operand : bits(VL) = Z{}(n);
var result : bits(VL);

for e = 0 to elements-1 do
    let element : bits(esize) = operand[e*:esize];
    let res : bits(d_esize) = FP8ConvertBF(element[s_esize-1:0], issrc2, FPCR(), FPMR());
    result[e*:esize] = ZeroExtend{esize}(res);
end;

Z{VL}(d) = result;
```
