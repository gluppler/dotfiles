# IRS_PE_SELR — IRS PE Selection Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_pe_selr.html)

IRS PE Selection Register.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to IRS_PE_SELR are **RES0**.

The effects of a write to this register are not guaranteed to have completed before [IRS_PE_STATUSR](irs_config_frame.irs_pe_statusr.md).IDLE is 1.

### Attributes

IRS_PE_SELR is a 32-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:16]` | RES0 |
| `[15:0]` | IAFFID |

#### Bits [31:16]

Reserved, **RES0**.

#### IAFFID, bits [15:0]

PE interrupt Affinity ID.

Selects a PE. The configuration of the selected PE can be accessed using [IRS_PE_CR0](irs_config_frame.irs_pe_cr0.md).

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0140` from IRS_CONFIG_FRAME

- When IRS_PE_STATUSR.IDLE == '0', accesses to this register are **WI**.
- Otherwise, accesses to this register are **WO**.
