# FCVTNB — Single-precision convert to interleaved 8-bit floating-point (bottom)

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/fcvtnb_z8_mz2.html)

This instruction converts each single-precision element of the pair of source vectors to 8-bit floating-point while scaling the value by 2<sup>SInt(FPMR.NSCALE)</sup>, and places the two-way interleaved results in the corresponding even-numbered 8-bit elements of the destination vector, zeroing the odd-numbered elements. The 8-bit floating-point encoding format is selected by FPMR.F8D.

This instruction is unpredicated.

### SVE2 class ((FEAT_SVE2 || FEAT_SME2) && FEAT_FP8)

| 31..29 | 28..25 | 24 | 23..22 | 21..19 | 18..16 | 15..12 | 11 | 10 | 9..6 | 5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 011 | 0010 | 1 | 00 | 001 | 010 | 0011 | 0 (T) | 1 | Zn | 0 | Zd |

#### Encoding

```asm
FCVTNB <Zd>.B, { <Zn1>.S-<Zn2>.S }
```

#### Decode

```asl
if ((!IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME2)) ||
      !IsFeatureImplemented(FEAT_FP8)) then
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
if IsFeatureImplemented(FEAT_SME2) then
    CheckSVEEnabled();
else
    CheckNonStreamingSVEEnabled();
end;
let VL : integer{} = CurrentVL();
let elements : integer = VL DIV 32;
var result : bits(VL);

let operand1 : bits(VL) = Z{VL}(n+0);
let operand2 : bits(VL) = Z{VL}(n+1);
for e = 0 to elements-1 do
    let element1 : bits(32) = operand1[e*:32];
    let element2 : bits(32) = operand2[e*:32];
    let res1 : bits(8) = FPConvertFP8{8, 32}(element1, FPCR(), FPMR());
    let res2 : bits(8) = FPConvertFP8{8, 32}(element2, FPCR(), FPMR());
    result[(2*e + 0)*:16] = ZeroExtend{16}(res1);
    result[(2*e + 1)*:16] = ZeroExtend{16}(res2);
end;
Z{VL}(d) = result;
```
