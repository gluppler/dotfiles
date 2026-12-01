# ITS_INV_EVENTR — ITS Cache Invalidation Event Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/its_config_frame.its_inv_eventr.html)

ITS Cache Invalidation Event Register for a single event or a range of events.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to ITS_INV_EVENTR are **RES0**.

The effects of a write to this register are not guaranteed to have completed before [ITS_STATUSR](its_config_frame.its_statusr.md).IDLE is 1.

### Attributes

ITS_INV_EVENTR is a 32-bit register.

This register is part of the [ITS_CONFIG_FRAME](its_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | I |
| `[30:3]` | RES0 |
| `[2:1]` | ITT_L2SZ |
| `[0]` | L1 |

#### I, bit [31]

Writing 1 to this field invalidates cached information from ITTEs for the DeviceID and EventID specified in [ITS_DIDR](its_config_frame.its_didr.md).DEVICE_ID and [ITS_EIDR](its_config_frame.its_eidr.md).EVENT_ID, respectively.

| I | Meaning |
| --- | --- |
| 0b0 | The write has no effect. |
| 0b1 | Invalidate cached information for the specified DeviceID and EventID. |

#### Bits [30:3]

Reserved, **RES0**.

#### ITT_L2SZ, bits [2:1]

The range of EventIDs that the invalidation operation applies to.

| ITT_L2SZ | Meaning |
| --- | --- |
| 0b00 | The invalidate operation applies to cached information from any level 2 ITTE whose EventID bits [15:9] matches [ITS_EIDR](its_config_frame.its_eidr.md).EVENT_ID bits [15:9]. |
| 0b01 | The invalidate operation applies to cached information from any level 2 ITTE whose EventID bits [15:11] matches [ITS_EIDR](its_config_frame.its_eidr.md).EVENT_ID bits [15:11]. |
| 0b10 | The invalidate operation applies to cached information from any level 2 ITTE whose EventID bits [15:13] matches [ITS_EIDR](its_config_frame.its_eidr.md).EVENT_ID bits [15:13]. |

If ITS_INV_EVENTR.L1 is 0, this field is IGNORED.

Values not defined are reserved.

When programming a reserved value or an unsupported value, the ITS behavior is **CONSTRAINED UNPREDICTABLE** to any behavior which could be achieved by programming a valid and supported value.

#### L1, bit [0]

Controls which cached information the invalidation operation applies to.

When this field is 0, the operation invalidates cached information from the single level 2 ITTE specified by [ITS_DIDR](its_config_frame.its_didr.md).DEVICE_ID and [ITS_EIDR](its_config_frame.its_eidr.md).EVENT_ID.

When this field is 1, the operation invalidates cached information from the level 1 ITTE specified by [ITS_DIDR](its_config_frame.its_didr.md).DEVICE_ID and [ITS_EIDR](its_config_frame.its_eidr.md).EVENT_ID as well as any level 2 ITTE covered by the range of EventIDs given by [ITS_EIDR](its_config_frame.its_eidr.md).EVENT_ID and ITT_L2SZ for the DeviceID specified in [ITS_DIDR](its_config_frame.its_didr.md).DEVICE_ID.

| L1 | Meaning |
| --- | --- |
| 0b0 | The cache invalidation operation invalidates information from the specified level 2 ITTE. |
| 0b1 | The cache invalidation operation invalidates information from the specified level 1 ITTE and level 2 ITTEs. |

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x010C` from ITS_CONFIG_FRAME

- When ITS_CR0.[IDLE,ITSEN] != '11' or ITS_STATUSR.IDLE != '1', accesses to this register are **WI**.
- Otherwise, accesses to this register are **WO**.
