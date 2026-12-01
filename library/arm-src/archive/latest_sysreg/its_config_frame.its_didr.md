# ITS_DIDR — ITS DeviceID Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/its_config_frame.its_didr.html)

ITS DeviceID Register.

This register is used to specify the DeviceID for the following requests:

- Invalidation of cached information for DeviceIDs issued by a write to [ITS_INV_DEVICER](its_config_frame.its_inv_devicer.md).
- Invalidation of cached information for EventIDs issued by a write to [ITS_INV_EVENTR](its_config_frame.its_inv_eventr.md).
- Requesting the read of the translation for an event by a write to [ITS_READ_EVENTR](its_config_frame.its_read_eventr.md).

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to ITS_DIDR are **RES0**.

### Attributes

ITS_DIDR is a 64-bit register.

This register is part of the [ITS_CONFIG_FRAME](its_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:0]` | DEVICE_ID |

#### Bits [63:32]

Reserved, **RES0**.

#### DEVICE_ID, bits [31:0]

The DeviceID as it should apply to a cache invalidation or reading an event translation request.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0100` from ITS_CONFIG_FRAME

- When ITS_CR0.[IDLE,ITSEN] != '11' or ITS_STATUSR.IDLE != '1', accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
