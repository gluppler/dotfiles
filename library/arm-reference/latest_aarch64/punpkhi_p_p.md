# PUNPKHI, PUNPKLO — Unpack and widen half of predicate

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/punpkhi_p_p.html)

This instruction unpacks elements from the lowest or highest half of the source predicate and places them in elements of twice their size within the destination predicate. This instruction is unpredicated.

It has encodings from 2 classes: High half and Low half

### High half class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..17 | 16 | 15..13 | 12..9 | 8..5 | 4 | 3..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 1 | 00 | 1 | 1000 | 1 (H) | 010 | 0000 | Pn | 0 | Pd |

#### Encoding

```asm
PUNPKHI <Pd>.H, <Pn>.B
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
let esize : integer{} = 16;
let n : integer = UInt(Pn);
let d : integer = UInt(Pd);
let hi : boolean = TRUE;
```

### Low half class (FEAT_SVE || FEAT_SME)

| 31..29 | 28..25 | 24 | 23..22 | 21 | 20..17 | 16 | 15..13 | 12..9 | 8..5 | 4 | 3..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0010 | 1 | 00 | 1 | 1000 | 0 (H) | 010 | 0000 | Pn | 0 | Pd |

#### Encoding

```asm
PUNPKLO <Pd>.H, <Pn>.B
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
    EndOfDecode(Decode_UNDEF);
end;
let esize : integer{} = 16;
let n : integer = UInt(Pn);
let d : integer = UInt(Pd);
let hi : boolean = FALSE;
```

## Assembler Symbols

- **`<Pd>`**: Is the name of the destination scalable predicate register, encoded in the "Pd" field.
- **`<Pn>`**: Is the name of the source scalable predicate register, encoded in the "Pn" field.

## Operation

```asl
CheckSVEEnabled();
let VL : integer{} = CurrentVL();
let PL : integer{} = VL DIV 8;
let elements : integer = VL DIV esize;
let operand : bits(PL) = P{}(n);
var result : bits(PL);
let psize : integer{} = esize DIV 8;

for e = 0 to elements-1 do
    let pbit : bit = PredicateElement{PL}(operand, if hi then e + elements else e, esize DIV 2);
    result[e*:psize] = ZeroExtend{psize}(pbit);
end;

P{PL}(d) = result;
```
