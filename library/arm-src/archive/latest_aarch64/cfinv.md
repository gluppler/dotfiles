# CFINV — Invert carry flag

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/cfinv.html)

This instruction inverts the value of the PSTATE.C flag.

### System class (FEAT_FlagM)

| 31..29 | 28..26 | 25..19 | 18..16 | 15..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 110 | 101 | 0100000 | 000 (op1) | 0100 | (0)(0)(0)(0) (CRm) | 000 (op2) | 11111 (Rt) |

#### Encoding

```asm
CFINV
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_FlagM) then EndOfDecode(Decode_UNDEF); end;
```

## Operation

```asl
PSTATE.C = NOT PSTATE.C;
```

## Operational information

This instruction is a data-independent-time instruction as described in *About PSTATE.DIT*.
