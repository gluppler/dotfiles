# IRS_VPE_SELR — IRS VPE Selection Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_vpe_selr.html)

IRS VPE Selection Register.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and IRS_IDR0.VIRT == '1'. Otherwise, direct accesses to IRS_VPE_SELR are **RES0**.

The effects of a write to this register are not guaranteed to have completed before [IRS_VPE_STATUSR](irs_config_frame.irs_vpe_statusr.md).IDLE is 1.

### Attributes

IRS_VPE_SELR is a 64-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | S |
| `[62:48]` | RES0 |
| `[47:32]` | VPE_ID |
| `[31:16]` | RES0 |
| `[15:0]` | VM_ID |

#### S, bit [63]

Writing 1 to this field selects a VPE. The configuration of the selected VPE can be accessed using the following registers:

- [IRS_VPE_DBR](irs_config_frame.irs_vpe_dbr.md)
- [IRS_VPE_HPPIR](irs_config_frame.irs_vpe_hppir.md)
- [IRS_VPE_CR0](irs_config_frame.irs_vpe_cr0.md)

| S | Meaning |
| --- | --- |
| 0b0 | The write to this register has no effect. |
| 0b1 | The write to this register selects a VPE. |

If this field is not set to 1 on a write to this register, updates to any other field in this register has no effect beyond updating the value of that field.

This means that if [IRS_VPE_STATUSR](irs_config_frame.irs_vpe_statusr.md).V is updated as a result of a write to another register, [IRS_VPE_STATUSR](irs_config_frame.irs_vpe_statusr.md).V reflects whether the VPE selected when this field was set to 1 is valid.

Access to this field is **WO/UNKNOWN**.

#### Bits [62:48]

Reserved, **RES0**.

#### VPE_ID, bits [47:32]

Identifies the VPE.

The reset behavior of this field is:

- On a reset reset, this field resets to an **UNKNOWN** value.

#### Bits [31:16]

Reserved, **RES0**.

#### VM_ID, bits [15:0]

Identifies the VM.

The reset behavior of this field is:

- On a reset reset, this field resets to an **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0240` from IRS_CONFIG_FRAME

- When IRS_VPE_STATUSR.IDLE == '0', accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
