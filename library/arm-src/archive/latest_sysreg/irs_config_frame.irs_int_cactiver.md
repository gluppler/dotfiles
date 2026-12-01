# IRS_INT_CACTIVER — IRS Interrupt Clear Active state Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_int_cactiver.html)

Deactivates the interrupt selected in [IRS_INT_SELR](irs_config_frame.irs_int_selr.md).

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and IRS_IDR0.INTCFG == '1'. Otherwise, direct accesses to IRS_INT_CACTIVER are **RES0**.

The effects of a write to this register are not guaranteed to have completed before IRS_INT_STATUSR.IDLE is 1.

Following a write to this register, [IRS_INT_STATUSR](irs_config_frame.irs_int_statusr.md).V is updated.

### Attributes

IRS_INT_CACTIVER is a 32-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:1]` | RES0 |
| `[0]` | Deactivate |

#### Bits [31:1]

Reserved, **RES0**.

#### Deactivate, bit [0]

Clears the interrupt Active state.

| Deactivate | Meaning |
| --- | --- |
| 0b0 | No update to the interrupt Active state |
| 0b1 | Set the interrupt to Inactive |

Access to this field is **W1C**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x03F8` from IRS_CONFIG_FRAME

- When IRS_INT_STATUSR.[V,IDLE] != '11', accesses to this register are **UNKNOWN/WI**.
- Otherwise, accesses to this register are **WO**.
