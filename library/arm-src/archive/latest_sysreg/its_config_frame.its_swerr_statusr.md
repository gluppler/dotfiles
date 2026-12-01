# ITS_SWERR_STATUSR — ITS Software Error Status Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/its_config_frame.its_swerr_statusr.html)

ITS Software Error Status Register. Specifies whether a software error has been reported. If an error is reported, it contains syndrome information for the error.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and ITS_IDR0.SWE == '1'. Otherwise, direct accesses to ITS_SWERR_STATUSR are **RES0**.

### Attributes

ITS_SWERR_STATUSR is a 64-bit register.

This register is part of the [ITS_CONFIG_FRAME](its_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:24]` | IMP_EC |
| `[23:16]` | EC |
| `[15:4]` | RES0 |
| `[3]` | OF |
| `[2]` | S1V |
| `[1]` | S0V |
| `[0]` | V |

#### Bits [63:32]

Reserved, **RES0**.

#### IMP_EC, bits [31:24]

**IMPLEMENTATION DEFINED** error code when ITS_SWERR_STATUS.EC == 0.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

Accessing this field has the following behavior:

- Access to this field is ****RES0**** if any of the following are true:
  - ITS_SWERR_STATUSR.V == '0'.
  - ITS_SWERR_STATUSR.EC != '0'.
- Otherwise, access to this field is **RO**.

#### EC, bits [23:16]

Specifies the error code that software can use to triage and handle the error.

| EC | Meaning |
| --- | --- |
| 0x00 | An error was reported because of an **IMPLEMENTATION DEFINED** reason. |
| 0x01 | Failed lookup of L1_DTE due to an external abort. |
| 0x02 | Failed lookup of L2_DTE due to an external abort. |
| 0x03 | Failed lookup of L1_ITTE due to an external abort. |
| 0x04 | Failed lookup of L2_ITTE due to an external abort. |
| 0x05 | An event could not be translated because L1_DTE.VALID is 0. |
| 0x06 | An event could not be translated because L2_DTE.VALID is 0. |
| 0x07 | An event could not be translated because L1_ITTE.VALID is 0. |
| 0x08 | An event could not be translated because L2_ITTE.VALID is 0. |
| 0x09 | An event could not be translated because the DeviceID > (2 ^ [ITS_DT_CFGR](its_config_frame.its_dt_cfgr.md).DEVICEID_BITS) - 1. |
| 0x0A | An event could not be translated because the EventID > (2 ^ L2_DTE.EVENTID_BITS) - 1. |
| 0x0B | An event could not be translated because the DeviceID exceeds the L1_DTE.SPAN. |
| 0x0C | An event could not be translated because the EventID exceeds the L1_ITTE.SPAN. |
| 0x0D | An event could not be translated because the event is associated with the Non-secure Interrupt Domain and L2_ITTE.DAC = 0.<br>The error is reported in the Realm ITS Domain. |
| 0x0E | [ITS_GEN_EVENTR](its_config_frame.its_gen_eventr.md) was written when [ITS_GEN_EVENT_STATUSR](its_config_frame.its_gen_event_statusr.md).IDLE == 0. |
| 0x0F | [ITS_READ_EVENTR](its_config_frame.its_read_eventr.md) was written when [ITS_STATUSR](its_config_frame.its_statusr.md).IDLE == 0. |
| 0x10 | [ITS_INV_DEVICER](its_config_frame.its_inv_devicer.md) was written when [ITS_STATUSR](its_config_frame.its_statusr.md).IDLE == 0. |
| 0x11 | [ITS_INV_EVENTR](its_config_frame.its_inv_eventr.md) was written when [ITS_STATUSR](its_config_frame.its_statusr.md).IDLE == 0. |
| 0x12 | [ITS_SYNCR](its_config_frame.its_syncr.md) was written when [ITS_SYNC_STATUSR](its_config_frame.its_sync_statusr.md).IDLE == 0. |
| 0x13 | An event could not be translated because the EventID exceeds (2 ^ [ITS_IDR2](its_config_frame.its_idr2.md).EVENTID_BITS) - 1. |

All other values are reserved.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

Accessing this field has the following behavior:

- When ITS_SWERR_STATUSR.V == '0', access to this field is **UNKNOWN/WI**.
- Otherwise, access to this field is **RO**.

#### Bits [15:4]

Reserved, **RES0**.

#### OF, bit [3]

Specifies whether multiple software errors have been detected.

When this field is 1, the syndrome information reports information about the error that last caused ITS_SWERR_STATUSR.V to transition from 0 to 1.

| OF | Meaning |
| --- | --- |
| 0b0 | No errors have been detected, since the error that was reported when ITS_SWERR_STATUSR.V last transitioned from 0 to 1. |
| 0b1 | At least one error has been detected, since the error that was reported when ITS_SWERR_STATUSR.V last transitioned from 0 to 1. |

When clearing ITS_SWERR_STATUSR.V to 0, if this field is nonzero, software writes 1 to clear this field to zero.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

Accessing this field has the following behavior:

- When ITS_SWERR_STATUSR.V == '0', access to this field is **UNKNOWN/WI**.
- Otherwise, access to this field is **W1C**.

#### S1V, bit [2]

Specifies whether [ITS_SWERR_SYNDROMER1](its_config_frame.its_swerr_syndromer1.md) is valid.

| S1V | Meaning |
| --- | --- |
| 0b0 | [ITS_SWERR_SYNDROMER1](its_config_frame.its_swerr_syndromer1.md) is not valid. |
| 0b1 | [ITS_SWERR_SYNDROMER1](its_config_frame.its_swerr_syndromer1.md) is valid. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

Accessing this field has the following behavior:

- When ITS_SWERR_STATUSR.V == '0', access to this field is **UNKNOWN/WI**.
- Otherwise, access to this field is **RO**.

#### S0V, bit [1]

Specifies whether [ITS_SWERR_SYNDROMER0](its_config_frame.its_swerr_syndromer0.md) is valid.

| S0V | Meaning |
| --- | --- |
| 0b0 | [ITS_SWERR_SYNDROMER0](its_config_frame.its_swerr_syndromer0.md) is not valid. |
| 0b1 | [ITS_SWERR_SYNDROMER0](its_config_frame.its_swerr_syndromer0.md) is valid. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

Accessing this field has the following behavior:

- When ITS_SWERR_STATUSR.V == '0', access to this field is **UNKNOWN/WI**.
- Otherwise, access to this field is **RO**.

#### V, bit [0]

Specifies whether ITS_SWERR_STATUSR is valid and at least one software error has been reported.

| V | Meaning |
| --- | --- |
| 0b0 | ITS_SWERR_STATUSR is not valid. |
| 0b1 | ITS_SWERR_STATUSR is valid. |

Software writes 1 to this field to clear it to zero.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

Access to this field is **W1C**.

## Access Instructions

After reading ITS_SWERR_STATUSR, software clears the valid fields in the register to allow new errors to be reported.

However, between reading the register and clearing the valid fields, a new error might have overwritten the register.

To prevent this error being lost by software, the register prevents updates to fields that might have been updated by a new error.

This is done by ensuring a write to the register is ignored if all of the following are true:

- Any of ITS_SWERR_STATUSR.{V, OF} are nonzero before the write.
- The write does not clear the nonzero ITS_SWERR_STATUSR.{V, OF} fields to zero by writing ones to the applicable field or fields.

Accesses to this register use the following encodings:

Accessible at offset `0x0240` from ITS_CONFIG_FRAME

Accesses to this register are **RW**.
