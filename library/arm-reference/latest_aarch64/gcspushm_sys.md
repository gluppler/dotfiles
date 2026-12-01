# GCSPUSHM — Guarded Control Stack push

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/gcspushm_sys.html)

This instruction decrements the current GCS pointer register by the size of a GCS procedure return record and stores an entry to the Guarded Control Stack.

For more information, see GCSPUSHM, Guarded Control Stack Push.

This is an alias of [SYS](sys.md). This means:

- The encodings in this description are named to match the encodings of [SYS](sys.md).
- The description of [SYS](sys.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### System class (FEAT_GCS)

| 31..29 | 28..26 | 25..22 | 21 | 20..19 | 18..16 | 15..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 110 | 101 | 0100 | 0 (L) | 01 | 011 (op1) | 0111 (CRn) | 0111 (CRm) | 000 (op2) | Rt |

#### Encoding

```asm
GCSPUSHM <Xt>
```

*is equivalent to*

```asm
SYS #3, C7, C7, #0, <Xt>
```

*and is always the preferred disassembly.*

## Assembler Symbols

- **`<Xt>`**: Is the 64-bit name of the general-purpose source register, encoded in the "Rt" field.

### Operation

The description of [SYS](sys.md) gives the operational pseudocode for this instruction.
