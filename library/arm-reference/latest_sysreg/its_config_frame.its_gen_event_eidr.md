# ITS_GEN_EVENT_EIDR — ITS Generate Incoming Event EventID Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/its_config_frame.its_gen_event_eidr.html)

ITS Generate Incoming Event EventID Register.

This register is used to specify the EventID in a request to the ITS to generate an incoming event. The DeviceID of the event is specified in the [ITS_GEN_EVENT_DIDR](its_config_frame.its_gen_event_didr.md) register.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to ITS_GEN_EVENT_EIDR are **RES0**.

### Attributes

ITS_GEN_EVENT_EIDR is a 32-bit register.

This register is part of the [ITS_CONFIG_FRAME](its_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | EVENT_ID |

#### EVENT_ID, bits [31:0]

EventID in the ITS Domain containing the register.

Unimplemented upper bits are **RES0**.

The reset behavior of this field is:

- On a reset reset, this field resets to an **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0188` from ITS_CONFIG_FRAME

- When ITS_CR0.[IDLE,ITSEN] != '11' or ITS_GEN_EVENT_STATUSR.IDLE != '1', accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
