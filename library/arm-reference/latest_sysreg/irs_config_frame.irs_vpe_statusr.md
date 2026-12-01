# IRS_VPE_STATUSR — IRS VPE Status Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_vpe_statusr.html)

IRS VPE Status Register

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and IRS_IDR0.VIRT == '1'. Otherwise, direct accesses to IRS_VPE_STATUSR are **RES0**.

### Attributes

IRS_VPE_STATUSR is a 32-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:2]` | RES0 |
| `[1]` | V |
| `[0]` | IDLE |

#### Bits [31:2]

Reserved, **RES0**.

#### V, bit [1]

Whether the value last written to [IRS_VPE_SELR](irs_config_frame.irs_vpe_selr.md) selects a valid VPE.

This field is updated if and only if any of following occur:

- A write to [IRS_VPE_CR0](irs_config_frame.irs_vpe_cr0.md).
- A write to [IRS_VPE_DBR](irs_config_frame.irs_vpe_dbr.md).
- A write that sets [IRS_VPE_SELR](irs_config_frame.irs_vpe_selr.md).S to 1.

When IDLE is 0, the value of this field is **UNKNOWN**.

| V | Meaning |
| --- | --- |
| 0b0 | The VPE selected using [IRS_VPE_SELR](irs_config_frame.irs_vpe_selr.md) is not valid. |
| 0b1 | The VPE selected using [IRS_VPE_SELR](irs_config_frame.irs_vpe_selr.md) is valid. |

This field resets to 0 to indicate that there was no write to [IRS_VPE_SELR](irs_config_frame.irs_vpe_selr.md) that selected a valid VPE that is managed on this IRS since the IRS was reset.

The reset behavior of this field is:

- On a GIC reset, this field resets to `'0'`.

#### IDLE, bit [0]

A write that sets [IRS_VPE_SELR](irs_config_frame.irs_vpe_selr.md).S to 1 is complete when this field is 1.

When this field is 1 and V is 1, a read from any of the following registers returns values for the selected VPE:

- [IRS_VPE_DBR](irs_config_frame.irs_vpe_dbr.md).
- [IRS_VPE_HPPIR](irs_config_frame.irs_vpe_hppir.md).
- [IRS_VPE_CR0](irs_config_frame.irs_vpe_cr0.md).

Following a write to one of the following registers, when this field returns 1, the effects of the write have completed:

- [IRS_VPE_DBR](irs_config_frame.irs_vpe_dbr.md).
- [IRS_VPE_CR0](irs_config_frame.irs_vpe_cr0.md).

| IDLE | Meaning |
| --- | --- |
| 0b0 | The effects of the last write that set [IRS_VPE_SELR](irs_config_frame.irs_vpe_selr.md).S to 1 and any write to VPE configuration registers are not guaranteed to be complete. |
| 0b1 | The effects of the last write that set [IRS_VPE_SELR](irs_config_frame.irs_vpe_selr.md).S to 1 and any write to VPE configuration registers are complete. |

This field resets to 1 to allow initial writes to registers Guarded by this field. Because there has been no write at reset, a reset value of 1 does not imply that any VPE has been selected.

The reset behavior of this field is:

- On a GIC reset, this field resets to `'1'`.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x025C` from IRS_CONFIG_FRAME

Accesses to this register are **RO**.
