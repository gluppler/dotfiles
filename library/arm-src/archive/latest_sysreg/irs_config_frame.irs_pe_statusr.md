# IRS_PE_STATUSR — IRS PE Status Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_pe_statusr.html)

IRS PE Status Register

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to IRS_PE_STATUSR are **RES0**.

### Attributes

IRS_PE_STATUSR is a 32-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:3]` | RES0 |
| `[2]` | ONLINE |
| `[1]` | V |
| `[0]` | IDLE |

The fields in this register return information about the PE specified in the last write to [IRS_PE_SELR](irs_config_frame.irs_pe_selr.md) and the status of the last write to [IRS_PE_CR0](irs_config_frame.irs_pe_cr0.md).

#### Bits [31:3]

Reserved, **RES0**.

#### ONLINE, bit [2]

Whether the PE is online or offline.

When the IRS determines that there is a candidate HPPI for the PE and the PE is offline the IRS generates a Wake Request to the PE.

When the IRS determines that there is a candidate HPPI for the PE and the PE is online the IRS Forwards the candidate HPPI to the PE.

When {V, IDLE} is not '`0b11`', the value of this field is **UNKNOWN**.

| ONLINE | Meaning |
| --- | --- |
| 0b0 | The PE is offline. |
| 0b1 | The PE is online. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### V, bit [1]

Whether the value last written to [IRS_PE_SELR](irs_config_frame.irs_pe_selr.md) selected a valid PE.

When IDLE is 0, the value of this field is **UNKNOWN**.

| V | Meaning |
| --- | --- |
| 0b0 | The PE selected using [IRS_PE_SELR](irs_config_frame.irs_pe_selr.md) is not valid. |
| 0b1 | The PE selected using [IRS_PE_SELR](irs_config_frame.irs_pe_selr.md) is valid. |

This field resets to 0 to indicate that there was no write to [IRS_PE_SELR](irs_config_frame.irs_pe_selr.md) that selected a valid PE since the IRS was reset.

The reset behavior of this field is:

- On a GIC reset, this field resets to `'0'`.

#### IDLE, bit [0]

Following a write to [IRS_PE_SELR](irs_config_frame.irs_pe_selr.md), when this field returns 1 and V is 1, a read from [IRS_PE_CR0](irs_config_frame.irs_pe_cr0.md) returns the configuration value for the PE when the accesses are performed on the same IRS.

Following a write to [IRS_PE_CR0](irs_config_frame.irs_pe_cr0.md), when this field returns 1, the effects of the write have completed.

| IDLE | Meaning |
| --- | --- |
| 0b0 | The effects of writing to [IRS_PE_SELR](irs_config_frame.irs_pe_selr.md) and [IRS_PE_CR0](irs_config_frame.irs_pe_cr0.md) are not guaranteed to be complete. |
| 0b1 | The effects of writing to [IRS_PE_SELR](irs_config_frame.irs_pe_selr.md) and [IRS_PE_CR0](irs_config_frame.irs_pe_cr0.md) are complete. |

The reset behavior of this field is:

- On a GIC reset, this field resets to `'1'`.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0144` from IRS_CONFIG_FRAME

Accesses to this register are **RO**.
