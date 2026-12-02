# MPAMF_MSMON_IDR — MPAM Resource Monitoring Identification Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-mpamf_msmon_idr.html)

Indicates which MPAM monitoring features are present on this MSC.

### Configuration

The power domain of MPAMF_MSMON_IDR is **IMPLEMENTATION DEFINED**.

This register is present only when FEAT_MPAM_MSC_MSMON is implemented. Otherwise, direct accesses to MPAMF_MSMON_IDR are **RES0**.

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, fields that mention RIS must reflect the properties of the resource instance currently selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS. Fields that do not mention RIS are constant across all resource instances.

If FEAT_MPAMv1p0 or FEAT_MPAMv0p1 is implemented, then the following statements apply:

- MPAMF_MSMON_IDR_s indicates Secure monitoring features.
- MPAMF_MSMON_IDR_ns indicates Non-secure monitoring features.
- If FEAT_RME is implemented, then the following statements also apply:
  - MPAMF_MSMON_IDR_rt indicates Root monitoring features.
  - MPAMF_MSMON_IDR_rl indicates Realm monitoring features.

The power and reset domain of each MSC component is specific to that component.

### Attributes

MPAMF_MSMON_IDR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | HAS_LOCAL_CAPT_EVNT |
| `[30]` | NO_HW_OFLW_INTR |
| `[29]` | HAS_OFLW_MSI |
| `[28]` | HAS_OFLOW_SR |
| `[27:26]` | HAS_TL_MONITORING |
| `[25:19]` | RES0 |
| `[18]` | MSMON_CSA |
| `[17]` | MSMON_MBWU |
| `[16]` | MSMON_CSU |
| `[15:0]` | RES0 |

#### HAS_LOCAL_CAPT_EVNT, bit [31]

Has local capture event generator. Indicates whether this MSC has the MPAM local capture event generator and the [MSMON_CAPT_EVNT](ext-msmon_capt_evnt.md) register.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_LOCAL_CAPT_EVNT | Meaning |
| --- | --- |
| 0b0 | Does not support MPAM local capture event generator or [MSMON_CAPT_EVNT](ext-msmon_capt_evnt.md). |
| 0b1 | Supports the MPAM local capture event generator and the [MSMON_CAPT_EVNT](ext-msmon_capt_evnt.md) register. |

Access to this field is **RO**.

#### NO_HW_OFLW_INTR, bit [30] when FEAT_MPAMv1p1 is implemented

Does not have hardwired MPAM monitor overflow interrupt.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| NO_HW_OFLW_INTR | Meaning |
| --- | --- |
| 0b0 | Supports generating a hardwired interrupt to signal MPAM monitor overflow. |
| 0b1 | No support for a hardwired interrupt to signal MPAM monitor overflow. |

If this field is 0, the MSC supports generating a hardwired interrupt for monitor overflow events.

If this field is 0 and the HAS_OFLW_MSI field in this register is 1, the MSC supports generating both hardwired interrupts and MSI writes to signal interrupts.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### HAS_OFLW_MSI, bit [29] when FEAT_MPAMv1p1 is implemented

Has support for MSI writes to signal MPAM monitor overflow interrupts. These registers are implemented: [MSMON_OFLOW_MSI_ADDR_L](ext-msmon_oflow_msi_addr_l.md), [MSMON_OFLOW_MSI_ADDR_H](ext-msmon_oflow_msi_addr_h.md), [MSMON_OFLOW_MSI_ATTR](ext-msmon_oflow_msi_attr.md), [MSMON_OFLOW_MSI_DATA](ext-msmon_oflow_msi_data.md) and [MSMON_OFLOW_MSI_MPAM](ext-msmon_oflow_msi_mpam.md).

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_OFLW_MSI | Meaning |
| --- | --- |
| 0b0 | [MSMON_OFLOW_MSI_ADDR_L](ext-msmon_oflow_msi_addr_l.md), [MSMON_OFLOW_MSI_ADDR_H](ext-msmon_oflow_msi_addr_h.md), [MSMON_OFLOW_MSI_ATTR](ext-msmon_oflow_msi_attr.md), [MSMON_OFLOW_MSI_DATA](ext-msmon_oflow_msi_data.md) and [MSMON_OFLOW_MSI_MPAM](ext-msmon_oflow_msi_mpam.md) registers are not implemented. |
| 0b1 | [MSMON_OFLOW_MSI_ADDR_L](ext-msmon_oflow_msi_addr_l.md), [MSMON_OFLOW_MSI_ADDR_H](ext-msmon_oflow_msi_addr_h.md), [MSMON_OFLOW_MSI_ATTR](ext-msmon_oflow_msi_attr.md), [MSMON_OFLOW_MSI_DATA](ext-msmon_oflow_msi_data.md) and [MSMON_OFLOW_MSI_ATTR](ext-msmon_oflow_msi_attr.md) are implemented and can be used to generate writes to signal MPAM monitor overflow interrupts. |

