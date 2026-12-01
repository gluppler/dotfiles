# MPAMF_CSAMON_IDR — MPAM Features Cache Storage Allocation Monitoring ID register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-mpamf_csamon_idr.html)

Indicates the number of cache storage allocation monitor instances and other properties of the CSA monitoring.

### Configuration

The power domain of MPAMF_CSAMON_IDR is **IMPLEMENTATION DEFINED**.

This register is present only when FEAT_MPAM_MSC_MSMON is implemented and FEAT_MPAM_CSA is implemented. Otherwise, direct accesses to MPAMF_CSAMON_IDR are **RES0**.

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, fields that mention RIS must reflect the properties of the resource instance currently selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS. Fields that do not mention RIS are constant across all resource instances.

If FEAT_MPAMv0p1 or FEAT_MPAMv1p0 is implemented, the register is banked and the following statements apply:

- MPAMF_CSAMON_IDR_s indicates the number and properties of Secure cache storage allocation monitoring.
- MPAMF_CSAMON_IDR_ns indicates the number and properties of Non-secure cache storage allocation monitoring.
- If FEAT_RME is implemented the following statements also apply:
  - MPAMF_CSAMON_IDR_rt indicates the number and properties of Root cache storage allocation monitoring.
  - MPAMF_CSAMON_IDR_rl indicates the number and properties of Realm cache storage allocation monitoring.

The power and reset domain of each MSC component is specific to that component.

### Attributes

MPAMF_CSAMON_IDR is a:

- 64-bit register when FEAT_MPAMv2_MSC is implemented
- 32-bit register when FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented

## Field descriptions

### When FEAT_MPAMv2_MSC is implemented:

| Bits | Field |
| --- | --- |
| `[63:33]` | RES0 |
| `[32]` | HAS_MON_SEC |
| `[31]` | HAS_CAPTURE |
| `[30]` | HAS_LONG |
| `[29]` | LWD |
| `[28]` | RES0 |
| `[27]` | HAS_OFLOW_LNKG |
| `[26]` | HAS_OFSR |
| `[25]` | HAS_CEVNT_OFLW |
| `[24]` | HAS_OFLOW_CAPT |
| `[23]` | NO_MATCH_PARTID |
| `[22]` | NO_MATCH_PMG |
| `[21]` | RES0 |
| `[20:16]` | SCALE |
| `[15:0]` | NUM_MON |

#### Bits [63:33]

Reserved, **RES0**.

#### HAS_MON_SEC, bit [32]

Reports if monitor instance assignment to physical address space is implemented for the monitor type.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_MON_SEC | Meaning |
| --- | --- |
| 0b0 | Monitor instance assignment to physical address space is not implemented for the monitor type. |
| 0b1 | Monitor instance assignment to physical address space is implemented for the monitor type. This value is mandatory if FEAT_RME is implemented. |

Access to this field is **RO**.

#### HAS_CAPTURE, bit [31]

The implementation supports copying an [MSMON_CSA](ext-msmon_csa.md) to the corresponding [MSMON_CSA_CAPTURE](ext-msmon_csa_capture.md) on a capture event.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_CAPTURE | Meaning |
| --- | --- |
| 0b0 | [MSMON_CSA_CAPTURE](ext-msmon_csa_capture.md) is not implemented and there is no support for capture events in the CSA monitor. |
| 0b1 | The [MSMON_CSA_CAPTURE](ext-msmon_csa_capture.md) register is implemented and the CSA monitor supports the capture event behavior. |

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, this field reports that CSA monitor capture is implemented for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

If [MPAMF_CSAMON_IDR](ext-mpamf_csamon_idr.md).HAS_LONG is 1, this field also reports that [MSMON_CSA_L_CAPTURE](ext-msmon_csa_l_capture.md) is implemented.

Access to this field is **RO**.

#### HAS_LONG, bit [30]

Reports whether [MSMON_CSA_L](ext-msmon_csa_l.md) is implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_LONG | Meaning |
| --- | --- |
| 0b0 | [MSMON_CSA_L](ext-msmon_csa_l.md) is not implemented. If [MPAMF_CSAMON_IDR](ext-mpamf_csamon_idr.md).HAS_CAPTURE is 1, [MSMON_CSA_L_CAPTURE](ext-msmon_csa_l_capture.md) is also not implemented. |
| 0b1 | [MSMON_CSA_L](ext-msmon_csa_l.md) is implemented. If [MPAMF_CSAMON_IDR](ext-mpamf_csamon_idr.md).HAS_CAPTURE is 1, [MSMON_CSA_L_CAPTURE](ext-msmon_csa_l_capture.md) is also implemented. |

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, this field reports that the long CSA monitor is implemented for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

