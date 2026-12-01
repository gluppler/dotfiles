# ITS_SYNCR — ITS Synchronize Translation Events Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/its_config_frame.its_syncr.html)

ITS Synchronize Translation Events Register.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to ITS_SYNCR are **RES0**.

The effects of a write to this register are not guaranteed to have completed before [ITS_SYNC_STATUSR](its_config_frame.its_sync_statusr.md).IDLE is 1.

### Attributes

ITS_SYNCR is a 64-bit register.

This register is part of the [ITS_CONFIG_FRAME](its_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | SYNC |
| `[62:33]` | RES0 |
| `[32]` | SYNCALL |
| `[31:0]` | DEVICE_ID |

#### SYNC, bit [63]

A synchronization request applies to the following Accepted events:

- Events that are generated from an IWB.
- Events that are generated from a system peripheral using an **IMPLEMENTATION DEFINED** mechanism.
- Events that are generated as a result of a write to [ITS_GEN_EVENTR](its_config_frame.its_gen_eventr.md).
- Events that are generated as a result of a write to a register in an ITS translate register frame associated with the ITS Domain.

Writing 0 to this field has no effect.

| SYNC | Meaning |
| --- | --- |
| 0b0 | The write is IGNORED. |
| 0b1 | The write issues a synchronization request to the ITS Domain. |

See 'ITS synchronization requests' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 5 (ARM IHI 111701) for more information.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### Bits [62:33]

Reserved, **RES0**.

#### SYNCALL, bit [32]

Whether a synchronization request issued by writing 1 to SYNC applies to all Accepted ITS events or is only required to apply to those with specified DeviceID.

| SYNCALL | Meaning |
| --- | --- |
| 0b0 | Synchronize only events for the specified DeviceID. |
| 0b1 | Synchronize all events for the ITS Domain. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### DEVICE_ID, bits [31:0]

An ITS synchronization request synchronized all Accepted ITS events with the specified DeviceID.

When SYNCALL is 1, this field is IGNORED.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0140` from ITS_CONFIG_FRAME

- When ITS_CR0.[IDLE,ITSEN] != '11' or ITS_SYNC_STATUSR.IDLE != '1', accesses to this register are **WI**.
- Otherwise, accesses to this register are **WO**.
