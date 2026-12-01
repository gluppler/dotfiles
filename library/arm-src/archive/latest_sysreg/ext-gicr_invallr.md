# GICR_INVALLR — Redistributor Invalidate All Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicr_invallr.html)

Invalidates any cached configuration data of all LPIs, causing the GIC to reload the interrupt configuration from the appropriate LPI Configuration table.

### Configuration

A copy of this register is provided for each Redistributor.

### Attributes

GICR_INVALLR is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | V |
| `[62:48]` | RES0 |
| `[47:32]` | vPEID |
| `[31:0]` | RES0 |

#### V, bit [63] when GICv4.1 is implemented

Indicates whether the INTID is virtual or physical.

| V | Meaning |
| --- | --- |
| 0b0 | Invalidate is for a physical INTID. |
| 0b1 | Invalidate is for a virtual INTID. |

#### Otherwise

Reserved, **RES0**.

#### Bits [62:48]

Reserved, **RES0**.

#### vPEID, bits [47:32] when GICv4.1 is implemented

When GICR_INVLPIR.V == 0, this field is **RES0**

When GICR_INVLPIR.V == 1, this field is the target vPEID of the invalidate.

> The size of this field is **IMPLEMENTATION DEFINED**, and is specified by the [GICD_TYPER2](ext-gicd_typer2.md).VIL and [GICD_TYPER2](ext-gicd_typer2.md).VID fields. Unimplemented bits are **RES0**.

#### Otherwise

Reserved, **RES0**.

#### Bits [31:0]

Reserved, **RES0**.

#### Additional information

> If any LPI has been forwarded to the PE and a valid write to GICR_INVALLR is received, the Redistributor must ensure it reloads its properties from memory. This has no effect on the forwarded LPI if it has already been activated.

## Accessing GICR_INVALLR

This register is mandatory when any of the following are true:

- [GICR_TYPER](ext-gicr_typer.md).Direct is 1.
- [GICR_CTLR](ext-gicr_ctlr.md).IR is 1.
- GICv4.1 is implemented.

Otherwise, the functionality is **IMPLEMENTATION DEFINED**.

Writes to this register have no effect if no physical LPIs are currently stored in the local Redistributor cache.

#### GICR_INVALLR can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Redistributor | RD_base | `0x00B0` | GICR_INVALLR |

Accesses to this register are **WO**.
