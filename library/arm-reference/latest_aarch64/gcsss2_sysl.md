# GCSSS2 — Guarded Control Stack switch stack 2

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/gcsss2_sysl.html)

This instruction validates that the most recent entry of the Guarded Control Stack being switched to contains an In-progress GCS cap record, stores a Valid GCS cap record to the Guarded Control Stack that is being switched from, and sets Xt to the Guarded Control Stack pointer that is being switched from.

For more information, see GCSSS2, Guarded Control Stack Switch Stack 2.

This is an alias of [SYSL](sysl.md). This means:

- The encodings in this description are named to match the encodings of [SYSL](sysl.md).
- The description of [SYSL](sysl.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### System class (FEAT_GCS)

| 31..29 | 28..26 | 25..22 | 21 | 20..19 | 18..16 | 15..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 110 | 101 | 0100 | 1 (L) | 01 | 011 (op1) | 0111 (CRn) | 0111 (CRm) | 011 (op2) | Rt |

#### Encoding

```asm
GCSSS2 <Xt>
```

*is equivalent to*

```asm
SYSL <Xt>, #3, C7, C7, #3
```

*and is always the preferred disassembly.*

## Assembler Symbols

- **`<Xt>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rt" field.

### Operation

The description of [SYSL](sysl.md) gives the operational pseudocode for this instruction.
