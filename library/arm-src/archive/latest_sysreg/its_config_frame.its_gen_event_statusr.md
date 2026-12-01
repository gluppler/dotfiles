# ITS_GEN_EVENT_STATUSR — ITS Generate Incoming Event Status Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/its_config_frame.its_gen_event_statusr.html)

ITS Generate Incoming Event Status Register.

Reports the status of a request to generate an incoming event using a write to the [ITS_GEN_EVENTR](its_config_frame.its_gen_eventr.md) register.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to ITS_GEN_EVENT_STATUSR are **RES0**.

### Attributes

ITS_GEN_EVENT_STATUSR is a 32-bit register.

This register is part of the [ITS_CONFIG_FRAME](its_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:1]` | RES0 |
| `[0]` | IDLE |

#### Bits [31:1]

Reserved, **RES0**.

#### IDLE, bit [0]

Reports whether the effects of the last write to [ITS_GEN_EVENTR](its_config_frame.its_gen_eventr.md) are complete.

| IDLE | Meaning |
| --- | --- |
| 0b0 | The effects of the last write to [ITS_GEN_EVENTR](its_config_frame.its_gen_eventr.md) are not guaranteed to be complete. |
| 0b1 | The effects of the last write to [ITS_GEN_EVENTR](its_config_frame.its_gen_eventr.md) are complete. |

The reset behavior of this field is:

- On a reset reset, this field resets to an **UNKNOWN** value.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0190` from ITS_CONFIG_FRAME

Accesses to this register are **RO**.
