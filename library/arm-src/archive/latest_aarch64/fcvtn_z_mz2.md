# FCVTN (FP32 to FP16) — Multi-vector single-precision convert to interleaved half-precision

[Archive index](../README.md) · [SME instructions](mortlachindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/fcvtn_z_mz2.html)

This instruction converts each element of the two source vectors from single-precision to half-precision floating-point, and places the two-way interleaved results in the half-width destination elements.

This instruction follows SME2 floating-point numerical behaviors corresponding to instructions that place their results in one or more SVE Z vectors.

This instruction is unpredicated.

### SME2 class (FEAT_SME2)

| 31 | 30..29 | 28..25 | 24 | 23 | 22 | 21 | 20..18 | 17..16 | 15..10 | 9..6 | 5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 10 | 0000 | 1 | 0 | 0 (op) | 1 | 000 | 00 | 111000 | Zn | 1 (N) | Zd |

#### Encoding

```asm
FCVTN <Zd>.H, { <Zn1>.S-<Zn2>.S }
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
let n : integer = UInt(Zn::'0');
let d : integer = UInt(Zd);
```

## Assembler Symbols

- **`<Zd>`**: Is the name of the destination scalable vector register, encoded in the "Zd" field.
- **`<Zn1>`**: Is the name of the first scalable vector register of the source multi-vector group, encoded as "Zn" times 2.
- **`<Zn2>`**: Is the name of the second scalable vector register of the source multi-vector group, encoded as "Zn" times 2 plus 1.

## Operation

```asl
CheckStreamingSVEEnabled();
let VL : integer{} = CurrentVL();
let elements : integer = VL DIV 32;
var result : bits(VL);

let operand1 : bits(VL) = Z{VL}(n+0);
let operand2 : bits(VL) = Z{VL}(n+1);
for e = 0 to elements-1 do
    let element1 : bits(32) = operand1[e*:32];
    let element2 : bits(32) = operand2[e*:32];
    let res1 : bits(16) = FPConvertSVE{16, 32}(element1, FPCR());
    let res2 : bits(16) = FPConvertSVE{16, 32}(element2, FPCR());
    result[(2*e + 0)*:16] = res1;
    result[(2*e + 1)*:16] = res2;
end;
Z{VL}(d) = result;
```
