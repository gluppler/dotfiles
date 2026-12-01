# SEVL — Send event local

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/sevl.html)

This instruction is a hint instruction that causes an event to be signaled locally without requiring the event to be signaled to other PEs in the multiprocessor system. It can prime a wait-loop that starts with a `WFE` instruction.

| 31..29 | 28..26 | 25..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- |
| 110 | 101 | 01000000110010 | 0000 (CRm) | 101 (op2) | 11111 |

#### Encoding

```asm
SEVL
```

#### Decode

```asl
// Empty.
```

## Operation

```asl
SendEventLocal();
```
