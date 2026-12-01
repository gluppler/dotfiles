# IRS_VPE_HPPIR — IRS VPE HPPI Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_vpe_hppir.html)

IRS VPE HPPI Register.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented and IRS_IDR0.VIRT == '1'. Otherwise, direct accesses to IRS_VPE_HPPIR are **RES0**.

### Attributes

IRS_VPE_HPPIR is a 64-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:33]` | RES0 |
| `[32]` | HPPIV |
| `[31:29]` | TYPE |
| `[28:24]` | RES0 |
| `[23:0]` | ID |

This register reports information about the candidate HPPI for the VPE selected by [IRS_VPE_SELR](irs_config_frame.irs_vpe_selr.md).

This register is updated after a write that sets [IRS_VPE_SELR](irs_config_frame.irs_vpe_selr.md).S to 1 when [IRS_VPE_STATUSR](irs_config_frame.irs_vpe_statusr.md).{V, IDLE} is {1, 1}.

If there is a change in the HPPI for the VPE following the write that sets [IRS_VPE_SELR](irs_config_frame.irs_vpe_selr.md).S to 1, it is **IMPLEMENTATION DEFINED** whether the old or the new HPPI is reported in this register.

#### Bits [63:33]

Reserved, **RES0**.

#### HPPIV, bit [32]

Whether there is a candidate HPPI for the VPE.

| HPPIV | Meaning |
| --- | --- |
| 0b0 | Invalid: There is no candidate HPPI for the VPE. |
| 0b1 | VALID: There is a candidate HPPI for the VPE. |

When the value of this field is 1, ID and TYPE together form the INTID of the candidate HPPI for the VPE.

#### TYPE, bits [31:29]

The encoding of this field depends upon the value in HPPIV as described below:

- If HPPIV is 0, this field is **RES0**.
- If HPPIV is 1, this field contains valid information.

| TYPE | Meaning |
| --- | --- |
| 0b010 | LPI |
| 0b011 | SPI |

All other values are reserved.

#### Bits [28:24]

Reserved, **RES0**.

#### ID, bits [23:0]

The encoding of this field depends upon the value in HPPIV as described below:

- If HPPIV is 0, this field is **RES0**.
- If HPPIV is 1, this field contains valid information.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0250` from IRS_CONFIG_FRAME

- When IRS_VPE_STATUSR.[V,IDLE] != '11', accesses to this register are **UNKNOWN/WI**.
- Otherwise, accesses to this register are **RO**.
