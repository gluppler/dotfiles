# IRS_VMAP_L2_VISTR — IRS Map Level 2 Virtual IST Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_vmap_l2_vistr.html)

IRS Map Level 2 Virtual IST Register.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and IRS_IDR0.VIRT == '1'. Otherwise, direct accesses to IRS_VMAP_L2_VISTR are **RES0**.

The effects of a write to this register are not guaranteed to have completed before [IRS_VMT_STATUSR](irs_config_frame.irs_vmt_statusr.md).IDLE is 1.

### Attributes

IRS_VMAP_L2_VISTR is a 64-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | M |
| `[62:48]` | RES0 |
| `[47:32]` | VM_ID |
| `[31:29]` | TYPE |
| `[28:24]` | RES0 |
| `[23:0]` | ID |

#### M, bit [63]

Writing 1 to this field makes the virtual level 2 IST specified by TYPE and ID for the VM specified by VM_ID valid.

| M | Meaning |
| --- | --- |
| 0b0 | The write to this field has no effect. |
| 0b1 | The write to this field makes the specified virtual level 2 IST valid. |

There are no effects to the virtual IST on a write to this register, if any of the following are true:

- The VM specified by VM_ID is invalid.
- The virtual IST is invalid.
- The virtual IST uses a linear format.
- The INTID.ID is outside the configured virtual interrupt range for the specified VM.
- The level 2 IST is valid.
- The write to this register does not set this field to 1.

If this field is not set to 1 on a write to this register, updates to any other field in this register has no effect beyond updating the value of that field.

Access to this field is **WO/UNKNOWN**.

#### Bits [62:48]

Reserved, **RES0**.

#### VM_ID, bits [47:32]

The VM ID specifying the VM for which a virtual level 2 IST is being made valid.

The reset behavior of this field is:

- On a reset reset, this field resets to an **UNKNOWN** value.

#### TYPE, bits [31:29]

Whether the operation applies to the virtual LPI IST or virtual SPI IST.

Values not defined are reserved.

When programming a reserved value, it is **CONSTRAINED UNPREDICTABLE** whether the invalidate is IGNORED or an **UNKNOWN** value is used for this field.

| TYPE | Meaning |
| --- | --- |
| 0b010 | LPI |
| 0b011 | SPI |

The reset behavior of this field is:

- On a reset reset, this field resets to an **UNKNOWN** value.

#### Bits [28:24]

Reserved, **RES0**.

#### ID, bits [23:0]

An INTID.ID covered by the level 1 ISTE corresponding to the level 2 IST that is made valid.

If unimplemented upper bits of the INTID.ID are not zero, it is **CONSTRAINED UNPREDICTABLE** whether the upper bits are treated as 0 or a request to invalidate is IGNORED.

The reset behavior of this field is:

- On a reset reset, this field resets to an **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x02D8` from IRS_CONFIG_FRAME

- When IRS_VMT_STATUSR.IDLE == '0', accesses to this register are **RO**.
- When IRS_VMT_BASER.VALID == '0', accesses to this register are **RAZ/WI**.
- Otherwise, accesses to this register are **RW**.
