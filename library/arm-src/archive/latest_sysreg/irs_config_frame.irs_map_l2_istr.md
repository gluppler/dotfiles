# IRS_MAP_L2_ISTR — IRS Map Physical Level 2 IST Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_map_l2_istr.html)

IRS Map Physical Level 2 IST Register

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and IRS_IDR2.LPI == '1'. Otherwise, direct accesses to IRS_MAP_L2_ISTR are **RES0**.

The effects of a write to this register are not guaranteed to have completed before [IRS_IST_STATUSR](irs_config_frame.irs_ist_statusr.md).IDLE is 1.

### Attributes

IRS_MAP_L2_ISTR is a 32-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:24]` | RES0 |
| `[23:0]` | ID |

A write to this register makes the specified physical level 2 IST valid.

There are no effects of a write to this register, if any of the following are true:

- The physical IST is invalid.
- The physical IST uses a linear structure.
- The LPI INTID.ID is outside the configured physical LPI range.
- The level 2 IST is already valid.

#### Bits [31:24]

Reserved, **RES0**.

#### ID, bits [23:0]

An LPI INTID.ID covered by the level 1 ISTE corresponding to the level 2 IST that is made valid.

If unimplemented upper bits of the INTID.ID are not zero, it is **IMPLEMENTATION DEFINED** whether the upper bits are treated as 0 or the interrupt message is ignored by the IRS.

The reset behavior of this field is:

- On a reset reset, this field resets to an **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x01C0` from IRS_CONFIG_FRAME

- When IRS_IST_STATUSR.IDLE == '0', accesses to this register are **UNKNOWN/WI**.
- When IRS_IST_BASER.VALID == '0', accesses to this register are **UNKNOWN/WI**.
- When IRS_IST_CFGR.STRUCTURE == '0', accesses to this register are **UNKNOWN/WI**.
- Otherwise, accesses to this register are **WO**.