If [MPAMF_MSMON_IDR](ext-mpamf_msmon_idr.md).NO_HW_OFLW_INTR is 1 and this bit is 0, this MSC does not support monitor overflow interrupts.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### HAS_OFLOW_SR, bit [28] when FEAT_MPAMv1p1 is implemented

Has MPAM monitor overflow status register [MSMON_OFLOW_SR](ext-msmon_oflow_sr.md).

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_OFLOW_SR | Meaning |
| --- | --- |
| 0b0 | Does not have [MSMON_OFLOW_SR](ext-msmon_oflow_sr.md). |
| 0b1 | Supports [MSMON_OFLOW_SR](ext-msmon_oflow_sr.md). |

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### HAS_TL_MONITORING, bits [27:26] when FEAT_MPAM_MSC_DOMAINS is implemented

Indicates whether the monitor supports filtering based on ingress untranslated MPAM information, translated egress MPAM information, or intermediate MPAM information.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_TL_MONITORING | Meaning | Applies when |
| --- | --- | --- |
| 0b00 | The monitor filters on the intermediate MPAM information, after ingress translation and before egress translation, if implemented and enabled. |  |
| 0b01 | The monitor filters on the incoming untranslated MPAM information of the memory request, before ingress translation. | When MPAMF_IDR.HAS_IN_TL == '1' |
| 0b10 | The monitor filters on the outgoing resulting MPAM information of the memory request after egress translation. | When MPAMF_IDR.HAS_OUT_TL == '1' |
| 0b11 | Reserved. |  |

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### Bits [25:19]

Reserved, **RES0**.

#### MSMON_CSA, bit [18]

Reports if the cache storage allocation (CSA) monitor is implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| MSMON_CSA | Meaning |
| --- | --- |
| 0b0 | The cache storage allocation (CSA) monitor is not implemented. |
| 0b1 | The cache storage allocation (CSA) monitor is implemented. |

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, this field reports that the CSA monitor is implemented for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

FEAT_MPAM_CSA implements the functionality identified by the value '1'.

Access to this field is **RO**.

#### MSMON_MBWU, bit [17]

Memory bandwidth usage monitoring. Indicates whether MPAM monitoring for Memory Bandwidth Usage by PARTID and PMG is implemented and whether the following bandwidth usage registers are accessible:

- [MPAMF_MBWUMON_IDR](ext-mpamf_mbwumon_idr.md), [MSMON_CFG_MBWU_CTL](ext-msmon_cfg_mbwu_ctl.md), [MSMON_CFG_MBWU_FLT](ext-msmon_cfg_mbwu_flt.md), [MSMON_MBWU](ext-msmon_mbwu.md).
- The optional [MSMON_MBWU_CAPTURE](ext-msmon_mbwu_capture.md).
- If MPAM v0.1 or MPAM v1.1 is implemented, the optional [MSMON_MBWU_L](ext-msmon_mbwu_l.md) and the optional [MSMON_MBWU_L_CAPTURE](ext-msmon_mbwu_l_capture.md).

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| MSMON_MBWU | Meaning |
| --- | --- |
| 0b0 | Does not have monitoring for memory bandwidth usage and does not use the bandwidth usage registers. |
| 0b1 | Has monitoring of memory bandwidth usage and uses the bandwidth usage registers. |

If RIS is implemented, this field indicates that memory bandwidth usage monitoring is implemented for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS as described in [MPAMF_MBWUMON_IDR](ext-mpamf_mbwumon_idr.md).

