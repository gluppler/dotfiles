# SETFFR — Initialize the first-fault register to all true

[Archive index](../README.md) · [SVE instructions](sveindex.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/setffr_f.html)

This instruction initializes the first-fault register (FFR) to all true prior to a sequence of first-fault or non-fault loads. This instruction is unpredicated.

This instruction is illegal when executed in Streaming SVE mode, unless FEAT_SME_FA64 is implemented and enabled.

### SVE class (FEAT_SVE)

| 31..29 | 28..25 | 24 | 23..22 | 21..19 | 18 | 17..16 | 15..12 | 11..9 | 8..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 001 | 0010 | 1 | 00 (opc) | 101 | 1 | 00 | 1001 | 000 | 0000 | 00000 |

#### Encoding

```asm
SETFFR
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SVE) then EndOfDecode(Decode_UNDEF); end;
```

## Operation

```asl
CheckNonStreamingSVEEnabled();
let VL : integer{} = CurrentVL();
let PL : integer{} = VL DIV 8;
FFR{PL}() = Ones{PL};
```
