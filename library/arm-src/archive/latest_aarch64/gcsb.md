# GCSB — Guarded Control Stack barrier

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/gcsb.html)

This instruction generates a GCSB effect.

If *FEAT_GCS* is not implemented, this instruction executes as a `NOP`.

### System class (FEAT_GCS)

| 31..29 | 28..26 | 25..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- |
| 110 | 101 | 01000000110010 | 0010 (CRm) | 011 (op2) | 11111 |

#### Encoding

```asm
GCSB DSYNC
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_GCS) then EndOfDecode(Decode_NOP); end;
```

## Operation

```asl
GCSSynchronizationBarrier();
```
