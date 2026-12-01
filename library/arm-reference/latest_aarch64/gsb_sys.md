# GSB — Generic Interrupt Controller synchronization barrier

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/gsb_sys.html)

This instruction provides explicit synchronization mechanisms for GIC and GICR System instructions.

This is an alias of [SYS](sys.md). This means:

- The encodings in this description are named to match the encodings of [SYS](sys.md).
- The description of [SYS](sys.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### System class (FEAT_GCIE)

| 31..29 | 28..26 | 25..22 | 21 | 20..19 | 18..16 | 15..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 110 | 101 | 0100 | 0 (L) | 01 | 000 (op1) | 1100 (CRn) | 0000 (CRm) | op2 | Rt |

#### Encoding

```asm
GSB <gsb_op>
```

*is equivalent to*

```asm
SYS #0, C12, C0, #<op2>{, <Xt>}
```

*and is the preferred disassembly when `SysOp('000', '1100', '0000', op2) == Sys_GSB`.*

## Assembler Symbols

- **`<gsb_op>`**: Is a GSB operation name, as listed for the GSB system instruction group, encoded in "op2":

  | op2 | \<gsb_op\> | Description |
  | --- | --- | --- |
  | 000 | SYS | For more information, see GSB SYS. |
  | 001 | ACK | For more information, see GSB ACK. |

### Operation

The description of [SYS](sys.md) gives the operational pseudocode for this instruction.
