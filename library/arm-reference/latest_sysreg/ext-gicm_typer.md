# GICM_TYPER — Distributor MSI Type Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicm_typer.html)

Provides information about what features the GIC implementation supports.

### Configuration

This register is available in all configurations of the GIC. When [GICD_CTLR](ext-gicd_ctlr.md).DS==0, this register is Common.

### Attributes

GICM_TYPER is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | Valid |
| `[30]` | CLR |
| `[29]` | SR |
| `[28:16]` | INTID |
| `[15:11]` | RES0 |
| `[10:0]` | NumSPIs |

#### Valid, bit [31]

Reports whether GICM_TYPER content is valid.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Valid | Meaning |
| --- | --- |
| 0b0 | GICM_TYPER reports no information on the capabilities of the GICM frame, all other fields are **RES0**. |
| 0b1 | GICM_TYPER reports information on capabilities of GICM frame. |

Access to this field is **RO**.

#### CLR, bit [30]

Reports whether MSI clear registers are supported.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CLR | Meaning |
| --- | --- |
| 0b0 | MSI clear registers not implemented. |
| 0b1 | MSI clear registers implemented. |

Access to this field is **RO**.

#### SR, bit [29]

Reports whether Secure aliases of MSI registers are supported.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SR | Meaning |
| --- | --- |
| 0b0 | Secure aliases of MSI registers not implemented. |
| 0b1 | Secure aliases of MSI registers implemented. |

Access to this field is **RO**.

#### INTID, bits [28:16]

INTID of the first SPI assigned to this GICM frame.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Bits [15:11]

Reserved, **RES0**.

#### NumSPIs, bits [10:0]

Number of SPIs assigned to this GICM frame.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Accessing GICM_TYPER

#### GICM_TYPER can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Distributor | MSI_base | `0x0004` | GICM_TYPER |

Accesses to this register are **RO**.
