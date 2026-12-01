# IRS_SYNCR — IRS Synchronize Interrupt Events Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_syncr.html)

IRS Synchronize Interrupt Events Register.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to IRS_SYNCR are **RES0**.

The effects of a write to this register are not guaranteed to have completed before [IRS_SYNC_STATUSR](irs_config_frame.irs_sync_statusr.md).IDLE is 1.

### Attributes

IRS_SYNCR is a 32-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | SYNC |
| `[30:0]` | RES0 |

#### SYNC, bit [31]

Writing 1 to this field requests synchronization of interrupt events for the IRS Domain.

Writing 0 to this field has no effect.

See 'IRS synchronization requests' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 5 (ARM IHI 111701) for more information.

| SYNC | Meaning |
| --- | --- |
| 0b0 | Ignored. |
| 0b1 | Issue synchronization request. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### Bits [30:0]

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x00C0` from IRS_CONFIG_FRAME

- When IRS_SYNC_STATUSR.IDLE == '0', accesses to this register are **WI**.
- Otherwise, accesses to this register are **WO**.
