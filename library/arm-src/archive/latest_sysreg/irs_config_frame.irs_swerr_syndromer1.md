# IRS_SWERR_SYNDROMER1 — IRS Software Error Syndrome Register 1

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_swerr_syndromer1.html)

IRS Software Error Syndrome Register 1. Records IRS specific software error syndrome information.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and IRS_IDR0.SWE == '1'. Otherwise, direct accesses to IRS_SWERR_SYNDROMER1 are **RES0**.

### Attributes

IRS_SWERR_SYNDROMER1 is a 64-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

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

The address in this field is associated with the PAS of the Interrupt Domain where the error is detected.

In implementations that support fewer than 56 bits of physical address, any unimplemented upper bits are **RES0**. The number of implemented address bits is reported in [IRS_IDR0](irs_config_frame.irs_idr0.md).PA_RANGE.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### Bits [2:0]

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x03D0` from IRS_CONFIG_FRAME

- When IRS_SWERR_STATUSR.V == '1' and IRS_SWERR_STATUSR.S1V == '1', accesses to this register are **RO**.
- Otherwise, accesses to this register are **UNKNOWN/WI**.
