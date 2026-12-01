# ITS_EIDR — ITS EventID Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/its_config_frame.its_eidr.html)

ITS EventID Register.

This register is used to specify the EventID for the following requests:

- Invalidation of cached information for EventIDs issued by a write to [ITS_INV_EVENTR](its_config_frame.its_inv_eventr.md).
- Requesting the read of the configuration for an event by a write to [ITS_READ_EVENTR](its_config_frame.its_read_eventr.md).

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to ITS_EIDR are **RES0**.

### Attributes

ITS_EIDR is a 32-bit register.

This register is part of the [ITS_CONFIG_FRAME](its_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | EVENT_ID |

#### EVENT_ID, bits [31:0]

The EventID as it should apply to a cache invalidation or reading an event translation request.

Unimplemented upper bits are **RES0**.

The reset behavior of this field is:

- On a reset reset, this field resets to an **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0108` from ITS_CONFIG_FRAME

- When ITS_CR0.[IDLE,ITSEN] != '11' or ITS_STATUSR.IDLE != '1', accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
