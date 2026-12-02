# ITS_GEN_EVENT_DIDR — ITS Generate Incoming Event DeviceID Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/its_config_frame.its_gen_event_didr.html)

ITS Generate Incoming Event DeviceID Register.

This register is used to specify the DeviceID in a request to the ITS to generate an incoming event. The EventID of the event is specified in the [ITS_GEN_EVENT_EIDR](its_config_frame.its_gen_event_eidr.md) register.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to ITS_GEN_EVENT_DIDR are **RES0**.

### Attributes

ITS_GEN_EVENT_DIDR is a 64-bit register.

This register is part of the [ITS_CONFIG_FRAME](its_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:0]` | DEVICE_ID |

#### Bits [63:32]

Reserved, **RES0**.

#### DEVICE_ID, bits [31:0]

The DeviceID for the event generated as the result of a write to [ITS_GEN_EVENTR](its_config_frame.its_gen_eventr.md).

The reset behavior of this field is:

- On a reset reset, this field resets to an **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0180` from ITS_CONFIG_FRAME

- When ITS_CR0.[IDLE,ITSEN] != '11' or ITS_GEN_EVENT_STATUSR.IDLE != '1', accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