Access to this field is **RO**.

#### MSMON_CSU, bit [16]

Cache storage usage monitoring. Indicates whether MPAM monitoring of cache storage usage by PARTID and PMG is implemented and the following registers are accessible:

- [MPAMF_CSUMON_IDR](ext-mpamf_csumon_idr.md), [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md), [MSMON_CFG_CSU_FLT](ext-msmon_cfg_csu_flt.md), [MSMON_CSU](ext-msmon_csu.md).
- The optional [MSMON_CSU_CAPTURE](ext-msmon_csu_capture.md).

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| MSMON_CSU | Meaning |
| --- | --- |
| 0b0 | Does not have monitoring for cache storage usage or the [MPAMF_CSUMON_IDR](ext-mpamf_csumon_idr.md), [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md), [MSMON_CFG_CSU_FLT](ext-msmon_cfg_csu_flt.md), [MSMON_CSU](ext-msmon_csu.md) or [MSMON_CSU_CAPTURE](ext-msmon_csu_capture.md) registers. |
| 0b1 | Has monitoring of cache storage usage and the [MPAMF_CSUMON_IDR](ext-mpamf_csumon_idr.md), [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md), [MSMON_CFG_CSU_FLT](ext-msmon_cfg_csu_flt.md), [MSMON_CSU](ext-msmon_csu.md) and optional [MSMON_CSU_CAPTURE](ext-msmon_csu_capture.md) registers. |

If RIS is implemented, this field indicates that cache storage usage monitoring is implemented for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS as described in [MPAMF_CSUMON_IDR](ext-mpamf_csumon_idr.md).

Access to this field is **RO**.

#### Bits [15:0]

Reserved, **RES0**.

## Accessing MPAMF_MSMON_IDR

If both FEAT_MPAM and FEAT_RME are implemented, the following statements apply:

- In a system that supports Secure, Non-secure, Root, and Realm memory maps, there must be MPAM feature pages in all four address maps.
- MPAMF_MSMON_IDR must be readable from the Non-secure, Secure, Root, and Realm MPAM feature pages.
- MPAMF_MSMON_IDR is permitted to have the same contents when read from the Secure, Non-secure, Root, and Realm MPAM feature pages unless the register contents are different for the different versions:
- MPAMF_MSMON_IDR_s is permitted to have either the same or different contents to MPAMF_MSMON_IDR_ns, MPAMF_MSMON_IDR_rt, or MPAMF_MSMON_IDR_rl.
- MPAMF_MSMON_IDR_ns is permitted to have either the same or different contents to MPAMF_MSMON_IDR_rt or MPAMF_MSMON_IDR_rl.
- MPAMF_MSMON_IDR_rt is permitted to have either the same or different contents to MPAMF_MSMON_IDR_rl.
- There must be separate registers in the Secure (MPAMF_MSMON_IDR_s), Non-secure (MPAMF_MSMON_IDR_ns), Root (MPAMF_MSMON_IDR_rt), and Realm (MPAMF_MSMON_IDR_rl) MPAM feature pages.

If any one of these features is implemented:

- FEAT_MPAMv0p1
- FEAT_MPAMv1p1
- FEAT_MPAMv2_MSC

then, the following statements apply:

- When [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, MPAMF_MSMON_IDR shows the configuration of memory system monitoring for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS. Fields that mention RIS in their field descriptions have values that track the implemented properties of the resource instance. Fields that do not mention RIS are constant across all resource instances.
- Access to MPAMF_MSMON_IDR is not affected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).RIS.

#### MPAMF_MSMON_IDR can be accessed through the memory-mapped interfaces

| Component | Offset |
| --- | --- |
| MPAM | `0x0080` |

When FEAT_MPAMv2_MSC is implemented, accesses to this register are **RO**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_s | `0x0080` | MPAMF_MSMON_IDR_s |

When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RO**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_ns | `0x0080` | MPAMF_MSMON_IDR_ns |

When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RO**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rt | `0x0080` | MPAMF_MSMON_IDR_rt |

When FEAT_RME is implemented and (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RO**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rl | `0x0080` | MPAMF_MSMON_IDR_rl |

When FEAT_RME is implemented and (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RO**.
