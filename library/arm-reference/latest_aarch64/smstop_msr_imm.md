# SMSTOP — Disable access to Streaming SVE mode and SME architectural state

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/smstop_msr_imm.html)

This instruction disables access to Streaming SVE mode and SME architectural state.

SMSTOP exits Streaming SVE mode, and disables the SME ZA storage.

SMSTOP SM exits Streaming SVE mode, but does not disable the SME ZA storage.

SMSTOP ZA disables the SME ZA storage, but does not cause an exit from Streaming SVE mode.

This is an alias of [MSR (immediate)](msr_imm.md). This means:

- The encodings in this description are named to match the encodings of [MSR (immediate)](msr_imm.md).
- The description of [MSR (immediate)](msr_imm.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### System class (FEAT_SME)

| 31..29 | 28..26 | 25..19 | 18..16 | 15..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 110 | 101 | 0100000 | 011 (op1) | 0100 | 0xx0 (CRm) | 011 (op2) | 11111 (Rt) |

#### Encoding

```asm
SMSTOP {<option>}
```

*is equivalent to*

```asm
MSR <pstatefield>, #0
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
