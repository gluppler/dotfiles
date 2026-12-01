# ITS_IDR2 — ITS Identification Register 2

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/its_config_frame.its_idr2.html)

ITS Identification Register 2. Contains read-only fields with information about how the ITS GIC component is implemented.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to ITS_IDR2 are **RES0**.

### Attributes

ITS_IDR2 is a 32-bit register.

This register is part of the [ITS_CONFIG_FRAME](its_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:7]` | RES0 |
| `[6:5]` | XDMN_EVENTS |
| `[4:0]` | EVENTID_BITS |

#### Bits [31:7]

Reserved, **RES0**.

#### XDMN_EVENTS, bits [6:5]

Indicates whether the ITS Domain supports translation of events associated with other Interrupt Domains.

| XDMN_EVENTS | Meaning | Applies when |
| --- | --- | --- |
| 0b00 | The ITS Domain does not support translation of incoming events associated with other Interrupt Domains. |  |
| 0b01 | The ITS Domain supports translation of incoming events associated with the Non-secure Interrupt Domain. | When ITS_IDR0.INT_DOM == '11' |

All other values are reserved.

#### EVENTID_BITS, bits [4:0]

The ITS can support translation of up to 2^(EVENTID_BITS) EventIDs.

The maximum permitted value of this field is 16.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0008` from ITS_CONFIG_FRAME

Accesses to this register are **RO**.
