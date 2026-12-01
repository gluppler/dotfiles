# ITS_READ_EVENTR — ITS Read Event Request Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/its_config_frame.its_read_eventr.html)

ITS Read Event Request Register.

This register is used to read the translation information for an EventID and DeviceID specified in [ITS_EIDR](its_config_frame.its_eidr.md) and [ITS_DIDR](its_config_frame.its_didr.md) registers, respectively.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to ITS_READ_EVENTR are **RES0**.

The effects of a write to this register are not guaranteed to have completed before [ITS_STATUSR](its_config_frame.its_statusr.md).IDLE is 1.

### Attributes

ITS_READ_EVENTR is a 32-bit register.

This register is part of the [ITS_CONFIG_FRAME](its_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | R |
| `[30:0]` | RES0 |

#### R, bit [31]

Request ITS to read event translation information.

| R | Meaning |
| --- | --- |
| 0b0 | The write has no effect on the ITS. |
| 0b1 | Read the translation information for the specified DeviceID and EventID into [ITS_READ_EVENT_DATAR](its_config_frame.its_read_event_datar.md). |

#### Bits [30:0]

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0114` from ITS_CONFIG_FRAME

- When ITS_CR0.[IDLE,ITSEN] != '11' or ITS_STATUSR.IDLE != '1', accesses to this register are **WI**.
- Otherwise, accesses to this register are **WO**.
