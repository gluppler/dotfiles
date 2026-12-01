# SEV — Send event

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/sev.html)

This instruction is a hint instruction that causes an event to be signaled to all PEs in the multiprocessor system. For more information, see *Wait for Event mechanism and Send event*.

| 31..29 | 28..26 | 25..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- |
| 110 | 101 | 01000000110010 | 0000 (CRm) | 100 (op2) | 11111 |

#### Encoding

```asm
SEV
```

#### Decode

```asl
// Empty.
```

## Operation

```asl
SendEvent();
```
