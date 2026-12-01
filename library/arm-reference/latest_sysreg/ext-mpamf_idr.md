# MPAMF_IDR — MPAM Features Identification Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-mpamf_idr.html)

Indicates which memory partitioning and monitoring features are present on this MSC.

### Configuration

The power domain of MPAMF_IDR is **IMPLEMENTATION DEFINED**.

This register is present only when FEAT_MPAMv2_MSC is implemented, or FEAT_MPAMv0p1 is implemented, or FEAT_MPAMv1p0 is implemented. Otherwise, direct accesses to MPAMF_IDR are **RES0**.

If FEAT_MPAMv1p0 or FEAT_MPAMv0p1 is implemented, the following statements apply:

- MPAMF_IDR_s indicates the MPAM features accessed from the Secure MPAM feature page.
- MPAMF_IDR_ns indicates the MPAM features accessed from the Non-secure MPAM feature page.

If both FEAT_MPAMv1p0 or FEAT_MPAMv0p1 is implemented and FEAT_RME are implemented, the following statements apply:

- MPAMF_IDR_rt indicates the MPAM features accessed from the Root MPAM feature page.
- MPAMF_IDR_rl indicates the MPAM features accessed from the Realm MPAM feature page.

If any one of these features is implemented:

- FEAT_MPAMv0p1
- FEAT_MPAMv1p1
- FEAT_MPAMv2_MSC

then, the following statements apply:

- When MPAMF_IDR.HAS_RIS is 1, some fields in this register give information for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS. The description of every field that is affected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS has that information within the field description.

The power and reset domain of each MSC component is specific to that component.

### Attributes

MPAMF_IDR is a:

- 64-bit register when FEAT_MPAMv2_MSC is implemented
- 64-bit register when FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p1 is implemented
- 32-bit register otherwise

## Field descriptions

### MPAMv2 variant when FEAT_MPAMv2_MSC is implemented:

| Bits | Field |
| --- | --- |
| `[63:60]` | RES0 |
| `[59:56]` | RIS_MAX |
| `[55]` | PAS_CFG |
| `[54]` | HAS_PARTID_NRW |
| `[53]` | HAS_MSMON |
| `[52]` | HAS_IMPL_IDR |
| `[51]` | HAS_PRI_PART |
| `[50]` | HAS_MBW_PART |
| `[49]` | HAS_CPOR_PART |
| `[48]` | HAS_CCAP_PART |
| `[47]` | RES0 |
| `[46]` | HAS_DEFAULT_PARTID |
| `[45]` | HAS_OUT_TL |
| `[44]` | HAS_IN_TL |
| `[43]` | HAS_NFU |
| `[42]` | HAS_ENDIS |
| `[41]` | RES0 |
| `[40]` | HAS_ERR_MSI |
| `[39]` | HAS_ESR |
| `[38]` | RES0 |
| `[37]` | NO_IMPL_MSMON |
| `[36]` | NO_IMPL_PART |
| `[35:33]` | RES0 |
| `[32]` | HAS_RIS |
| `[31:16]` | PMG_MAX |
| `[15:0]` | PARTID_MAX |

#### Bits [63:60]

Reserved, **RES0**.

#### RIS_MAX, bits [59:56] when MPAMF_IDR.HAS_RIS == '1'

