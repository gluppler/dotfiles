# SMSTART — Enable access to Streaming SVE mode and SME architectural state

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/smstart_msr_imm.html)

This instruction enables access to Streaming SVE mode and SME architectural state.

SMSTART enters Streaming SVE mode, and enables the SME ZA storage.

SMSTART SM enters Streaming SVE mode, but does not enable the SME ZA storage.

SMSTART ZA enables the SME ZA storage, but does not cause an entry to Streaming SVE mode.

This is an alias of [MSR (immediate)](msr_imm.md). This means:

- The encodings in this description are named to match the encodings of [MSR (immediate)](msr_imm.md).
- The description of [MSR (immediate)](msr_imm.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### System class (FEAT_SME)

| 31..29 | 28..26 | 25..19 | 18..16 | 15..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 110 | 101 | 0100000 | 011 (op1) | 0100 | 0xx1 (CRm) | 011 (op2) | 11111 (Rt) |

#### Encoding

```asm
SMSTART {<option>}
```

*is equivalent to*

```asm
MSR <pstatefield>, #1
```

*and is always the preferred disassembly.*

## Assembler Symbols

- **`<option>`**: Is an optional mode, encoded in "CRm[2:1]":

  | CRm[2:1] | \<option\> | Description |
  | --- | --- | --- |
  | 00 | RESERVED |  |
  | 01 | SM | Maps to \<pstatefield\> SVCRSM. |
  | 10 | ZA | Maps to \<pstatefield\> SVCRZA. |
  | 11 | [absent] | Maps to \<pstatefield\> SVCRSMZA. |

### Operation

The description of [MSR (immediate)](msr_imm.md) gives the operational pseudocode for this instruction.
