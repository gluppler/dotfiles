# ITS_INV_DEVICER — ITS Cache Invalidation Device Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/its_config_frame.its_inv_devicer.html)

ITS Cache Invalidation Device Register for a single device or a range of devices.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to ITS_INV_DEVICER are **RES0**.

The effects of a write to this register are not guaranteed to have completed before [ITS_STATUSR](its_config_frame.its_statusr.md).IDLE is 1.

### Attributes

ITS_INV_DEVICER is a 32-bit register.

This register is part of the [ITS_CONFIG_FRAME](its_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | I |
| `[30:6]` | RES0 |
| `[5:1]` | EVENTID_BITS |
| `[0]` | L1 |

#### I, bit [31]

Writing 1 to this field invalidates cached information from DTEs for the DeviceID specified in [ITS_DIDR](its_config_frame.its_didr.md).DEVICE_ID.

| I | Meaning |
| --- | --- |
| 0b0 | The write has no effect. |
| 0b1 | Invalidate cached information for the specified DeviceID. |

#### Bits [30:6]

Reserved, **RES0**.

#### EVENTID_BITS, bits [5:1]

The range of EventIDs that the invalidation operation applies to for the specified DeviceID.

If this field is programmed to a value larger than the maximum, it is treated as having the maximum value for all other purposes than reading back the field.

The maximum value is reported in [ITS_IDR2](its_config_frame.its_idr2.md).EVENTID_BITS.

If ITS_INV_DEVICER.L1 is 1, the effective value of this field is the maximum value reported in [ITS_IDR2](its_config_frame.its_idr2.md).EVENTID_BITS.

#### L1, bit [0]

Controls which cached information the invalidation operation applies to.

When this field is 0, the operation invalidates cached information from the single level 2 DTE specified by [ITS_DIDR](its_config_frame.its_didr.md).DEVICE_ID.

When this field is 1, the operation invalidates cached information from the level 1 DTE specified by [ITS_DIDR](its_config_frame.its_didr.md).DEVICE_ID as well as any level 2 DTE covered by the range of DeviceIDs given by [ITS_DT_CFGR](its_config_frame.its_dt_cfgr.md).L2SZ for the DeviceID specified in [ITS_DIDR](its_config_frame.its_didr.md).DEVICE_ID.

If [ITS_DT_CFGR](its_config_frame.its_dt_cfgr.md).STRUCTURE is 0, the effective value of this field is 0.

| L1 | Meaning |
| --- | --- |
| 0b0 | The cache invalidation operation invalidates information from the specified level 2 DTE.DEVICE_ID. |
| 0b1 | The cache invalidation operation invalidates information from the specified level 1 DTE and level 2 DTEs. |

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0110` from ITS_CONFIG_FRAME

- When ITS_CR0.[IDLE,ITSEN] != '11' or ITS_STATUSR.IDLE != '1', accesses to this register are **WI**.
- Otherwise, accesses to this register are **WO**.