Maximum RIS value supported in [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md). Must be `0b0000` if [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS == 0.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### PAS_CFG, bit [55] when FEAT_RME is implemented

States support for configuring the physical address space of the feature page.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| PAS_CFG | Meaning |
| --- | --- |
| 0b0 | Support for configuring the physical address space of the feature page is not implemented. |
| 0b1 | Support for configuring the physical address space of the feature page is implemented. |

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### HAS_PARTID_NRW, bit [54] (MPAMv2 variant)

Has PARTID Narrowing.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_PARTID_NRW | Meaning |
| --- | --- |
| 0b0 | Does not have [MPAMF_PARTID_NRW_IDR](ext-mpamf_partid_nrw_idr.md), [MPAMCFG_INTPARTID](ext-mpamcfg_intpartid.md), or intPARTID mapping support. |
| 0b1 | Supports the [MPAMF_PARTID_NRW_IDR](ext-mpamf_partid_nrw_idr.md), [MPAMCFG_INTPARTID](ext-mpamcfg_intpartid.md) registers. |

Access to this field is **RO**.

#### HAS_MSMON, bit [53] (MPAMv2 variant)

Has resource Monitors. Indicates whether this MSC has MPAM resource monitors.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_MSMON | Meaning |
| --- | --- |
| 0b0 | Does not support MPAM resource monitoring by groups or [MPAMF_MSMON_IDR](ext-mpamf_msmon_idr.md). |
| 0b1 | Supports resource monitoring by matching a combination of PARTID and PMG. See [MPAMF_MSMON_IDR](ext-mpamf_msmon_idr.md). |

Access to this field is **RO**.

#### HAS_IMPL_IDR, bit [52] (MPAMv2 variant)

Has [MPAMF_IMPL_IDR](ext-mpamf_impl_idr.md). Indicates whether this MSC has the **IMPLEMENTATION SPECIFIC** MPAM features register, [MPAMF_IMPL_IDR](ext-mpamf_impl_idr.md).

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_IMPL_IDR | Meaning |
| --- | --- |
| 0b0 | Does not have [MPAMF_IMPL_IDR](ext-mpamf_impl_idr.md). |
| 0b1 | Has [MPAMF_IMPL_IDR](ext-mpamf_impl_idr.md). |

Access to this field is **RO**.

#### HAS_PRI_PART, bit [51] (MPAMv2 variant)

Has Priority Partitioning. Indicates that MPAM priority partitioning is implemented and [MPAMF_PRI_IDR](ext-mpamf_pri_idr.md) exists.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_PRI_PART | Meaning |
| --- | --- |
| 0b0 | Does not support priority partitioning or have [MPAMF_PRI_IDR](ext-mpamf_pri_idr.md). |
| 0b1 | Has priority partitioning and [MPAMF_PRI_IDR](ext-mpamf_pri_idr.md). |

Access to this field is **RO**.

#### HAS_MBW_PART, bit [50] (MPAMv2 variant)

Has Memory Bandwidth Partitioning. Indicates whether this MSC implements MPAM memory bandwidth partitioning and [MPAMF_MBW_IDR](ext-mpamf_mbw_idr.md).

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_MBW_PART | Meaning |
| --- | --- |
| 0b0 | Does not support memory bandwidth partitioning or have [MPAMF_MBW_IDR](ext-mpamf_mbw_idr.md) register. |
| 0b1 | Has [MPAMF_MBW_IDR](ext-mpamf_mbw_idr.md) register. |

Access to this field is **RO**.

#### HAS_CPOR_PART, bit [49] (MPAMv2 variant)

Has Cache Portion Partitioning. Indicates whether this MSC implements MPAM cache portion partitioning and [MPAMF_CPOR_IDR](ext-mpamf_cpor_idr.md).

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_CPOR_PART | Meaning |
| --- | --- |
| 0b0 | Does not support cache portion partitioning or have [MPAMF_CPOR_IDR](ext-mpamf_cpor_idr.md) or [MPAMCFG_CPBM\<n\>](ext-mpamcfg_cpbmn.md) registers. |
| 0b1 | Has [MPAMF_CPOR_IDR](ext-mpamf_cpor_idr.md) and [MPAMCFG_CPBM\<n\>](ext-mpamcfg_cpbmn.md) registers. |

Access to this field is **RO**.

#### HAS_CCAP_PART, bit [48] (MPAMv2 variant)

Has Cache Capacity Partitioning. Indicates whether this MSC implements MPAM cache capacity partitioning and the [MPAMF_CCAP_IDR](ext-mpamf_ccap_idr.md) and [MPAMCFG_CMAX](ext-mpamcfg_cmax.md) registers.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_CCAP_PART | Meaning |
| --- | --- |
| 0b0 | Does not support cache capacity partitioning or have [MPAMF_CCAP_IDR](ext-mpamf_ccap_idr.md) and [MPAMCFG_CMAX](ext-mpamcfg_cmax.md) registers. |
| 0b1 | Has [MPAMF_CCAP_IDR](ext-mpamf_ccap_idr.md) and [MPAMCFG_CMAX](ext-mpamcfg_cmax.md) registers. |

Access to this field is **RO**.

#### Bit [47]

Reserved, **RES0**.

#### HAS_DEFAULT_PARTID, bit [46]

Indicates support in an MSC for a default resource control configuration.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_DEFAULT_PARTID | Meaning |
| --- | --- |
| 0b0 | The default resource control configuration is not supported. |
| 0b1 | The default resource control configuration is supported. |

FEAT_MPAM_MSC_DCTRL implements the functionality identified by the value 1.

Access to this field is **RO**.

#### HAS_OUT_TL, bit [45]

Has egress translation. Indicates that this MSC supports egress MPAM information bundle manipulation.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_OUT_TL | Meaning |
| --- | --- |
| 0b0 | MPAM information bundle manipulation for egress translation is not supported. |
| 0b1 | MPAM information bundle manipulation for egress translation is supported. |

Access to this field is **RO**.

#### HAS_IN_TL, bit [44]

Has ingress translation. Indicates that this MSC supports ingress MPAM information bundle manipulation.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_IN_TL | Meaning |
| --- | --- |
| 0b0 | MPAM information bundle manipulation for ingress translation is not supported. |
| 0b1 | MPAM information bundle manipulation for ingress translation is supported. |

Access to this field is **RO**.

#### HAS_NFU, bit [43]

Has No Future Use field in [MPAMCFG_DIS](ext-mpamcfg_dis.md). Indicates that [MPAMCFG_DIS](ext-mpamcfg_dis.md).NFU is implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_NFU | Meaning |
| --- | --- |
| 0b0 | [MPAMCFG_DIS](ext-mpamcfg_dis.md).NFU is not implemented. A PARTID disabled through access to MPAMCFG_DIS must preserve the control settings of the disabled PARTID. |
| 0b1 | Implements [MPAMCFG_DIS](ext-mpamcfg_dis.md).NFU. A PARTID disabled with NFU as 1 may have its control settings forgotten. |

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_ENDIS is 0, this field must also be 0.

This field must be the same in each instance of this register and for any value in [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

Access to this field is **RO**.

#### HAS_ENDIS, bit [42]

Has PARTID enable and disable. Indicates that this MSC supports PARTID disable and enable using [MPAMCFG_DIS](ext-mpamcfg_dis.md), [MPAMCFG_EN](ext-mpamcfg_en.md) and [MPAMCFG_EN_FLAGS](ext-mpamcfg_en_flags.md) registers.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_ENDIS | Meaning |
| --- | --- |
| 0b0 | Does not support PARTID enable and disable functionality, and [MPAMCFG_EN](ext-mpamcfg_en.md), [MPAMCFG_DIS](ext-mpamcfg_dis.md) and [MPAMCFG_EN_FLAGS](ext-mpamcfg_en_flags.md) registers are not implemented. |
| 0b1 | Supports PARTID enable and disable through the [MPAMCFG_EN](ext-mpamcfg_en.md), [MPAMCFG_DIS](ext-mpamcfg_dis.md) and [MPAMCFG_EN_FLAGS](ext-mpamcfg_en_flags.md) registers. |

All three registers must be implemented when this field is 1, [MPAMCFG_EN](ext-mpamcfg_en.md), [MPAMCFG_DIS](ext-mpamcfg_dis.md), and [MPAMCFG_EN_FLAGS](ext-mpamcfg_en_flags.md).

This field must be the same in each instance of this register and for any value in [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

Access to this field is **RO**.

#### Bit [41]

Reserved, **RES0**.

#### HAS_ERR_MSI, bit [40]

Has support for MSI writes to signal MPAM error interrupts. These registers are implemented: [MPAMF_ERR_MSI_ADDR_L](ext-mpamf_err_msi_addr_l.md), [MPAMF_ERR_MSI_ADDR_H](ext-mpamf_err_msi_addr_h.md), [MPAMF_ERR_MSI_ATTR](ext-mpamf_err_msi_attr.md), [MPAMF_ERR_MSI_DATA](ext-mpamf_err_msi_data.md), and [MPAMF_ERR_MSI_MPAM](ext-mpamf_err_msi_mpam.md).

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_ERR_MSI | Meaning |
| --- | --- |
| 0b0 | [MPAMF_ERR_MSI_ADDR_L](ext-mpamf_err_msi_addr_l.md), [MPAMF_ERR_MSI_ADDR_H](ext-mpamf_err_msi_addr_h.md), [MPAMF_ERR_MSI_ATTR](ext-mpamf_err_msi_attr.md), [MPAMF_ERR_MSI_DATA](ext-mpamf_err_msi_data.md), and [MPAMF_ERR_MSI_MPAM](ext-mpamf_err_msi_mpam.md) registers are not implemented. |
| 0b1 | [MPAMF_ERR_MSI_ADDR_L](ext-mpamf_err_msi_addr_l.md), [MPAMF_ERR_MSI_ADDR_H](ext-mpamf_err_msi_addr_h.md), [MPAMF_ERR_MSI_ATTR](ext-mpamf_err_msi_attr.md), [MPAMF_ERR_MSI_DATA](ext-mpamf_err_msi_data.md), and [MPAMF_ERR_MSI_MPAM](ext-mpamf_err_msi_mpam.md) are implemented and can be used to generate writes to signal error interrupts. |

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_ESR is 0, this bit must also be 0.

Access to this field is **RO**.

#### HAS_ESR, bit [39]

[MPAMF_ESR](ext-mpamf_esr.md) is implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_ESR | Meaning |
| --- | --- |
| 0b0 | [MPAMF_ESR](ext-mpamf_esr.md), [MPAMF_ECR](ext-mpamf_ecr.md), and MPAM error handling are not implemented. |
| 0b1 | [MPAMF_ESR](ext-mpamf_esr.md), [MPAMF_ECR](ext-mpamf_ecr.md), and MPAM error handling are implemented. |

If an MSC cannot encounter any of the error conditions listed in MPAM MSC Errors of Arm® Memory System Resource Partitioning and Monitoring (MPAM) System Component Specification (ARM IHI 0099), both the MPAMF_ESR and [MPAMF_ECR](ext-mpamf_ecr.md) must be RAZ/WI.

Access to this field is **RO**.

#### Bit [38]

Reserved, **RES0**.

#### NO_IMPL_MSMON, bit [37] when MPAMF_IDR.HAS_IMPL_IDR == '1'

[MPAMF_IMPL_IDR](ext-mpamf_impl_idr.md) defines no **IMPLEMENTATION DEFINED** resource monitors.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| NO_IMPL_MSMON | Meaning |
| --- | --- |
| 0b0 | [MPAMF_IMPL_IDR](ext-mpamf_impl_idr.md) defines at least one **IMPLEMENTATION DEFINED** resource monitor. |
| 0b1 | [MPAMF_IMPL_IDR](ext-mpamf_impl_idr.md) does not define any **IMPLEMENTATION DEFINED** resource monitors. |

If MPAMF_IDR.RIS is 1, this field indicates the presence of **IMPLEMENTATION DEFINED** resource monitors described in [MPAMF_IMPL_IDR](ext-mpamf_impl_idr.md) for the selected resource instance.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### NO_IMPL_PART, bit [36] when MPAMF_IDR.HAS_IMPL_IDR == '1'

[MPAMF_IMPL_IDR](ext-mpamf_impl_idr.md) defines no **IMPLEMENTATION DEFINED** resource controls.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| NO_IMPL_PART | Meaning |
| --- | --- |
| 0b0 | [MPAMF_IMPL_IDR](ext-mpamf_impl_idr.md) defines at least one **IMPLEMENTATION DEFINED** resource control. |
| 0b1 | [MPAMF_IMPL_IDR](ext-mpamf_impl_idr.md) does not define any **IMPLEMENTATION DEFINED** resource controls. |

If MPAMF_IDR.RIS is 1, this field indicates the presence of **IMPLEMENTATION DEFINED** resource controls described in [MPAMF_IMPL_IDR](ext-mpamf_impl_idr.md) for the selected resource instance.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### Bits [35:33]

Reserved, **RES0**.

#### HAS_RIS, bit [32]

Has resource instance selector. Indicates that [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md) contains the RIS field that selects a resource instance to control.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_RIS | Meaning |
| --- | --- |
| 0b0 | [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md) does not implement the [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS field or multiple resource instance support. |
| 0b1 | [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md) implements the [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS field and MPAM resource instance numbers up to and including MPAMF_IDR.RIS_MAX. |

Access to this field is **RO**.

#### PMG_MAX, bits [31:16] (MPAMv2 variant)

Maximum supported value of PMG.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### PARTID_MAX, bits [15:0]

Maximum supported value of PARTID.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

### MPAMv0or1p1 variant when FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p1 is implemented:

| Bits | Field |
| --- | --- |
| `[63:60]` | RES0 |
| `[59:56]` | RIS_MAX |
| `[55:47]` | RES0 |
| `[46]` | HAS_DEFAULT_PARTID |
| `[45]` | HAS_OUT_TL |
| `[44]` | HAS_IN_TL |
| `[43]` | HAS_NFU |
| `[42]` | HAS_ENDIS |
| `[41]` | SP4 |
| `[40]` | HAS_ERR_MSI |
| `[39]` | HAS_ESR |
| `[38]` | HAS_EXTD_ESR |
| `[37]` | NO_IMPL_MSMON |
| `[36]` | NO_IMPL_PART |
| `[35:33]` | RES0 |
| `[32]` | HAS_RIS |
| `[31]` | HAS_PARTID_NRW |
| `[30]` | HAS_MSMON |
| `[29]` | HAS_IMPL_IDR |
| `[28]` | EXT |
| `[27]` | HAS_PRI_PART |
| `[26]` | HAS_MBW_PART |
| `[25]` | HAS_CPOR_PART |
| `[24]` | HAS_CCAP_PART |
| `[23:16]` | PMG_MAX |
| `[15:0]` | PARTID_MAX |

#### Bits [63:60]

Reserved, **RES0**.

#### RIS_MAX, bits [59:56] when MPAMF_IDR.EXT == '1' and MPAMF_IDR.HAS_RIS == '1'

Maximum RIS value supported in [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md). Must be `0b0000` if [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS == 0.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### Bits [55:47]

Reserved, **RES0**.

#### HAS_DEFAULT_PARTID, bit [46] when MPAMF_IDR.EXT == '1'

Indicates support in an MSC for a default resource control configuration.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_DEFAULT_PARTID | Meaning |
| --- | --- |
| 0b0 | The default resource control configuration is not supported. |
| 0b1 | The default resource control configuration is supported. |

FEAT_MPAM_MSC_DCTRL implements the functionality identified by the value 1.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### HAS_OUT_TL, bit [45] when MPAMF_IDR.EXT == '1'

Has egress translation. Indicates that this MSC supports egress MPAM information bundle manipulation.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_OUT_TL | Meaning |
| --- | --- |
| 0b0 | MPAM information bundle manipulation for egress translation is not supported. |
| 0b1 | MPAM information bundle manipulation for egress translation is supported. |

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### HAS_IN_TL, bit [44] when MPAMF_IDR.EXT == '1'

Has ingress translation. Indicates that this MSC supports ingress MPAM information bundle manipulation.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_IN_TL | Meaning |
| --- | --- |
| 0b0 | MPAM information bundle manipulation for ingress translation is not supported. |
| 0b1 | MPAM information bundle manipulation for ingress translation is supported. |

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### HAS_NFU, bit [43] when MPAMF_IDR.EXT == '1'

Has No Future Use field in [MPAMCFG_DIS](ext-mpamcfg_dis.md). Indicates that [MPAMCFG_DIS](ext-mpamcfg_dis.md).NFU is implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_NFU | Meaning |
| --- | --- |
| 0b0 | [MPAMCFG_DIS](ext-mpamcfg_dis.md).NFU is not implemented. A PARTID disabled through access to MPAMCFG_DIS must preserve the control settings of the disabled PARTID. |
| 0b1 | Implements [MPAMCFG_DIS](ext-mpamcfg_dis.md).NFU. A PARTID disabled with NFU as 1 may have its control settings forgotten. |

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_ENDIS is 0, this field must also be 0.

This field must be the same in each instance of this register and for any value in [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### HAS_ENDIS, bit [42] when MPAMF_IDR.EXT == '1'

Has PARTID enable and disable. Indicates that this MSC supports PARTID disable and enable using [MPAMCFG_DIS](ext-mpamcfg_dis.md), [MPAMCFG_EN](ext-mpamcfg_en.md) and [MPAMCFG_EN_FLAGS](ext-mpamcfg_en_flags.md) registers.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_ENDIS | Meaning |
| --- | --- |
| 0b0 | Does not support PARTID enable and disable functionality, and [MPAMCFG_EN](ext-mpamcfg_en.md), [MPAMCFG_DIS](ext-mpamcfg_dis.md) and [MPAMCFG_EN_FLAGS](ext-mpamcfg_en_flags.md) registers are not implemented. |
| 0b1 | Supports PARTID enable and disable through the [MPAMCFG_EN](ext-mpamcfg_en.md), [MPAMCFG_DIS](ext-mpamcfg_dis.md) and [MPAMCFG_EN_FLAGS](ext-mpamcfg_en_flags.md) registers. |

All three registers must be implemented when this field is 1, [MPAMCFG_EN](ext-mpamcfg_en.md), [MPAMCFG_DIS](ext-mpamcfg_dis.md), and [MPAMCFG_EN_FLAGS](ext-mpamcfg_en_flags.md).

This field must be the same in each instance of this register and for any value in [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### SP4, bit [41] when MPAMF_IDR.EXT == '1' and FEAT_RME is implemented

Indicates whether this MSC supports 4 PARTID spaces.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SP4 | Meaning |
| --- | --- |
| 0b0 | This MSC supports two PARTID spaces. |
| 0b1 | This MSC supports four PARTID spaces. |

This field must read the same in each instance of this register and for any value in [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### HAS_ERR_MSI, bit [40] when MPAMF_IDR.EXT == '1'

Has support for MSI writes to signal MPAM error interrupts. These registers are implemented: [MPAMF_ERR_MSI_ADDR_L](ext-mpamf_err_msi_addr_l.md), [MPAMF_ERR_MSI_ADDR_H](ext-mpamf_err_msi_addr_h.md), [MPAMF_ERR_MSI_ATTR](ext-mpamf_err_msi_attr.md), [MPAMF_ERR_MSI_DATA](ext-mpamf_err_msi_data.md), and [MPAMF_ERR_MSI_MPAM](ext-mpamf_err_msi_mpam.md).

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_ERR_MSI | Meaning |
| --- | --- |
| 0b0 | [MPAMF_ERR_MSI_ADDR_L](ext-mpamf_err_msi_addr_l.md), [MPAMF_ERR_MSI_ADDR_H](ext-mpamf_err_msi_addr_h.md), [MPAMF_ERR_MSI_ATTR](ext-mpamf_err_msi_attr.md), [MPAMF_ERR_MSI_DATA](ext-mpamf_err_msi_data.md), and [MPAMF_ERR_MSI_MPAM](ext-mpamf_err_msi_mpam.md) registers are not implemented. |
| 0b1 | [MPAMF_ERR_MSI_ADDR_L](ext-mpamf_err_msi_addr_l.md), [MPAMF_ERR_MSI_ADDR_H](ext-mpamf_err_msi_addr_h.md), [MPAMF_ERR_MSI_ATTR](ext-mpamf_err_msi_attr.md), [MPAMF_ERR_MSI_DATA](ext-mpamf_err_msi_data.md), and [MPAMF_ERR_MSI_MPAM](ext-mpamf_err_msi_mpam.md) are implemented and can be used to generate writes to signal error interrupts. |

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_ESR is 0, this bit must also be 0.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### HAS_ESR, bit [39] when MPAMF_IDR.EXT == '1'

[MPAMF_ESR](ext-mpamf_esr.md) is implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_ESR | Meaning |
| --- | --- |
| 0b0 | [MPAMF_ESR](ext-mpamf_esr.md), [MPAMF_ECR](ext-mpamf_ecr.md), and MPAM error handling are not implemented. |
| 0b1 | [MPAMF_ESR](ext-mpamf_esr.md), [MPAMF_ECR](ext-mpamf_ecr.md), and MPAM error handling are implemented. |

If an MSC cannot encounter any of the error conditions listed in MPAM MSC Errors of Arm® Memory System Resource Partitioning and Monitoring (MPAM) System Component Specification (ARM IHI 0099), both the MPAMF_ESR and [MPAMF_ECR](ext-mpamf_ecr.md) must be RAZ/WI.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### HAS_EXTD_ESR, bit [38] when MPAMF_IDR.EXT == '1'

[MPAMF_ESR](ext-mpamf_esr.md) is 64 bits.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_EXTD_ESR | Meaning |
| --- | --- |
| 0b0 | [MPAMF_ESR](ext-mpamf_esr.md) is 32 bits. |
| 0b1 | [MPAMF_ESR](ext-mpamf_esr.md) is 64 bits. |

When [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS and [MPAMF_IDR](ext-mpamf_idr.md).HAS_ESR, this field must be 1.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### NO_IMPL_MSMON, bit [37] when MPAMF_IDR.EXT == '1' and MPAMF_IDR.HAS_IMPL_IDR == '1'

[MPAMF_IMPL_IDR](ext-mpamf_impl_idr.md) defines no **IMPLEMENTATION DEFINED** resource monitors.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| NO_IMPL_MSMON | Meaning |
| --- | --- |
| 0b0 | [MPAMF_IMPL_IDR](ext-mpamf_impl_idr.md) defines at least one **IMPLEMENTATION DEFINED** resource monitor. |
| 0b1 | [MPAMF_IMPL_IDR](ext-mpamf_impl_idr.md) does not define any **IMPLEMENTATION DEFINED** resource monitors. |

If MPAMF_IDR.RIS is 1, this field indicates the presence of **IMPLEMENTATION DEFINED** resource monitors described in [MPAMF_IMPL_IDR](ext-mpamf_impl_idr.md) for the selected resource instance.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### NO_IMPL_PART, bit [36] when MPAMF_IDR.EXT == '1' and MPAMF_IDR.HAS_IMPL_IDR == '1'

[MPAMF_IMPL_IDR](ext-mpamf_impl_idr.md) defines no **IMPLEMENTATION DEFINED** resource controls.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| NO_IMPL_PART | Meaning |
| --- | --- |
| 0b0 | [MPAMF_IMPL_IDR](ext-mpamf_impl_idr.md) defines at least one **IMPLEMENTATION DEFINED** resource control. |
| 0b1 | [MPAMF_IMPL_IDR](ext-mpamf_impl_idr.md) does not define any **IMPLEMENTATION DEFINED** resource controls. |

If MPAMF_IDR.RIS is 1, this field indicates the presence of **IMPLEMENTATION DEFINED** resource controls described in [MPAMF_IMPL_IDR](ext-mpamf_impl_idr.md) for the selected resource instance.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### Bits [35:33]

Reserved, **RES0**.

#### HAS_RIS, bit [32] when MPAMF_IDR.EXT == '1'

Has resource instance selector. Indicates that [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md) contains the RIS field that selects a resource instance to control.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_RIS | Meaning |
| --- | --- |
| 0b0 | [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md) does not implement the [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS field or multiple resource instance support. |
| 0b1 | [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md) implements the [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS field and MPAM resource instance numbers up to and including MPAMF_IDR.RIS_MAX. |

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### HAS_PARTID_NRW, bit [31] (MPAMv0or1p1 variant)

Has PARTID Narrowing.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_PARTID_NRW | Meaning |
| --- | --- |
| 0b0 | Does not have [MPAMF_PARTID_NRW_IDR](ext-mpamf_partid_nrw_idr.md), [MPAMCFG_INTPARTID](ext-mpamcfg_intpartid.md), or intPARTID mapping support. |
| 0b1 | Supports the [MPAMF_PARTID_NRW_IDR](ext-mpamf_partid_nrw_idr.md), [MPAMCFG_INTPARTID](ext-mpamcfg_intpartid.md) registers. |

Access to this field is **RO**.

#### HAS_MSMON, bit [30] (MPAMv0or1p1 variant)

Has resource Monitors. Indicates whether this MSC has MPAM resource monitors.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_MSMON | Meaning |
| --- | --- |
| 0b0 | Does not support MPAM resource monitoring by groups or [MPAMF_MSMON_IDR](ext-mpamf_msmon_idr.md). |
| 0b1 | Supports resource monitoring by matching a combination of PARTID and PMG. See [MPAMF_MSMON_IDR](ext-mpamf_msmon_idr.md). |

Access to this field is **RO**.

#### HAS_IMPL_IDR, bit [29] (MPAMv0or1p1 variant)

Has [MPAMF_IMPL_IDR](ext-mpamf_impl_idr.md). Indicates whether this MSC has the **IMPLEMENTATION SPECIFIC** MPAM features register, [MPAMF_IMPL_IDR](ext-mpamf_impl_idr.md).

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_IMPL_IDR | Meaning |
| --- | --- |
| 0b0 | Does not have [MPAMF_IMPL_IDR](ext-mpamf_impl_idr.md). |
| 0b1 | Has [MPAMF_IMPL_IDR](ext-mpamf_impl_idr.md). |

Access to this field is **RO**.

#### EXT, bit [28]

Extended MPAMF_IDR.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| EXT | Meaning |
| --- | --- |
| 0b0 | MPAMF_IDR has no defined bits in [63:32]. The register is effectively 32 bits. |
| 0b1 | MPAMF_IDR has bits defined in [63:32]. The register is 64 bits. |

Access to this field is **RO**.

#### HAS_PRI_PART, bit [27] (MPAMv0or1p1 variant)

Has Priority Partitioning. Indicates that MPAM priority partitioning is implemented and [MPAMF_PRI_IDR](ext-mpamf_pri_idr.md) exists.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_PRI_PART | Meaning |
| --- | --- |
| 0b0 | Does not support priority partitioning or have [MPAMF_PRI_IDR](ext-mpamf_pri_idr.md). |
| 0b1 | Has priority partitioning and [MPAMF_PRI_IDR](ext-mpamf_pri_idr.md). |

If MPAMF_IDR.RIS is 1, this field indicates the presence of priority partitioning resource controls as described in [MPAMF_PRI_IDR](ext-mpamf_pri_idr.md) for the selected resource instance.

Access to this field is **RO**.

#### HAS_MBW_PART, bit [26] (MPAMv0or1p1 variant)

Has Memory Bandwidth Partitioning. Indicates whether this MSC implements MPAM memory bandwidth partitioning and [MPAMF_MBW_IDR](ext-mpamf_mbw_idr.md).

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_MBW_PART | Meaning |
| --- | --- |
| 0b0 | Does not support memory bandwidth partitioning or have [MPAMF_MBW_IDR](ext-mpamf_mbw_idr.md) register. |
| 0b1 | Has [MPAMF_MBW_IDR](ext-mpamf_mbw_idr.md) register. |

If MPAMF_IDR.RIS is 1, this field indicates the presence of memory bandwidth partitioning resource controls as described in [MPAMF_MBW_IDR](ext-mpamf_mbw_idr.md) for the selected resource instance.

Access to this field is **RO**.

#### HAS_CPOR_PART, bit [25] (MPAMv0or1p1 variant)

Has Cache Portion Partitioning. Indicates whether this MSC implements MPAM cache portion partitioning and [MPAMF_CPOR_IDR](ext-mpamf_cpor_idr.md).

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_CPOR_PART | Meaning |
| --- | --- |
| 0b0 | Does not support cache portion partitioning or have [MPAMF_CPOR_IDR](ext-mpamf_cpor_idr.md) or [MPAMCFG_CPBM\<n\>](ext-mpamcfg_cpbmn.md) registers. |
| 0b1 | Has [MPAMF_CPOR_IDR](ext-mpamf_cpor_idr.md) and [MPAMCFG_CPBM\<n\>](ext-mpamcfg_cpbmn.md) registers. |

If MPAMF_IDR.RIS is 1, this field indicates the presence of cache portion partitioning resource controls as described in [MPAMF_CPOR_IDR](ext-mpamf_cpor_idr.md) for the selected resource instance.

Access to this field is **RO**.

#### HAS_CCAP_PART, bit [24] (MPAMv0or1p1 variant)

Has Cache Capacity Partitioning. Indicates whether this MSC implements MPAM cache capacity partitioning and the [MPAMF_CCAP_IDR](ext-mpamf_ccap_idr.md) and [MPAMCFG_CMAX](ext-mpamcfg_cmax.md) registers.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_CCAP_PART | Meaning |
| --- | --- |
| 0b0 | Does not support cache capacity partitioning or have [MPAMF_CCAP_IDR](ext-mpamf_ccap_idr.md) and [MPAMCFG_CMAX](ext-mpamcfg_cmax.md) registers. |
| 0b1 | Has [MPAMF_CCAP_IDR](ext-mpamf_ccap_idr.md) and [MPAMCFG_CMAX](ext-mpamcfg_cmax.md) registers. |

If MPAMF_IDR.RIS is 1, this field indicates the presence of cache capacity partitioning resource controls as described in [MPAMF_CCAP_IDR](ext-mpamf_ccap_idr.md) for the selected resource instance.

Access to this field is **RO**.

#### PMG_MAX, bits [23:16] (MPAMv0or1p1 variant)

Maximum supported value of PMG.

The value of this field is permitted to vary between the instances of [MPAMF_IDR](ext-mpamf_idr.md), each reporting the maximum supported PMG value in the PARTID space associated with that instance.

In MPAMF_IDR_s, this field is permitted to report the maximum PMG value for the Non-secure PARTID space or for the Secure PARTID space. The maximum PMG value for the Secure PARTID space can be read from [MPAMF_SIDR](ext-mpamf_sidr.md).PMG_MAX.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### PARTID_MAX, bits [15:0]

Maximum supported value of PARTID.

The value of this field is permitted to vary between the instances of [MPAMF_IDR](ext-mpamf_idr.md), each reporting the maximum supported PARTID value in the PARTID space associated with that instance.

In MPAMF_IDR_s, this field is permitted to report the maximum PARTID value for the Non-secure PARTID space or for the Secure PARTID space. The maximum PARTID value for the Secure PARTID space can be read from [MPAMF_SIDR](ext-mpamf_sidr.md).PARTID_MAX.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

### MPAMv0or1px variant otherwise:

| Bits | Field |
| --- | --- |
| `[31]` | HAS_PARTID_NRW |
| `[30]` | HAS_MSMON |
| `[29]` | HAS_IMPL_IDR |
| `[28]` | RES0 |
| `[27]` | HAS_PRI_PART |
| `[26]` | HAS_MBW_PART |
| `[25]` | HAS_CPOR_PART |
| `[24]` | HAS_CCAP_PART |
| `[23:16]` | PMG_MAX |
| `[15:0]` | PARTID_MAX |

#### HAS_PARTID_NRW, bit [31] (MPAMv0or1px variant)

Has PARTID Narrowing.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_PARTID_NRW | Meaning |
| --- | --- |
| 0b0 | Does not have [MPAMF_PARTID_NRW_IDR](ext-mpamf_partid_nrw_idr.md), [MPAMCFG_INTPARTID](ext-mpamcfg_intpartid.md), or intPARTID mapping support. |
| 0b1 | Supports the [MPAMF_PARTID_NRW_IDR](ext-mpamf_partid_nrw_idr.md), [MPAMCFG_INTPARTID](ext-mpamcfg_intpartid.md) registers. |

Access to this field is **RO**.

#### HAS_MSMON, bit [30] (MPAMv0or1px variant)

Has resource Monitors. Indicates whether this MSC has MPAM resource monitors.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_MSMON | Meaning |
| --- | --- |
| 0b0 | Does not support MPAM resource monitoring by groups or [MPAMF_MSMON_IDR](ext-mpamf_msmon_idr.md). |
| 0b1 | Supports resource monitoring by matching a combination of PARTID and PMG. See [MPAMF_MSMON_IDR](ext-mpamf_msmon_idr.md). |

Access to this field is **RO**.

#### HAS_IMPL_IDR, bit [29] (MPAMv0or1px variant)

Has [MPAMF_IMPL_IDR](ext-mpamf_impl_idr.md). Indicates whether this MSC has the **IMPLEMENTATION SPECIFIC** MPAM features register, [MPAMF_IMPL_IDR](ext-mpamf_impl_idr.md).

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_IMPL_IDR | Meaning |
| --- | --- |
| 0b0 | Does not have [MPAMF_IMPL_IDR](ext-mpamf_impl_idr.md). |
| 0b1 | Has [MPAMF_IMPL_IDR](ext-mpamf_impl_idr.md). |

Access to this field is **RO**.

#### Bit [28]

Reserved, **RES0**.

#### HAS_PRI_PART, bit [27] (MPAMv0or1px variant)

Has Priority Partitioning. Indicates that MPAM priority partitioning is implemented and [MPAMF_PRI_IDR](ext-mpamf_pri_idr.md) exists.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_PRI_PART | Meaning |
| --- | --- |
| 0b0 | Does not support priority partitioning or have [MPAMF_PRI_IDR](ext-mpamf_pri_idr.md). |
| 0b1 | Has priority partitioning and [MPAMF_PRI_IDR](ext-mpamf_pri_idr.md). |

Access to this field is **RO**.

#### HAS_MBW_PART, bit [26] (MPAMv0or1px variant)

Has Memory Bandwidth Partitioning. Indicates whether this MSC implements MPAM memory bandwidth partitioning and [MPAMF_MBW_IDR](ext-mpamf_mbw_idr.md).

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_MBW_PART | Meaning |
| --- | --- |
| 0b0 | Does not support memory bandwidth partitioning or have [MPAMF_MBW_IDR](ext-mpamf_mbw_idr.md) register. |
| 0b1 | Has [MPAMF_MBW_IDR](ext-mpamf_mbw_idr.md) register. |

Access to this field is **RO**.

#### HAS_CPOR_PART, bit [25] (MPAMv0or1px variant)

Has Cache Portion Partitioning. Indicates whether this MSC implements MPAM cache portion partitioning and [MPAMF_CPOR_IDR](ext-mpamf_cpor_idr.md).

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_CPOR_PART | Meaning |
| --- | --- |
| 0b0 | Does not support cache portion partitioning or have [MPAMF_CPOR_IDR](ext-mpamf_cpor_idr.md) or [MPAMCFG_CPBM\<n\>](ext-mpamcfg_cpbmn.md) registers. |
| 0b1 | Has [MPAMF_CPOR_IDR](ext-mpamf_cpor_idr.md) and [MPAMCFG_CPBM\<n\>](ext-mpamcfg_cpbmn.md) registers. |

Access to this field is **RO**.

#### HAS_CCAP_PART, bit [24] (MPAMv0or1px variant)

Has Cache Capacity Partitioning. Indicates whether this MSC implements MPAM cache capacity partitioning and the [MPAMF_CCAP_IDR](ext-mpamf_ccap_idr.md) and [MPAMCFG_CMAX](ext-mpamcfg_cmax.md) registers.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_CCAP_PART | Meaning |
| --- | --- |
| 0b0 | Does not support cache capacity partitioning or have [MPAMF_CCAP_IDR](ext-mpamf_ccap_idr.md) and [MPAMCFG_CMAX](ext-mpamcfg_cmax.md) registers. |
| 0b1 | Has [MPAMF_CCAP_IDR](ext-mpamf_ccap_idr.md) and [MPAMCFG_CMAX](ext-mpamcfg_cmax.md) registers. |

Access to this field is **RO**.

#### PMG_MAX, bits [23:16] (MPAMv0or1px variant)

Maximum supported value of PMG.

The value of this field is permitted to vary between the instances of [MPAMF_IDR](ext-mpamf_idr.md), each reporting the maximum supported PMG value in the PARTID space associated with that instance.

In MPAMF_IDR_s, this field is permitted to report the maximum PMG value for the Non-secure PARTID space or for the Secure PARTID space. The maximum PMG value for the Secure PARTID space can be read from [MPAMF_SIDR](ext-mpamf_sidr.md).PMG_MAX.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### PARTID_MAX, bits [15:0]

Maximum supported value of PARTID.

The value of this field is permitted to vary between the instances of [MPAMF_IDR](ext-mpamf_idr.md), each reporting the maximum supported PARTID value in the PARTID space associated with that instance.

In MPAMF_IDR_s, this field is permitted to report the maximum PARTID value for the Non-secure PARTID space or for the Secure PARTID space. The maximum PARTID value for the Secure PARTID space can be read from [MPAMF_SIDR](ext-mpamf_sidr.md).PARTID_MAX.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Accessing MPAMF_IDR

This register is within the MPAM feature page memory frames.

If FEAT_MPAM is implemented, the following statements apply:

- In a system that supports Secure and Non-secure memory maps, there must be both Secure and Non-secure MPAM feature pages.
- MPAMF_IDR must be readable from the Non-secure and Secure MPAM feature pages.
- MPAMF_IDR is permitted to have the same contents when read from the Secure or Non-secure MPAM feature pages unless the register contents are different for the different versions, when MPAMF_IDR_s is permitted to have either the same or different contents to MPAMF_IDR_ns.
- There must be separate registers in the Secure (MPAMF_IDR_s) and Non-secure (MPAMF_IDR_ns) MPAM feature pages.

If both FEAT_MPAM and FEAT_RME are implemented, the following statements apply:

- In a system that supports Secure, Non-secure, Root, and Realm memory maps, there must be MPAM feature pages in all four address maps.
- MPAMF_IDR must be readable from the Non-secure, Secure, Root, and Realm MPAM feature pages.
- MPAMF_IDR is permitted to have the same contents when read from the Secure, Non-secure, Root, and Realm MPAM feature pages unless the register contents are different for the different versions:
- MPAMF_IDR_s is permitted to have either the same or different contents to MPAMF_IDR_ns, MPAMF_IDR_rt, or MPAMF_IDR_rl.
- MPAMF_IDR_ns is permitted to have either the same or different contents to MPAMF_IDR_rt or MPAMF_IDR_rl.
- MPAMF_IDR_rt is permitted to have either the same or different contents to MPAMF_IDR_rl.
- There must be separate registers in the Secure (MPAMF_IDR_s), Non-secure (MPAMF_IDR_ns), Root (MPAMF_IDR_rt), and Realm (MPAMF_IDR_rl) MPAM feature pages.

If any one of these features is implemented:

- FEAT_MPAMv0p1
- FEAT_MPAMv1p1
- FEAT_MPAMv2_MSC

then, the following statements apply:

- When [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, MPAMF_IDR shows the configuration of MSC MPAM for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS. Fields that mention RIS in their field descriptions have values that track the implemented properties of the resource instance. Fields that do not mention RIS are constant across all resource instances.

#### MPAMF_IDR can be accessed through the memory-mapped interfaces

| Component | Offset |
| --- | --- |
| MPAM | `0x0000` |

When FEAT_MPAMv2_MSC is implemented, accesses to this register are **RO**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_s | `0x0000` | MPAMF_IDR_s |

When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RO**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_ns | `0x0000` | MPAMF_IDR_ns |

When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RO**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rt | `0x0000` | MPAMF_IDR_rt |

When FEAT_RME is implemented and (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RO**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rl | `0x0000` | MPAMF_IDR_rl |

When FEAT_RME is implemented and (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RO**.
