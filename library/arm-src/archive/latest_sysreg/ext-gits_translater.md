# GITS_TRANSLATER — ITS Translation Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gits_translater.html)

Written by a requesting Device to signal an interrupt for translation by the ITS.

### Configuration

This register is at the same offset as [GICD_SETSPI_NSR](ext-gicd_setspi_nsr.md) in the Distributor, and is at the same offset as [GICR_SETLPIR](ext-gicr_setlpir.md) in the Redistributor.

### Attributes

GITS_TRANSLATER is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | EventID |

#### EventID, bits [31:0]

An identifier corresponding to the interrupt to be translated.

> The size of the EventID is DeviceID specific, and set when the DeviceID is mapped to an ITT (using MAPD).

The number of EventID bits implemented is reported by [GITS_TYPER](ext-gits_typer.md).ID_bits. If a write specifies nonzero identifiers bits outside this range behavior is a **CONSTRAINED UNPREDICTABLE** choice between:

- Nonzero identifier bits outside the supported range are ignored.
- The write is ignored.

#### Additional information

The DeviceID presented to an ITS is used to index a device table. The device table maps the DeviceID to an interrupt translation table for that device.

## Accessing GITS_TRANSLATER

16-bit access to bits [15:0] of this register must be supported. When this register is written by a 16-bit transaction, bits [31:16] are written as zero.

Implementations must ensure that:

- A unique DeviceID is provided for each requesting device, and the DeviceID is presented to the ITS when a write to this register occurs in a manner that cannot be spoofed by any agent capable of performing writes.
- The DeviceID presented corresponds to the DeviceID field in the ITS commands.

Writes to this register are ignored if any of the following are true:

- [GITS_CTLR](ext-gits_ctlr.md).Enabled == 0.
- The presented DeviceID is not mapped to an Interrupt Translation Table.
- The DeviceID is larger than the supported size.
- The DeviceID is mapped to an Interrupt Translation Table, but the EventID is outside the range specified by MAPD.
- The EventID is mapped to an Interrupt Translation Table and the EventID is within the range specified by MAPD, but the EventID is unmapped.

Translation requests that result from writes to this register are subject to certain ordering rules. For more information, see 'Ordering of translations with the output to ITS commands' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 3.0 and version 4.0 (ARM IHI 0069).

#### GITS_TRANSLATER can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| GIC ITS translation | `0x0040` | GITS_TRANSLATER |

Accesses to this register are **WO**.
