# GICR — Generic Interrupt Controller with result

[Archive index](../README.md) · [Base instructions](index.md) · [Source](https://arm.jonpalmisc.com/latest_aarch64/gicr_sysl.html)

This instruction acknowledges interrupts when FEAT_GCIE is implemented.

This is an alias of [SYSL](sysl.md). This means:

- The encodings in this description are named to match the encodings of [SYSL](sysl.md).
- The description of [SYSL](sysl.md) gives the operational pseudocode, any **constrained unpredictable** behavior, and any operational information for this instruction.

### System class (FEAT_GCIE)

| 31..29 | 28..26 | 25..22 | 21 | 20..19 | 18..16 | 15..12 | 11..8 | 7..5 | 4..0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 110 | 101 | 0100 | 1 (L) | 01 | 000 (op1) | 1100 (CRn) | 0011 (CRm) | op2 | Rt |

#### Encoding

```asm
GICR <Xt>, <gicr_op>
```

*is equivalent to*

```asm
SYSL <Xt>, #0, C12, C3, #<op2>
```

*and is the preferred disassembly when `SysLOp('000', '1100', '0011', op2) == Sysl_GICR`.*

## Assembler Symbols

- **`<Xt>`**: Is the 64-bit name of the general-purpose destination register, encoded in the "Rt" field.
- **`<gicr_op>`**: Is a GICR operation name, as listed for the GICR system instruction group, encoded in "op2":

  | op2 | \<gicr_op\> | Description |
  | --- | --- | --- |
  | 000 | CDIA | For more information, see GICR CDIA. |
  | 001 | CDNMIA | For more information, see GICR CDNMIA. |

### Operation

The description of [SYSL](sysl.md) gives the operational pseudocode for this instruction.
