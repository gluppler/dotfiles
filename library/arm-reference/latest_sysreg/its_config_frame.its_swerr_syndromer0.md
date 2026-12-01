# ITS_SWERR_SYNDROMER0 — ITS Software Error Syndrome Register 0

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/its_config_frame.its_swerr_syndromer0.html)

ITS Software Error Syndrome Register 0. Records ITS specific software error syndrome information.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and ITS_IDR0.SWE == '1'. Otherwise, direct accesses to ITS_SWERR_SYNDROMER0 are **RES0**.

### Attributes

ITS_SWERR_SYNDROMER0 is a 64-bit register.

This register is part of the [ITS_CONFIG_FRAME](its_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | DEVICE_ID |
| `[31:0]` | EVENT_ID |

#### DEVICE_ID, bits [63:32]

The DeviceID for the incoming event that generated the software error.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### EVENT_ID, bits [31:0]

The EventID for the incoming event that generated the software error.

Unimplemented upper bits are **UNKNOWN**.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0248` from ITS_CONFIG_FRAME

- When ITS_SWERR_STATUSR.V == '1' and ITS_SWERR_STATUSR.S0V == '1', accesses to this register are **RO**.
- Otherwise, accesses to this register are **UNKNOWN/WI**.
