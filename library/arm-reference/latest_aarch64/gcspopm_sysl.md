# GCSPOPM — Guarded Control Stack pop

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/gcspopm_sysl.html)

This instruction loads the 64-bit doubleword that is pointed to by the current GCS pointer register, writes it to the destination register, and increments the current GCS pointer register by the size of a GCS procedure return record.

For more information, see GCSPOPM, Guarded Control Stack Pop.

This is an alias of [SYSL](sysl.md). This means:

- The encodings in this description are named to match the encodings of [SYSL](sysl.md).
- The description of [SYSL](sysl.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### System class (FEAT_GCS)

| 31..29 | 28..26 | 25..22 | 21 | 20..19 | 18..16 | 15..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 110 | 101 | 0100 | 1 (L) | 01 | 011 (op1) | 0111 (CRn) | 0111 (CRm) | 001 (op2) | Rt |

#### Encoding

```asm
GCSPOPM {<Xt>}
```

*is equivalent to*

```asm
SYSL <Xt>, #3, C7, C7, #1
```

*and is always the preferred disassembly.*

## Assembler Symbols

- **`<Xt>`**: Is the 64-bit name of the optional general-purpose destination register, encoded in the "Rt" field. Defaults to XZR if absent.

### Operation

The description of [SYSL](sysl.md) gives the operational pseudocode for this instruction.
