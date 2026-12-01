# IRS_INT_PENDINGR — IRS Interrupt Pending Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_int_pendingr.html)

Sets the interrupt selected in [IRS_INT_SELR](irs_config_frame.irs_int_selr.md) to Pending or Idle.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and IRS_IDR0.INTCFG == '1'. Otherwise, direct accesses to IRS_INT_PENDINGR are **RES0**.

The effects of a write to this register are not guaranteed to have completed before IRS_INT_STATUSR.IDLE is 1.

Following a write to this register, [IRS_INT_STATUSR](irs_config_frame.irs_int_statusr.md).V is updated.

### Attributes

IRS_INT_PENDINGR is a 32-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:1]` | RES0 |
| `[0]` | Pending |

#### Bits [31:1]

Reserved, **RES0**.

#### Pending, bit [0]

Sets the interrupt to Pending or Idle.

| Pending | Meaning |
| --- | --- |
| 0b0 | Idle |
| 0b1 | Pending |

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x03F4` from IRS_CONFIG_FRAME

- When IRS_INT_STATUSR.[V,IDLE] != '11', accesses to this register are **UNKNOWN/WI**.
- Otherwise, accesses to this register are **WO**.
