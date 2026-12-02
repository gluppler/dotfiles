# GICD_CLRSPI_NSR — Clear Non-secure SPI Pending Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicd_clrspi_nsr.html)

Removes the pending state from a valid SPI if permitted by the Security state of the access and the [GICD_NSACR\<n\>](ext-gicd_nsacrn.md) value for that SPI.

A write to this register changes the state of a pending SPI to inactive, and the state of an active and pending SPI to active.

### Configuration

If [GICD_TYPER](ext-gicd_typer.md).MBIS == 0, this register is reserved.

When [GICD_CTLR](ext-gicd_ctlr.md).DS == 1, this register provides functionality for all SPIs.

### Attributes

GICD_CLRSPI_NSR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:13]` | RES0 |
| `[12:0]` | INTID |

#### Bits [31:13]

Reserved, **RES0**.

#### INTID, bits [12:0]

The INTID of the SPI.

#### Additional information

The function of this register depends on whether the targeted SPI is configured to be an edge-triggered or level-sensitive interrupt:

- For an edge-triggered interrupt, a write to [GICD_SETSPI_NSR](ext-gicd_setspi_nsr.md) or [GICD_SETSPI_SR](ext-gicd_setspi_sr.md) adds the pending state to the targeted interrupt. It will stop being pending on activation, or if the pending state is removed by a write to GICD_CLRSPI_NSR, [GICD_CLRSPI_SR](ext-gicd_clrspi_sr.md), or [GICD_ICPENDR\<n\>](ext-gicd_icpendrn.md).
- For a level-sensitive interrupt, a write to [GICD_SETSPI_NSR](ext-gicd_setspi_nsr.md) or [GICD_SETSPI_SR](ext-gicd_setspi_sr.md) adds the pending state to the targeted interrupt. It will remain pending until it is deasserted by a write to GICD_CLRSPI_NSR or [GICD_CLRSPI_SR](ext-gicd_clrspi_sr.md). If the interrupt is activated between having the pending state added and being deactivated, then the interrupt will be active and pending.

## Accessing GICD_CLRSPI_NSR

Writes to this register have no effect if:

- The value written specifies a Secure SPI, the value is written by a Non-secure access, and the value of the corresponding [GICD_NSACR\<n\>](ext-gicd_nsacrn.md) register is less than `0b10`.
- The value written specifies an invalid SPI.
- The SPI is not pending.

16-bit accesses to bits [15:0] of this register must be supported.

> A Secure access to this register can clear the pending state of any valid SPI.

#### GICD_CLRSPI_NSR can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Distributor | Dist_base | `0x0048` | GICD_CLRSPI_NSR |

Accesses to this register are **WO**.
