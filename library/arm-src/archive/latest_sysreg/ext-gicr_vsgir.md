# GICR_VSGIR — Redistributor virtual SGI pending state request register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicr_vsgir.html)

Requests the pending state of virtual SGIs for a specified vPE.

### Configuration

This register is present only when GICv4.1 is implemented. Otherwise, direct accesses to GICR_VSGIR are **RES0**.

A copy of this register is provided for each Redistributor.

### Attributes

GICR_VSGIR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:16]` | RES0 |
| `[15:0]` | vPEID |

#### Bits [31:16]

Reserved, **RES0**.

#### vPEID, bits [15:0]

ID of target vPE

Writing this field is **CONSTRAINED UNPREDICTABLE** when [GICR_VSGIPENDR](ext-gicr_vsgipendr.md).Busy == 1, with either the write ignored or a new query started.

Writing a value greater than the configured vPEID width behavior is **CONSTRAINED UNPREDICTABLE**, with either:

- vPEID is treated as having an **UNKNOWN** valid value.
- The write is ignored.

The size of this field is **IMPLEMENTATION DEFINED**, and is specified by the [GICD_TYPER2](ext-gicd_typer2.md).VIL and [GICD_TYPER2](ext-gicd_typer2.md).VID fields. Unimplemented bits are **RES0**.

## Accessing GICR_VSGIR

#### GICR_VSGIR can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Redistributor | VLPI_base | `0x0080` | GICR_VSGIR |

Accesses to this register are **WO**.
