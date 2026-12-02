# ITS_GEN_EVENTR — ITS Generate Incoming Event Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/its_config_frame.its_gen_eventr.html)

ITS Generate Incoming Event Register.

This register is used to generate a SET_EDGE event for the EventID specified in [ITS_GEN_EVENT_EIDR](its_config_frame.its_gen_event_eidr.md) and the DeviceID specified in [ITS_GEN_EVENT_DIDR](its_config_frame.its_gen_event_didr.md).

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to ITS_GEN_EVENTR are **RES0**.

The effects of a write to this register are not guaranteed to have completed before [ITS_GEN_EVENT_STATUSR](its_config_frame.its_gen_event_statusr.md).IDLE is 1.

### Attributes

ITS_GEN_EVENTR is a 32-bit register.

This register is part of the [ITS_CONFIG_FRAME](its_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | R |
| `[30:2]` | RES0 |
| `[1:0]` | TARGET_DOMAIN |

#### R, bit [31]

Request the ITS to generate an incoming event.

| R | Meaning |
| --- | --- |
| 0b0 | The write has no effect on the ITS. |
| 0b1 | Generate an incoming event with the following information:<br>• Event is associated with the Interrupt Domain associated with the PAS of the write.<br>• The event is translated in the ITS Domain specified in TARGET_DOMAIN.<br>• DeviceID is specified in the [ITS_GEN_EVENT_DIDR](its_config_frame.its_gen_event_didr.md) register.<br>• EventID is specified in the [ITS_GEN_EVENT_EIDR](its_config_frame.its_gen_event_eidr.md) register. |

#### Bits [30:2]

Reserved, **RES0**.

#### TARGET_DOMAIN, bits [1:0]

Specifies the ITS Domain in which the incoming event is translated.

If the specified ITS Domain is not enabled, the write to this register does not generate an incoming event.

| TARGET_DOMAIN | Meaning | Applies when |
| --- | --- | --- |
| 0b00 | The incoming event is translated in the ITS Domain specified by [ITS_IDR0](its_config_frame.its_idr0.md).INT_DOM. |  |
| 0b01 | The incoming event is translated in the Realm ITS Domain. | When ITS_IDR0.INT_DOM == '01' |

Values not defined above are reserved.

Values corresponding to unimplemented Domains are reserved.

If a reserved value is programmed, the ITS behavior is **CONSTRAINED UNPREDICTABLE** to any behavior which could be achieved by programming a valid value.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x018C` from ITS_CONFIG_FRAME

- When ITS_CR0.[IDLE,ITSEN] != '11' or ITS_GEN_EVENT_STATUSR.IDLE != '1', accesses to this register are **WI**.
- Otherwise, accesses to this register are **WO**.