If [MPAMF_CSAMON_IDR](ext-mpamf_csamon_idr.md).HAS_CAPTURE is 1, this field also reports that [MSMON_CSA_L_CAPTURE](ext-msmon_csa_l_capture.md) is implemented.

Access to this field is **RO**.

#### LWD, bit [29] when MPAMF_CSAMON_IDR.HAS_LONG == '1'

Long register VALUE width.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| LWD | Meaning |
| --- | --- |
| 0b0 | [MSMON_CSA_L](ext-msmon_csa_l.md) has 44-bit VALUE field in bits [43:0]. Bits [62:44] are **RES0**. If [MPAMF_CSAMON_IDR](ext-mpamf_csamon_idr.md).HAS_CAPTURE is 1, [MSMON_CSA_L_CAPTURE](ext-msmon_csa_l_capture.md) also has 44-bit VALUE field in bits [43:0]. |
| 0b1 | [MSMON_CSA_L](ext-msmon_csa_l.md) has 63-bit VALUE field in bits [62:0]. If [MPAMF_CSAMON_IDR](ext-mpamf_csamon_idr.md).HAS_CAPTURE is 1, [MSMON_CSA_L_CAPTURE](ext-msmon_csa_l_capture.md) also has 63-bit VALUE field in bits [62:0]. |

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, this field reports the length of the [MSMON_CSA_L](ext-msmon_csa_l.md).VALUE field implemented for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### Bit [28]

Reserved, **RES0**.

#### HAS_OFLOW_LNKG, bit [27]

Supports [MSMON_CFG_CSA_CTL](ext-msmon_cfg_csa_ctl.md).OFLOW_LNKG field to control how overflow on an instance affects other monitor instances in this MSC.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_OFLOW_LNKG | Meaning |
| --- | --- |
| 0b0 | Does not support CSA overflow linkage. |
| 0b1 | Supports CSA overflow linkage and the [MSMON_CFG_CSA_CTL](ext-msmon_cfg_csa_ctl.md).OFLOW_LNKG field. |

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, this field reports that [MSMON_CFG_CSA_CTL](ext-msmon_cfg_csa_ctl.md).OFLOW_LNKG is implemented for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

Access to this field is **RO**.

#### HAS_OFSR, bit [26]

The CSA monitor overflow status bitmap register, [MSMON_CSA_OFSR](ext-msmon_csa_ofsr.md), is implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_OFSR | Meaning |
| --- | --- |
| 0b0 | [MSMON_CSA_OFSR](ext-msmon_csa_ofsr.md) register is not implemented. |
| 0b1 | [MSMON_CSA_OFSR](ext-msmon_csa_ofsr.md) register is implemented. |

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, this field reports that the CSA monitor overflow status bitmap register is implemented for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

Access to this field is **RO**.

#### HAS_CEVNT_OFLW, bit [25]

Supports [MSMON_CFG_CSA_CTL](ext-msmon_cfg_csa_ctl.md).CEVNT_OFLW field which can enable the CSA monitor instance to perform overflow behaviors on a capture event.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_CEVNT_OFLW | Meaning |
| --- | --- |
| 0b0 | Does not support [MSMON_CFG_CSA_CTL](ext-msmon_cfg_csa_ctl.md).CEVNT_OFLW. |
| 0b1 | Supports [MSMON_CFG_CSA_CTL](ext-msmon_cfg_csa_ctl.md).CEVNT_OFLW. |

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, this field reports that [MSMON_CFG_CSA_CTL](ext-msmon_cfg_csa_ctl.md).CEVNT_OFLW is implemented for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

Access to this field is **RO**.

#### HAS_OFLOW_CAPT, bit [24]

Supports [MSMON_CFG_CSA_CTL](ext-msmon_cfg_csa_ctl.md).OFLOW_CAPT field which can enable the CSA monitor instance to capture the monitor on an overflow.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_OFLOW_CAPT | Meaning |
| --- | --- |
| 0b0 | Does not support [MSMON_CFG_CSA_CTL](ext-msmon_cfg_csa_ctl.md).OFLOW_CAPT. |
| 0b1 | Supports [MSMON_CFG_CSA_CTL](ext-msmon_cfg_csa_ctl.md).OFLOW_CAPT. |

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, this field reports that [MSMON_CFG_CSA_CTL](ext-msmon_cfg_csa_ctl.md).OFLOW_CAPT is implemented for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

