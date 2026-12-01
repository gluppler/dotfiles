# IRS_VMAP_L2_VMTR — IRS Map Level 2 VM Table Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_vmap_l2_vmtr.html)

IRS Map Level 2 VM Table Register

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and IRS_IDR0.VIRT == '1'. Otherwise, direct accesses to IRS_VMAP_L2_VMTR are **RES0**.

The effects of a write to this register are not guaranteed to have completed before [IRS_VMT_STATUSR](irs_config_frame.irs_vmt_statusr.md).IDLE is 1.

### Attributes

IRS_VMAP_L2_VMTR is a 64-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | M |
| `[62:32]` | RES0 |
| `[31:16]` | RES0 |
| `[15:0]` | VM_ID |

#### M, bit [63]

Writing 1 to this field makes the level 2 VM table specified by VM_ID valid.

| M | Meaning |
| --- | --- |
| 0b0 | The write to this field has no effect. |
| 0b1 | The write to this field makes the specified level 2 VM table valid. |

There are no effects to the VM table on a write to this register, if any of the following are true:

- The VM table is invalid.
- The VM table uses a linear structure.
- The VM ID specified by VM_ID is outside the configured VM ID range.
- The level 2 VM table is valid.
- The write to this register does not set this field to 1.

If this field is not set to 1 on a write to this register, updates to any other field in this register has no effect beyond updating the value of that field.

Access to this field is **WO/UNKNOWN**.

#### Bits [62:16]

Reserved, **RES0**.

#### VM_ID, bits [15:0]

The VM ID specifying the level 2 VM table being made valid.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x02C0` from IRS_CONFIG_FRAME

- When IRS_VMT_STATUSR.IDLE == '0', accesses to this register are **RAZ/WI**.
- When IRS_VMT_CFGR.STRUCTURE == '0', accesses to this register are **RAZ/WI**.
- When IRS_VMT_BASER.VALID == '0', accesses to this register are **RAZ/WI**.
- Otherwise, accesses to this register are **RW**.
