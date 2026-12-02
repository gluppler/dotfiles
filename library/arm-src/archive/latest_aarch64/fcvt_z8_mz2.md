# FCVT (narrowing, FP16 to FP8) — Multi-vector half-precision convert to 8-bit floating-point

[Archive index](../README.md) · [SME instructions](mortlachindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/fcvt_z8_mz2.html)

This instruction converts each half-precision element of the two source vectors to 8-bit floating-point while scaling the value by 2<sup>SInt(FPMR.NSCALE[4:0])</sup>, and places the results in the half-width elements of the destination vector. The 8-bit floating-point encoding format is selected by FPMR.F8D.

This instruction is unpredicated.

### SME2 class (FEAT_SME2 && FEAT_FP8)

| 31 | 30..29 | 28..25 | 24 | 23 | 22 | 21 | 20..18 | 17..16 | 15..10 | 9..6 | 5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 1 | 0 | 0 (op) | 1 | 001 | 00 | 111000 | Zn | 0 | Zd |

#### Encoding

```asm
FCVT <Zd>.B, { <Zn1>.H-<Zn2>.H }
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2) || !IsFeatureImplemented(FEAT_FP8) then
    EndOfDecode(Decode_UNDEF);
end;
let n : integer = UInt(Zn::'0');
let d : integer = UInt(Zd);
```

## Assembler Symbols

- **`<Zd>`**: Is the name of the destination scalable vector register, encoded in the "Zd" field.
- **`<Zn1>`**: Is the name of the first scalable vector register of the source multi-vector group, encoded as "Zn" times 2.
- **`<Zn2>`**: Is the name of the second scalable vector register of the source multi-vector group, encoded as "Zn" times 2 plus 1.

## Operation

```asl
CheckFPMREnabled();
CheckStreamingSVEEnabled();
let VL : integer{} = CurrentVL();
let elements : integer = VL DIV 16;
var result : bits(VL);

let operand1 : bits(VL) = Z{VL}(n+0);
let operand2 : bits(VL) = Z{VL}(n+1);
for e = 0 to elements-1 do
    let element1 : bits(16) = operand1[e*:16];
    let element2 : bits(16) = operand2[e*:16];
    result[(0*elements + e)*:8] = FPConvertFP8{8, 16}(element1, FPCR(), FPMR());
    result[(1*elements + e)*:8] = FPConvertFP8{8, 16}(element2, FPCR(), FPMR());
end;
Z{VL}(d) = result;
```
