# GCSPOPX — Guarded Control Stack pop exception return record

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/gcspopx_sys.html)

This instruction loads an exception return record from the location indicated by the current GCS pointer register, checks that the record is an exception return record, and increments the pointer by the size of a Guarded Control Stack exception return record.

For more information, see GCSPOPX, Guarded Control Stack Pop exception return record.

This is an alias of [SYS](sys.md). This means:

- The encodings in this description are named to match the encodings of [SYS](sys.md).
- The description of [SYS](sys.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### System class (FEAT_GCS)

| 31..29 | 28..26 | 25..22 | 21 | 20..19 | 18..16 | 15..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 110 | 101 | 0100 | 0 (L) | 01 | 000 (op1) | 0111 (CRn) | 0111 (CRm) | 110 (op2) | Rt |

#### Encoding

```asm
GCSPOPX
```

*is equivalent to*

```asm
SYS #0, C7, C7, #6{, <Xt>}
```

*and is always the preferred disassembly.*

### Operation

The description of [SYS](sys.md) gives the operational pseudocode for this instruction.
