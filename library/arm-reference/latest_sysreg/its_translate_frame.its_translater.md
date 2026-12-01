# ITS_TRANSLATER — ITS Translate Event Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/its_translate_frame.its_translater.html)

ITS Translate Event Register.

A write to this register generates a SET_EDGE event for the DeviceID of the agent writing to the register and the EventID specified as part of the write.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to ITS_TRANSLATER are **RAZ/WI**.

### Attributes

ITS_TRANSLATER is a 32-bit register.

This register is part of the [ITS_TRANSLATE_FRAME](its_translate_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | EVENT_ID |

#### EVENT_ID, bits [31:0]

The EventID to translate.

## Access Instructions

This register is write-only.

16-bit access to bits [15:0] of this register must be supported. When this register is written by a 16-bit transaction, bits [31:16] are written as zero.

Implementations must ensure that a unique DeviceID is provided for each requesting device, and the DeviceID is presented to the ITS when a write to this register occurs in a manner that cannot be spoofed by any agent capable of performing writes.

Writes to this register are ignored if the ITS Domain is not enabled.

See 'Interrupt translation service (ITS)' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 5 (ARM IHI 111701) for more information about ordering and completion requirements for writes to this register.

Accesses to this register use the following encodings:

Accessible at offset `0x0000` from ITS_TRANSLATE_FRAME

Accesses to this register are **WO**.
