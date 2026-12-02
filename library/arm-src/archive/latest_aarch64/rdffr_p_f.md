# RDFFR (unpredicated) — Read the first-fault register

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/rdffr_p_f.html)

This instruction reads the first-fault register (FFR) and places the read values in the destination predicate without predication.

This instruction is illegal when executed in Streaming SVE mode, unless FEAT_SME_FA64 is implemented and enabled.

### SVE class (FEAT_SVE)

| 31..29 | 28..25 | 24 | 23 | 22 | 21..20 | 19..16 | 15..14 | 13..11 | 10..9 | 8..5 | 4 | 3..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 001 | 0010 | 1 | 0 (op) | 0 (S) | 01 | 1001 | 11 | 110 | 00 | 0000 | 0 | Pd |

#### Encoding

```asm
RDFFR <Pd>.B
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) then EndOfDecode(Decode_UNDEF); end;
let d : integer = UInt(Pd);
```

## Assembler Symbols

- **`<Pd>`**: Is the name of the destination scalable predicate register, encoded in the "Pd" field.

## Operation

```asl
CheckNonStreamingSVEEnabled();
let VL : integer{} = CurrentVL();
let PL : integer{} = VL DIV 8;
let ffr : bits(PL) = FFR{}();
P{PL}(d) = ffr;
```
