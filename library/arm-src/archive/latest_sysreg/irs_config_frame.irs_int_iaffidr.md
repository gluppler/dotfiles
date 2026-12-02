# IRS_INT_IAFFIDR — IRS Interrupt Affinity Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_int_iaffidr.html)

Configures the Routing mode and Affinity value of the interrupt selected in [IRS_INT_SELR](irs_config_frame.irs_int_selr.md).

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and IRS_IDR0.INTCFG == '1'. Otherwise, direct accesses to IRS_INT_IAFFIDR are **RES0**.

The effects of a write to this register are not guaranteed to have completed before IRS_INT_STATUSR.IDLE is 1.

Following a write to this register, [IRS_INT_STATUSR](irs_config_frame.irs_int_statusr.md).V is updated.

### Attributes

IRS_INT_IAFFIDR is a 32-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | IRM |
| `[30:16]` | RES0 |
| `[15:0]` | IAFFID |

#### IRM, bit [31]

Configures the interrupt Routing mode.

| IRM | Meaning |
| --- | --- |
| 0b0 | Targeted. |
| 0b1 | 1ofN. |

#### Bits [30:16]

Reserved, **RES0**.

#### IAFFID, bits [15:0]

Configures the interrupt Affinity value.

The number of IAFFID bits supported by the IRS is reported in [IRS_IDR1](irs_config_frame.irs_idr1.md).IAFFID_BITS. Unimplemented upper bits are **RES0**.

When IRM is 1, this field is **IMPLEMENTATION DEFINED**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0404` from IRS_CONFIG_FRAME

- When IRS_INT_STATUSR.[V,IDLE] != '11', accesses to this register are **UNKNOWN/WI**.
- Otherwise, accesses to this register are **WO**.