Access to this field is **RO**.

#### NO_MATCH_PARTID, bit [23]

Indicates support for using PARTID identifiers for monitoring.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| NO_MATCH_PARTID | Meaning |
| --- | --- |
| 0b0 | Supports cache storage allocation monitoring based on PARTID. |
| 0b1 | Does not support cache storage allocation monitoring based on PARTID. |

Access to this field is **RO**.

#### NO_MATCH_PMG, bit [22]

Indicates support for using PMG identifiers for monitoring.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| NO_MATCH_PMG | Meaning |
| --- | --- |
| 0b0 | Supports cache storage allocation monitoring based on PMG. |
| 0b1 | Does not support cache storage allocation monitoring based on PMG. |

Access to this field is **RO**.

#### Bit [21]

Reserved, **RES0**.

#### SCALE, bits [20:16]

Scaling of [MSMON_CSA](ext-msmon_csa.md).VALUE in bits. If scaling is enabled by [MSMON_CFG_CSA_CTL](ext-msmon_cfg_csa_ctl.md).SCLEN, the byte count in the VALUE field has been shifted by SCALE bits to the right.

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, this field reports the scale value for [MSMON_CSA](ext-msmon_csa.md).VALUE field for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### NUM_MON, bits [15:0]

The number of cache storage allocation monitor instances implemented.

The largest [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).MON_SEL value is NUM_MON minus 1.

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, this field reports the number of CSA monitor instances implemented for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

### When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented:

| Bits | Field |
| --- | --- |
| `[31]` | HAS_CAPTURE |
| `[30]` | HAS_LONG |
| `[29]` | LWD |
| `[28]` | RES0 |
| `[27]` | HAS_OFLOW_LNKG |
| `[26]` | HAS_OFSR |
| `[25]` | HAS_CEVNT_OFLW |
| `[24]` | HAS_OFLOW_CAPT |
| `[23]` | NO_MATCH_PARTID |
| `[22]` | NO_MATCH_PMG |
| `[21]` | RES0 |
| `[20:16]` | SCALE |
| `[15:0]` | NUM_MON |

#### HAS_CAPTURE, bit [31]

The implementation supports copying an [MSMON_CSA](ext-msmon_csa.md) to the corresponding [MSMON_CSA_CAPTURE](ext-msmon_csa_capture.md) on a capture event.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_CAPTURE | Meaning |
| --- | --- |
| 0b0 | [MSMON_CSA_CAPTURE](ext-msmon_csa_capture.md) is not implemented and there is no support for capture events in the CSA monitor. |
| 0b1 | The [MSMON_CSA_CAPTURE](ext-msmon_csa_capture.md) register is implemented and the CSA monitor supports the capture event behavior. |

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, this field reports that CSA monitor capture is implemented for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

If [MPAMF_CSAMON_IDR](ext-mpamf_csamon_idr.md).HAS_LONG is 1, this field also reports that [MSMON_CSA_L_CAPTURE](ext-msmon_csa_l_capture.md) is implemented.

Access to this field is **RO**.

#### HAS_LONG, bit [30] when FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p1 is implemented

Reports whether [MSMON_CSA_L](ext-msmon_csa_l.md) is implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_LONG | Meaning |
| --- | --- |
| 0b0 | [MSMON_CSA_L](ext-msmon_csa_l.md) is not implemented. If [MPAMF_CSAMON_IDR](ext-mpamf_csamon_idr.md).HAS_CAPTURE is 1, [MSMON_CSA_L_CAPTURE](ext-msmon_csa_l_capture.md) is also not implemented. |
| 0b1 | [MSMON_CSA_L](ext-msmon_csa_l.md) is implemented. If [MPAMF_CSAMON_IDR](ext-mpamf_csamon_idr.md).HAS_CAPTURE is 1, [MSMON_CSA_L_CAPTURE](ext-msmon_csa_l_capture.md) is also implemented. |

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, this field reports that the long CSA monitor is implemented for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

If [MPAMF_CSAMON_IDR](ext-mpamf_csamon_idr.md).HAS_CAPTURE is 1, this field also reports that [MSMON_CSA_L_CAPTURE](ext-msmon_csa_l_capture.md) is implemented.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### LWD, bit [29] when (FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p1 is implemented) and MPAMF_CSAMON_IDR.HAS_LONG == '1'

