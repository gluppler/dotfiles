# GICM_CLRSPI_NSR — Clear Non-secure SPI Pending Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicm_clrspi_nsr.html)

Removes the pending state from a valid SPI if permitted by the Security state of the access and the [GICD_NSACR\<n\>](ext-gicd_nsacrn.md) value for that SPI.

A write to this register changes the state of a pending SPI to inactive, and the state of an active and pending SPI to active.

### Configuration

This register is present only when GICM_TYPER.CLR == '1'. Otherwise, direct accesses to GICM_CLRSPI_NSR are **RES0**.

When [GICD_CTLR](ext-gicd_ctlr.md).DS == 1, this register provides functionality for all SPIs.

### Attributes

GICM_CLRSPI_NSR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:13]` | RES0 |
| `[12:0]` | INTID |

#### Bits [31:13]

Reserved, **RES0**.

#### INTID, bits [12:0]

This field is an alias of [GICD_CLRSPI_NSR](ext-gicd_clrspi_nsr.md).

## Accessing GICM_CLRSPI_NSR

Writes to this register have no effect if:

- The value written specifies a Secure SPI, the value is written by a Non-secure access, and the value of the corresponding [GICD_NSACR\<n\>](ext-gicd_nsacrn.md) register is less than `0b10`.
- The value written specifies an invalid SPI.
- The SPI is not pending.

16-bit accesses to bits [15:0] of this register must be supported.

> A Secure access to this register can clear the pending state of any valid SPI.

#### GICM_CLRSPI_NSR can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Distributor | MSI_base | `0x0048` | GICM_CLRSPI_NSR |

Accesses to this register are **WO**.
