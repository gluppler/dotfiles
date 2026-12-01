# ITS_SWERR_SYNDROMER1 — ITS Software Error Syndrome Register 1

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/its_config_frame.its_swerr_syndromer1.html)

ITS Software Error Syndrome Register 1. Records ITS specific software error syndrome information.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and ITS_IDR0.SWE == '1'. Otherwise, direct accesses to ITS_SWERR_SYNDROMER1 are **RES0**.

### Attributes

ITS_SWERR_SYNDROMER1 is a 64-bit register.

This register is part of the [ITS_CONFIG_FRAME](its_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:56]` | RES0 |
| `[55:3]` | ADDR |
| `[2:0]` | RES0 |

#### Bits [63:56]

Reserved, **RES0**.

#### ADDR, bits [55:3]

Bits[55:3] of the physical address of a translation structure associated with the detected error.

The address in this field is associated with the PAS of the ITS Domain where the error is detected.

In implementations that support fewer than 56 bits of physical address, any unimplemented upper bits are **RES0**. The number of implemented address bits is reported in [ITS_IDR0](its_config_frame.its_idr0.md).PA_RANGE.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### Bits [2:0]

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0250` from ITS_CONFIG_FRAME

- When ITS_SWERR_STATUSR.V == '1' and ITS_SWERR_STATUSR.S1V == '1', accesses to this register are **RO**.
- Otherwise, accesses to this register are **UNKNOWN/WI**.
