# BRB — Branch record buffer

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/brb_sys.html)

For more information, see *op0 == 0b01, cache maintenance, TLB maintenance, address translation, prediction restriction, BRBE, Trace Extension, Guarded Control Stack, and FEAT_RME_GPC3 instructions*.

This is an alias of [SYS](sys.md). This means:

- The encodings in this description are named to match the encodings of [SYS](sys.md).
- The description of [SYS](sys.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### System class (FEAT_BRBE)

| 31..29 | 28..26 | 25..22 | 21 | 20..19 | 18..16 | 15..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 110 | 101 | 0100 | 0 (L) | 01 | 001 (op1) | 0111 (CRn) | 0010 (CRm) | op2 | Rt |

#### Encoding

```asm
BRB <brb_op>
```

*is equivalent to*

```asm
SYS #1, C7, C2, #<op2>{, <Xt>}
```

*and is the preferred disassembly when `SysOp('001', '0111', '0010', op2) == Sys_BRB`.*

## Assembler Symbols

- **`<brb_op>`**: Is a BRB operation name, as listed for the BRB system instruction group, encoded in "op2":

  | op2 | \<brb_op\> | Architectural Feature | Description |
  | --- | --- | --- | --- |
  | 100 | IALL | FEAT_BRBE | For more information, see BRB IALL. |
  | 101 | INJ | FEAT_BRBE | For more information, see BRB INJ. |

### Operation

The description of [SYS](sys.md) gives the operational pseudocode for this instruction.