Long register VALUE width.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| LWD | Meaning |
| --- | --- |
| 0b0 | [MSMON_CSA_L](ext-msmon_csa_l.md) has 44-bit VALUE field in bits [43:0]. Bits [62:44] are **RES0**. If [MPAMF_CSAMON_IDR](ext-mpamf_csamon_idr.md).HAS_CAPTURE is 1, [MSMON_CSA_L_CAPTURE](ext-msmon_csa_l_capture.md) also has 44-bit VALUE field in bits [43:0]. |
| 0b1 | [MSMON_CSA_L](ext-msmon_csa_l.md) has 63-bit VALUE field in bits [62:0]. If [MPAMF_CSAMON_IDR](ext-mpamf_csamon_idr.md).HAS_CAPTURE is 1, [MSMON_CSA_L_CAPTURE](ext-msmon_csa_l_capture.md) also has 63-bit VALUE field in bits [62:0]. |

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, this field reports the length of the [MSMON_CSA_L](ext-msmon_csa_l.md).VALUE field implemented for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### Bit [28]

Reserved, **RES0**.

#### HAS_OFLOW_LNKG, bit [27] when FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p1 is implemented

Supports [MSMON_CFG_CSA_CTL](ext-msmon_cfg_csa_ctl.md).OFLOW_LNKG field to control how overflow on an instance affects other monitor instances in this MSC.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_OFLOW_LNKG | Meaning |
| --- | --- |
| 0b0 | Does not support CSA overflow linkage. |
| 0b1 | Supports CSA overflow linkage and the [MSMON_CFG_CSA_CTL](ext-msmon_cfg_csa_ctl.md).OFLOW_LNKG field. |

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, this field reports that [MSMON_CFG_CSA_CTL](ext-msmon_cfg_csa_ctl.md).OFLOW_LNKG is implemented for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### HAS_OFSR, bit [26] when FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p1 is implemented

The CSA monitor overflow status bitmap register, [MSMON_CSA_OFSR](ext-msmon_csa_ofsr.md), is implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_OFSR | Meaning |
| --- | --- |
| 0b0 | [MSMON_CSA_OFSR](ext-msmon_csa_ofsr.md) register is not implemented. |
| 0b1 | [MSMON_CSA_OFSR](ext-msmon_csa_ofsr.md) register is implemented. |

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, this field reports that the CSA monitor overflow status bitmap register is implemented for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### HAS_CEVNT_OFLW, bit [25] when FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p1 is implemented

Supports [MSMON_CFG_CSA_CTL](ext-msmon_cfg_csa_ctl.md).CEVNT_OFLW field which can enable the CSA monitor instance to perform overflow behaviors on a capture event.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_CEVNT_OFLW | Meaning |
| --- | --- |
| 0b0 | Does not support [MSMON_CFG_CSA_CTL](ext-msmon_cfg_csa_ctl.md).CEVNT_OFLW. |
| 0b1 | Supports [MSMON_CFG_CSA_CTL](ext-msmon_cfg_csa_ctl.md).CEVNT_OFLW. |

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, this field reports that [MSMON_CFG_CSA_CTL](ext-msmon_cfg_csa_ctl.md).CEVNT_OFLW is implemented for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### HAS_OFLOW_CAPT, bit [24] when FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p1 is implemented

Supports [MSMON_CFG_CSA_CTL](ext-msmon_cfg_csa_ctl.md).OFLOW_CAPT field which can enable the CSA monitor instance to capture the monitor on an overflow.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_OFLOW_CAPT | Meaning |
| --- | --- |
| 0b0 | Does not support [MSMON_CFG_CSA_CTL](ext-msmon_cfg_csa_ctl.md).OFLOW_CAPT. |
| 0b1 | Supports [MSMON_CFG_CSA_CTL](ext-msmon_cfg_csa_ctl.md).OFLOW_CAPT. |

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, this field reports that [MSMON_CFG_CSA_CTL](ext-msmon_cfg_csa_ctl.md).OFLOW_CAPT is implemented for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### NO_MATCH_PARTID, bit [23]

Indicates support for using PARTID identifiers for monitoring.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| NO_MATCH_PARTID | Meaning |
| --- | --- |
| 0b0 | Supports cache storage allocation monitoring based on PARTID. |
| 0b1 | Does not support cache storage allocation monitoring based on PARTID. |

