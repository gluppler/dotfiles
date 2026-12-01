# GICR_MPAMIDR — Redistributor MPAM features register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicr_mpamidr.html)

Reports the maximum support PARTID and PMG values.

### Configuration

This register is present only when GICv3.1 is implemented. Otherwise, direct accesses to GICR_MPAMIDR are **RES0**.

A copy of this register is provided for each Redistributor.

When [GICR_TYPER](ext-gicr_typer.md).MPAM==0, this register is **RES0**.

### Attributes

GICR_MPAMIDR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:24]` | RES0 |
| `[23:16]` | PMGmax |
| `[15:0]` | PARTIDmax |

#### Bits [31:24]

Reserved, **RES0**.

#### PMGmax, bits [23:16]

Maximum PMG value supported.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### PARTIDmax, bits [15:0]

Maximum PARTID value supported.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Accessing GICR_MPAMIDR

#### GICR_MPAMIDR can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Redistributor | RD_base | `0x0018` | GICR_MPAMIDR |

Accesses to this register are **RO**.
