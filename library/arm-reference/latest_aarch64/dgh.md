# DGH — Data gathering hint

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/dgh.html)

This instruction is a hint instruction that indicates that it is not expected to be performance optimal to merge memory accesses with Normal Non-cacheable or Device-GRE attributes appearing in program order before the hint instruction with any memory accesses appearing after the hint instruction into a single memory transaction on an interconnect.

### System class (FEAT_DGH)

| 31..29 | 28..26 | 25..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- |
| 110 | 101 | 01000000110010 | 0000 (CRm) | 110 (op2) | 11111 |

#### Encoding

```asm
DGH
```

#### Decode

```asl
if !IsFeatureImplemented(FEAT_DGH) then EndOfDecode(Decode_NOP); end;
```

## Operation

```asl
Hint_DGH();
```
