# CLREX — Clear exclusive

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/clrex.html)

This instruction clears the local monitor of the executing PE.

| 31..29 | 28..26 | 25..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- |
| 110 | 101 | 01000000110011 | CRm | 010 (op2) | 11111 (Rt) |

#### Encoding

```asm
CLREX {#<imm>}
```

#### Decode

```asl
// CRm field is ignored
```

## Assembler Symbols

- **`<imm>`**: Is an optional 4-bit unsigned immediate, in the range 0 to 15, defaulting to 15 and encoded in the "CRm" field.

## Operation

```asl
ClearExclusiveLocal(ProcessorID());
```
