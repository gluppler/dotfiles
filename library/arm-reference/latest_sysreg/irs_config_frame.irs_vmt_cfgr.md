# IRS_VMT_CFGR — IRS VM Table Configuration Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_vmt_cfgr.html)

IRS VM Table Configuration Register

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and IRS_IDR0.VIRT == '1'. Otherwise, direct accesses to IRS_VMT_CFGR are **RES0**.

### Attributes

IRS_VMT_CFGR is a 32-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:17]` | RES0 |
| `[16]` | STRUCTURE |
| `[15:5]` | RES0 |
| `[4:0]` | VM_ID_BITS |

#### Bits [31:17]

Reserved, **RES0**.

#### STRUCTURE, bit [16]

Whether the VM table uses a linear or 2-level structure.

| STRUCTURE | Meaning |
| --- | --- |
| 0b0 | A linear VM table structure is used. |
| 0b1 | A 2-level VM table structure is used. |

If VM_ID_BITS < 8 and STRUCTURE is 1, all of the following are true:

- The IST consists of a single level 1 VM table entry and a single level 2 VM table.
- The level 2 VM table contains (2 ^ VM_ID_BITS) entries.
- The IRS is allowed to access the full 4KB level 2 VM table.

Arm recommends that STRUCTURE is 0 when VM_ID_BITS < 8.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### Bits [15:5]

Reserved, **RES0**.

#### VM_ID_BITS, bits [4:0]

The number of VM_ID bits for the IRS Domain.

If this field is programmed to a value larger than the maximum, it is treated as having the maximum value for all other purposes than a direct read of the register. The maximum value is reported in [IRS_IDR3](irs_config_frame.irs_idr3.md).VM_ID_BITS.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0210` from IRS_CONFIG_FRAME

- When IRS_VMT_BASER.VALID == '1' or IRS_VMT_STATUSR.IDLE == '0', accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
