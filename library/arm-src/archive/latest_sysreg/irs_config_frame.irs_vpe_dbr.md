# IRS_VPE_DBR — IRS VPE Doorbell Settings Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_vpe_dbr.html)

IRS VPE Doorbell Settings Register.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and IRS_IDR0.VIRT == '1'. Otherwise, direct accesses to IRS_VPE_DBR are **RES0**.

The effects of a write to this register are not guaranteed to have completed before [IRS_VPE_STATUSR](irs_config_frame.irs_vpe_statusr.md).IDLE is 1.

Following a write to this register, [IRS_VPE_STATUSR](irs_config_frame.irs_vpe_statusr.md).V is updated.

### Attributes

IRS_VPE_DBR is a 64-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63]` | DBV |
| `[62]` | REQ_DB |
| `[61:37]` | RES0 |
| `[36:32]` | DBPM |
| `[31:24]` | RES0 |
| `[23:0]` | INTID |

This register is updated after a write that sets [IRS_VPE_SELR](irs_config_frame.irs_vpe_selr.md).S to 1 when [IRS_VPE_STATUSR](irs_config_frame.irs_vpe_statusr.md).{V, IDLE} is {1, 1}.

#### DBV, bit [63]

Whether the doorbell settings for the VPE are valid.

| DBV | Meaning |
| --- | --- |
| 0b0 | The doorbell settings for the VPE are not valid. |
| 0b1 | The doorbell settings for the VPE are valid. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### REQ_DB, bit [62]

Whether a VPE doorbell request is made for the VPE.

When a VPE doorbell request is made for the VPE, a VPE doorbell event is generated when the VPE doorbell conditions are met.

See 'VPE doorbells' in Arm® Generic Interrupt Controller Architecture Specification, GIC architecture version 5 (ARM IHI 111701) for more information.

| REQ_DB | Meaning |
| --- | --- |
| 0b0 | A VPE doorbell request is not made. |
| 0b1 | A VPE doorbell request is made. |

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

Accessing this field has the following behavior:

- When IRS_VPE_DBR.DBV == '1', access to this field is **RW**.
- Otherwise, access to this field is **WO/UNKNOWN**.

#### Bits [61:37]

Reserved, **RES0**.

#### DBPM, bits [36:32]

Doorbell priority mask.

This field specifies the minimum priority for a virtual interrupt to trigger the VPE's doorbell.

Accessing this field has the following behavior:

- When IRS_VPE_DBR.REQ_DB == '1', access to this field is **RW**.
- Otherwise, access to this field is **WO/UNKNOWN**.

#### Bits [31:24]

Reserved, **RES0**.

#### INTID, bits [23:0]

If [IRS_IDR2](irs_config_frame.irs_idr2.md).LPI is 1, this field specifies the LPI INTID.ID of the VPE doorbell.

The number of ID bits implemented is reported in [IRS_IDR2](irs_config_frame.irs_idr2.md).ID_BITS. Unimplemented upper bits are **RES0**.

If [IRS_IDR2](irs_config_frame.irs_idr2.md).LPI is 0, this field is **IMPLEMENTATION DEFINED**.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

Accessing this field has the following behavior:

- When IRS_VPE_DBR.DBV == '1', access to this field is **RW**.
- Otherwise, access to this field is **WO/UNKNOWN**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0248` from IRS_CONFIG_FRAME

- When IRS_VPE_STATUSR.[V,IDLE] != '11', accesses to this register are **UNKNOWN/WI**.
- Otherwise, accesses to this register are **RW**.
