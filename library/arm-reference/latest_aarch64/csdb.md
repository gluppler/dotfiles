# CSDB — Consumption of speculative data barrier

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/csdb.html)

This instruction is a memory barrier that controls speculative execution arising from data value prediction. For more information and details of the semantics, see *Consumption of Speculative Data Barrier (CSDB)*.

| 31..29 | 28..26 | 25..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- |
| 110 | 101 | 01000000110010 | 0010 (CRm) | 100 (op2) | 11111 |

#### Encoding

```asm
CSDB
```

#### Decode

```asl
// Empty.
```

## Operation

```asl
ConsumptionOfSpeculativeDataBarrier();
```