Access to this field is **RO**.

#### NO_MATCH_PMG, bit [22]

Indicates support for using PMG identifiers for monitoring.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| NO_MATCH_PMG | Meaning |
| --- | --- |
| 0b0 | Supports cache storage allocation monitoring based on PMG. |
| 0b1 | Does not support cache storage allocation monitoring based on PMG. |

Access to this field is **RO**.

#### Bit [21]

Reserved, **RES0**.

#### SCALE, bits [20:16]

Scaling of [MSMON_CSA](ext-msmon_csa.md).VALUE in bits. If scaling is enabled by [MSMON_CFG_CSA_CTL](ext-msmon_cfg_csa_ctl.md).SCLEN, the byte count in the VALUE field has been shifted by SCALE bits to the right.

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, this field reports the scale value for [MSMON_CSA](ext-msmon_csa.md).VALUE field for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### NUM_MON, bits [15:0]

The number of cache storage allocation monitor instances implemented.

The largest [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).MON_SEL value is NUM_MON minus 1.

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, this field reports the number of CSA monitor instances implemented for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Accessing MPAMF_CSAMON_IDR

This register is within the MPAM feature page memory frames.

If FEAT_MPAM is implemented, the following statements apply:

- In a system that supports Secure and Non-secure memory maps, there must be both Secure and Non-secure MPAM feature pages.
- MPAMF_CSAMON_IDR must be readable from the Non-secure and Secure MPAM feature pages.
- MPAMF_CSAMON_IDR is permitted to have the same contents when read from the Secure or Non-secure MPAM feature pages unless the register contents are different for the different versions, when MPAMF_CSAMON_IDR_s is permitted to have either the same or different contents to MPAMF_CSAMON_IDR_ns.
- There must be separate registers in the Secure (MPAMF_CSAMON_IDR_s) and Non-secure (MPAMF_CSAMON_IDR_ns) MPAM feature pages.

If both FEAT_MPAM and FEAT_RME are implemented, the following statements apply:

- In a system that supports Secure, Non-secure, Root, and Realm memory maps, there must be MPAM feature pages in all four address maps.
- MPAMF_CSAMON_IDR must be readable from the Non-secure, Secure, Root, and Realm MPAM feature pages.
- MPAMF_CSAMON_IDR is permitted to have the same contents when read from the Secure, Non-secure, Root, and Realm MPAM feature pages unless the register contents are different for the different versions:
- MPAMF_CSAMON_IDR_s is permitted to have either the same or different contents to MPAMF_CSAMON_IDR_ns, MPAMF_CSAMON_IDR_rt, or MPAMF_CSAMON_IDR_rl.
- MPAMF_CSAMON_IDR_ns is permitted to have either the same or different contents to MPAMF_CSAMON_IDR_rt or MPAMF_CSAMON_IDR_rl.
- MPAMF_CSAMON_IDR_rt is permitted to have either the same or different contents to MPAMF_CSAMON_IDR_rl.
- There must be separate registers in the Secure (MPAMF_CSAMON_IDR_s), Non-secure (MPAMF_CSAMON_IDR_ns), Root (MPAMF_CSAMON_IDR_rt), and Realm (MPAMF_CSAMON_IDR_rl) MPAM feature pages.

If any one of these features is implemented:

- FEAT_MPAMv0p1
- FEAT_MPAMv1p1
- FEAT_MPAMv2_MSC

then, the following statements apply:

- When [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, MPAMF_CSAMON_IDR shows the configuration of cache storage allocation monitoring for the cache resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS. Fields that mention RIS in their field descriptions have values that track the implemented properties of the resource instance. Fields that do not mention RIS are constant across all resource instances.
- Access to MPAMF_CSAMON_IDR is not affected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).RIS.

#### MPAMF_CSAMON_IDR can be accessed through the memory-mapped interfaces

| Component | Offset |
| --- | --- |
| MPAM | `0x0098` |

When FEAT_MPAMv2_MSC is implemented, accesses to this register are **RO**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_s | `0x0098` | MPAMF_CSAMON_IDR_s |

When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RO**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_ns | `0x0098` | MPAMF_CSAMON_IDR_ns |

When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RO**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rt | `0x0098` | MPAMF_CSAMON_IDR_rt |

When FEAT_RME is implemented and (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RO**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rl | `0x0098` | MPAMF_CSAMON_IDR_rl |

When FEAT_RME is implemented and (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RO**.
