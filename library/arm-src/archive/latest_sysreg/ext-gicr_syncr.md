# GICR_SYNCR — Redistributor Synchronize Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicr_syncr.html)

Indicates completion of register based invalidate operations.

### Configuration

A copy of this register is provided for each Redistributor.

### Attributes

GICR_SYNCR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:1]` | RES0 |
| `[0]` | Busy |

#### Bits [31:1]

Reserved, **RES0**.

#### Busy, bit [0]

Indicates completion of invalidation operations

| Busy | Meaning |
| --- | --- |
| 0b0 | No operations are in progress. |
| 0b1 | A write is in progress to one or more of the following registers:<br>• [GICR_INVLPIR](ext-gicr_invlpir.md).<br>• [GICR_INVALLR](ext-gicr_invallr.md).<br>• GICv3, [GICR_CLRLPIR](ext-gicr_clrlpir.md). |

This field tracks operations initiated on the same Redistributor.

## Accessing GICR_SYNCR

When this register is accessed, it is optional that an implementation might wait until all operations are complete before returning a value, in which case GICR_SYNCR.Busy is always 0.

This register is mandatory when any of the following are true:

- [GICR_TYPER](ext-gicr_typer.md).Direct is 1.
- [GICR_CTLR](ext-gicr_ctlr.md).IR is 1.
- GICv4.1 is implemented.

Otherwise, the functionality is **IMPLEMENTATION DEFINED**.

#### GICR_SYNCR can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Redistributor | RD_base | `0x00C0` | GICR_SYNCR |

Accesses to this register are **RO**.
