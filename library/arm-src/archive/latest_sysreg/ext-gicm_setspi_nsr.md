# GICM_SETSPI_NSR — Set Non-secure SPI Pending Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicm_setspi_nsr.html)

Adds the pending state to a valid SPI if permitted by the Security state of the access and the [GICD_NSACR\<n\>](ext-gicd_nsacrn.md) value for that SPI.

A write to this register changes the state of an inactive SPI to pending, and the state of an active SPI to active and pending.

### Configuration

When [GICD_CTLR](ext-gicd_ctlr.md).DS==1, this register provides functionality for all SPIs.

### Attributes

GICM_SETSPI_NSR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:13]` | RES0 |
| `[12:0]` | INTID |

#### Bits [31:13]

Reserved, **RES0**.

#### INTID, bits [12:0]

This field is an alias of [GICD_SETSPI_NSR](ext-gicd_setspi_nsr.md).

## Accessing GICM_SETSPI_NSR

Writes to this register have no effect if:

- The value written specifies a Secure SPI, the value is written by a Non-secure access, and the value of the corresponding [GICD_NSACR\<n\>](ext-gicd_nsacrn.md) register is 0.
- The value written specifies an invalid SPI.
- The SPI is already pending.

16-bit accesses to bits [15:0] of this register must be supported.

> A Secure access to this register can set the pending state of any valid SPI.

#### GICM_SETSPI_NSR can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Distributor | MSI_base | `0x0040` | GICM_SETSPI_NSR |

Accesses to this register are **WO**.
