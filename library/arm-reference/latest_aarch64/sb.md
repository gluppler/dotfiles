# SB — Speculation barrier

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/sb.html)

This instruction is a barrier that controls speculation. For more information and details of the semantics, see *Speculation Barrier (SB)*.

### System class (FEAT_SB)

| 31..29 | 28..26 | 25..12 | 11..8 | 7 | 6..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- |
| 110 | 101 | 01000000110011 | (0)(0)(0)(0) (CRm) | 1 | 11 (opc) | 11111 (Rt) |

#### Encoding

```asm
SB
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_SB) then EndOfDecode(Decode_UNDEF); end;
```

## Operation

```asl
SpeculationBarrier();
```
