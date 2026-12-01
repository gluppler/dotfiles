# IRS_VPE_CR0 — IRS VPE Control Register 0

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_vpe_cr0.html)

IRS VPE Control Register 0

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and IRS_IDR0.VIRT == '1'. Otherwise, direct accesses to IRS_VPE_CR0 are **RES0**.

The effects of a write to this register are not guaranteed to have completed before [IRS_VPE_STATUSR](irs_config_frame.irs_vpe_statusr.md).IDLE is 1.

Following a write to this register, [IRS_VPE_STATUSR](irs_config_frame.irs_vpe_statusr.md).V is updated.

### Attributes

IRS_VPE_CR0 is a 32-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:1]` | RES0 |
| `[0]` | DPS |

This register is updated after a write that sets [IRS_VPE_SELR](irs_config_frame.irs_vpe_selr.md).S to 1 when [IRS_VPE_STATUSR](irs_config_frame.irs_vpe_statusr.md).{V, IDLE} is {1, 1}.

#### Bits [31:1]

Reserved, **RES0**.

#### DPS, bit [0] when IRS_IDR0.VIRT_ONE_N == '1'

Disable 1ofN PE selection.

| DPS | Meaning |
| --- | --- |
| 0b0 | 1ofN PE selection is enabled. A virtual interrupt configured to use the 1ofN Routing mode is permitted to select this VPE. |
| 0b1 | 1ofN PE selection is disabled. A virtual interrupt configured to use the 1ofN Routing mode is not permitted to select this VPE. |

This field determines whether the selected VPE is permitted to be selected for 1ofN interrupt delivery.

The reset behavior of this field is:

- On a GIC reset, this field resets to an **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0258` from IRS_CONFIG_FRAME

- When IRS_VPE_STATUSR.[V,IDLE] != '11', accesses to this register are **UNKNOWN/WI**.
- Otherwise, accesses to this register are **RW**.
