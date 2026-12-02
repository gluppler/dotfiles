# MPAMF_CSUMON_IDR — MPAM Features Cache Storage Usage Monitoring ID register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-mpamf_csumon_idr.html)

Indicates the number of cache storage usage monitor instances and other properties of the CSU monitoring.

### Configuration

The power domain of MPAMF_CSUMON_IDR is **IMPLEMENTATION DEFINED**.

This register is present only when FEAT_MPAM_MSC_MSMON is implemented and MPAMF_MSMON_IDR.MSMON_CSU == '1'. Otherwise, direct accesses to MPAMF_CSUMON_IDR are **RES0**.

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, fields that mention RIS must reflect the properties of the resource instance currently selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS. Fields that do not mention RIS are constant across all resource instances.

If FEAT_MPAMv0p1 or FEAT_MPAMv1p0 is implemented, the register is banked and the following statements apply:

- MPAMF_CSUMON_IDR_s indicates the number and properties of Secure cache storage usage monitoring.
- MPAMF_CSUMON_IDR_ns indicates the number and properties of Non-secure cache storage usage monitoring.
- If FEAT_RME is implemented the following statements also apply:
  - MPAMF_CSUMON_IDR_rt indicates the number and properties of Root cache storage usage monitoring.
  - MPAMF_CSUMON_IDR_rl indicates the number and properties of Realm cache storage usage monitoring.

The power and reset domain of each MSC component is specific to that component.

### Attributes

MPAMF_CSUMON_IDR is a:

- 64-bit register when FEAT_MPAMv2_MSC is implemented
- 32-bit register when FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented

## Field descriptions

### When FEAT_MPAMv2_MSC is implemented:

| Bits | Field |
| --- | --- |
| `[63:33]` | RES0 |
| `[32]` | HAS_MON_SEC |
| `[31]` | HAS_CAPTURE |
| `[30]` | CSU_RO |
| `[29]` | HAS_XCL |
| `[28]` | RES0 |
| `[27]` | HAS_OFLOW_LNKG |
| `[26]` | HAS_OFSR |
| `[25]` | HAS_CEVNT_OFLW |
| `[24]` | HAS_OFLOW_CAPT |
| `[23]` | NO_MATCH_PARTID |
| `[22]` | NO_MATCH_PMG |
| `[21:16]` | RES0 |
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

The implementation supports copying an [MSMON_CSU](ext-msmon_csu.md) to the corresponding [MSMON_CSU_CAPTURE](ext-msmon_csu_capture.md) on a capture event.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_CAPTURE | Meaning |
| --- | --- |
| 0b0 | [MSMON_CSU_CAPTURE](ext-msmon_csu_capture.md) is not implemented and there is no support for capture events in the CSU monitor. |
| 0b1 | The [MSMON_CSU_CAPTURE](ext-msmon_csu_capture.md) register is implemented and the CSU monitor supports the capture event behavior. |

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, this field reports that CSU monitor capture is implemented for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

Access to this field is **RO**.

#### CSU_RO, bit [30]

The implementation of [MSMON_CSU](ext-msmon_csu.md) is read-only.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CSU_RO | Meaning |
| --- | --- |
| 0b0 | [MSMON_CSU](ext-msmon_csu.md) is read/write. |
| 0b1 | [MSMON_CSU](ext-msmon_csu.md) is read-only. |

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, this field reports that the [MSMON_CSU](ext-msmon_csu.md) monitor register is read-only for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

Access to this field is **RO**.

#### HAS_XCL, bit [29]

Has filtering to exclude clean data and implements the [MSMON_CFG_CSU_FLT](ext-msmon_cfg_csu_flt.md).XCL field.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_XCL | Meaning |
| --- | --- |
| 0b0 | [MSMON_CFG_CSU_FLT](ext-msmon_cfg_csu_flt.md) does not implement the XCL field. |
| 0b1 | [MSMON_CFG_CSU_FLT](ext-msmon_cfg_csu_flt.md) implements the XCL field to exclude counting data in the clean state in the monitor instance. |

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, this field reports that the [MSMON_CFG_CSU_FLT](ext-msmon_cfg_csu_flt.md).XCL field is implemented in the CSU monitor instances for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

Access to this field is **RO**.

#### Bit [28]

Reserved, **RES0**.

#### HAS_OFLOW_LNKG, bit [27]

Supports [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).OFLOW_LNKG field to control how overflow on an instance affects other monitor instances in this MSC.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_OFLOW_LNKG | Meaning |
| --- | --- |
| 0b0 | Does not support CSU overflow linkage. |
| 0b1 | Supports CSU overflow linkage and the [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).OFLOW_LNKG field. |

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, this field reports that [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).OFLOW_LNKG is implemented for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

Access to this field is **RO**.

#### HAS_OFSR, bit [26]

The CSU monitor overflow status bitmap register, [MSMON_CSU_OFSR](ext-msmon_csu_ofsr.md), is implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_OFSR | Meaning |
| --- | --- |
| 0b0 | [MSMON_CSU_OFSR](ext-msmon_csu_ofsr.md) register is not implemented. |
| 0b1 | [MSMON_CSU_OFSR](ext-msmon_csu_ofsr.md) register is implemented. |

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, this field reports that the CSU monitor overflow status bitmap register is implemented for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

Access to this field is **RO**.

#### HAS_CEVNT_OFLW, bit [25]

Supports [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).CEVNT_OFLW field which can enable the CSU monitor instance to perform overflow behaviors on a capture event.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_CEVNT_OFLW | Meaning |
| --- | --- |
| 0b0 | Does not support [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).CEVNT_OFLW. |
| 0b1 | Supports [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).CEVNT_OFLW. |

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, this field reports that [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).CEVNT_OFLW is implemented for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

Access to this field is **RO**.

#### HAS_OFLOW_CAPT, bit [24]

Supports [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).OFLOW_CAPT field which can enable the CSU monitor instance to capture the monitor on an overflow.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_OFLOW_CAPT | Meaning |
| --- | --- |
| 0b0 | Does not support [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).OFLOW_CAPT. |
| 0b1 | Supports [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).OFLOW_CAPT. |

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, this field reports that [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).OFLOW_CAPT is implemented for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

Access to this field is **RO**.

#### NO_MATCH_PARTID, bit [23]

Indicates support for using PARTID identifiers for monitoring.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| NO_MATCH_PARTID | Meaning |
| --- | --- |
| 0b0 | Supports cache storage usage monitoring based on PARTID. |
| 0b1 | Does not support cache storage usage monitoring based on PARTID. |

Access to this field is **RO**.

#### NO_MATCH_PMG, bit [22]

Indicates support for using PMG identifiers for monitoring.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| NO_MATCH_PMG | Meaning |
| --- | --- |
| 0b0 | Supports cache storage usage monitoring based on PMG. |
| 0b1 | Does not support cache storage usage monitoring based on PMG. |

Access to this field is **RO**.

#### Bits [21:16]

Reserved, **RES0**.

#### NUM_MON, bits [15:0]

The number of cache storage usage monitor instances implemented.

The largest [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).MON_SEL value is NUM_MON minus 1.

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, this field reports the number of CSU monitor instances implemented for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

### When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented:

| Bits | Field |
| --- | --- |
| `[31]` | HAS_CAPTURE |
| `[30]` | CSU_RO |
| `[29]` | HAS_XCL |
| `[28]` | RES0 |
| `[27]` | HAS_OFLOW_LNKG |
| `[26]` | HAS_OFSR |
| `[25]` | HAS_CEVNT_OFLW |
| `[24]` | HAS_OFLOW_CAPT |
| `[23]` | NO_MATCH_PARTID |
| `[22]` | NO_MATCH_PMG |
| `[21:16]` | RES0 |
| `[15:0]` | NUM_MON |

#### HAS_CAPTURE, bit [31]

The implementation supports copying an [MSMON_CSU](ext-msmon_csu.md) to the corresponding [MSMON_CSU_CAPTURE](ext-msmon_csu_capture.md) on a capture event.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_CAPTURE | Meaning |
| --- | --- |
| 0b0 | [MSMON_CSU_CAPTURE](ext-msmon_csu_capture.md) is not implemented and there is no support for capture events in the CSU monitor. |
| 0b1 | The [MSMON_CSU_CAPTURE](ext-msmon_csu_capture.md) register is implemented and the CSU monitor supports the capture event behavior. |

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, this field reports that CSU monitor capture is implemented for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

Access to this field is **RO**.

#### CSU_RO, bit [30]

The implementation of [MSMON_CSU](ext-msmon_csu.md) is read-only.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CSU_RO | Meaning |
| --- | --- |
| 0b0 | [MSMON_CSU](ext-msmon_csu.md) is read/write. |
| 0b1 | [MSMON_CSU](ext-msmon_csu.md) is read-only. |

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, this field reports that the [MSMON_CSU](ext-msmon_csu.md) monitor register is read-only for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

Access to this field is **RO**.

#### HAS_XCL, bit [29] when FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p1 is implemented

Has filtering to exclude clean data and implements the [MSMON_CFG_CSU_FLT](ext-msmon_cfg_csu_flt.md).XCL field.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_XCL | Meaning |
| --- | --- |
| 0b0 | [MSMON_CFG_CSU_FLT](ext-msmon_cfg_csu_flt.md) does not implement the XCL field. |
| 0b1 | [MSMON_CFG_CSU_FLT](ext-msmon_cfg_csu_flt.md) implements the XCL field to exclude counting data in the clean state in the monitor instance. |

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, this field reports that the [MSMON_CFG_CSU_FLT](ext-msmon_cfg_csu_flt.md).XCL field is implemented in the CSU monitor instances for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### Bit [28]

Reserved, **RES0**.

#### HAS_OFLOW_LNKG, bit [27] when FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p1 is implemented

Supports [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).OFLOW_LNKG field to control how overflow on an instance affects other monitor instances in this MSC.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_OFLOW_LNKG | Meaning |
| --- | --- |
| 0b0 | Does not support CSU overflow linkage. |
| 0b1 | Supports CSU overflow linkage and the [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).OFLOW_LNKG field. |

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, this field reports that [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).OFLOW_LNKG is implemented for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### HAS_OFSR, bit [26] when FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p1 is implemented

The CSU monitor overflow status bitmap register, [MSMON_CSU_OFSR](ext-msmon_csu_ofsr.md), is implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_OFSR | Meaning |
| --- | --- |
| 0b0 | [MSMON_CSU_OFSR](ext-msmon_csu_ofsr.md) register is not implemented. |
| 0b1 | [MSMON_CSU_OFSR](ext-msmon_csu_ofsr.md) register is implemented. |

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, this field reports that the CSU monitor overflow status bitmap register is implemented for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### HAS_CEVNT_OFLW, bit [25] when FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p1 is implemented

Supports [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).CEVNT_OFLW field which can enable the CSU monitor instance to perform overflow behaviors on a capture event.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_CEVNT_OFLW | Meaning |
| --- | --- |
| 0b0 | Does not support [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).CEVNT_OFLW. |
| 0b1 | Supports [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).CEVNT_OFLW. |

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, this field reports that [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).CEVNT_OFLW is implemented for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### HAS_OFLOW_CAPT, bit [24] when FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p1 is implemented

Supports [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).OFLOW_CAPT field which can enable the CSU monitor instance to capture the monitor on an overflow.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| HAS_OFLOW_CAPT | Meaning |
| --- | --- |
| 0b0 | Does not support [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).OFLOW_CAPT. |
| 0b1 | Supports [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).OFLOW_CAPT. |

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, this field reports that [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).OFLOW_CAPT is implemented for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### NO_MATCH_PARTID, bit [23]

Indicates support for using PARTID identifiers for monitoring.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| NO_MATCH_PARTID | Meaning |
| --- | --- |
| 0b0 | Supports cache storage usage monitoring based on PARTID. |
| 0b1 | Does not support cache storage usage monitoring based on PARTID. |

Access to this field is **RO**.

#### NO_MATCH_PMG, bit [22]

Indicates support for using PMG identifiers for monitoring.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| NO_MATCH_PMG | Meaning |
| --- | --- |
| 0b0 | Supports cache storage usage monitoring based on PMG. |
| 0b1 | Does not support cache storage usage monitoring based on PMG. |

Access to this field is **RO**.

#### Bits [21:16]

Reserved, **RES0**.

#### NUM_MON, bits [15:0]

The number of cache storage usage monitor instances implemented.

The largest [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).MON_SEL value is NUM_MON minus 1.

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, this field reports the number of CSU monitor instances implemented for the resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Accessing MPAMF_CSUMON_IDR

This register is within the MPAM feature page memory frames.

If FEAT_MPAM is implemented, the following statements apply:

- In a system that supports Secure and Non-secure memory maps, there must be both Secure and Non-secure MPAM feature pages.
- MPAMF_CSUMON_IDR must be readable from the Non-secure and Secure MPAM feature pages.
- MPAMF_CSUMON_IDR is permitted to have the same contents when read from the Secure or Non-secure MPAM feature pages unless the register contents are different for the different versions, when MPAMF_CSUMON_IDR_s is permitted to have either the same or different contents to MPAMF_CSUMON_IDR_ns.
- There must be separate registers in the Secure (MPAMF_CSUMON_IDR_s) and Non-secure (MPAMF_CSUMON_IDR_ns) MPAM feature pages.

If both FEAT_MPAM and FEAT_RME are implemented, the following statements apply:

- In a system that supports Secure, Non-secure, Root, and Realm memory maps, there must be MPAM feature pages in all four address maps.
- MPAMF_CSUMON_IDR must be readable from the Non-secure, Secure, Root, and Realm MPAM feature pages.
- MPAMF_CSUMON_IDR is permitted to have the same contents when read from the Secure, Non-secure, Root, and Realm MPAM feature pages unless the register contents are different for the different versions:
- MPAMF_CSUMON_IDR_s is permitted to have either the same or different contents to MPAMF_CSUMON_IDR_ns, MPAMF_CSUMON_IDR_rt, or MPAMF_CSUMON_IDR_rl.
- MPAMF_CSUMON_IDR_ns is permitted to have either the same or different contents to MPAMF_CSUMON_IDR_rt or MPAMF_CSUMON_IDR_rl.
- MPAMF_CSUMON_IDR_rt is permitted to have either the same or different contents to MPAMF_CSUMON_IDR_rl.
- There must be separate registers in the Secure (MPAMF_CSUMON_IDR_s), Non-secure (MPAMF_CSUMON_IDR_ns), Root (MPAMF_CSUMON_IDR_rt), and Realm (MPAMF_CSUMON_IDR_rl) MPAM feature pages.

If any one of these features is implemented:

- FEAT_MPAMv0p1
- FEAT_MPAMv1p1
- FEAT_MPAMv2_MSC

then, the following statements apply:

- When [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, MPAMF_CSUMON_IDR shows the configuration of cache storage usage monitoring for the cache resource instance selected by [MPAMCFG_PART_SEL](ext-mpamcfg_part_sel.md).RIS. Fields that mention RIS in their field descriptions have values that track the implemented properties of the resource instance. Fields that do not mention RIS are constant across all resource instances.
- Access to MPAMF_CSUMON_IDR is not affected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).RIS.

#### MPAMF_CSUMON_IDR can be accessed through the memory-mapped interfaces

| Component | Offset |
| --- | --- |
| MPAM | `0x0088` |

When FEAT_MPAMv2_MSC is implemented, accesses to this register are **RO**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_s | `0x0088` | MPAMF_CSUMON_IDR_s |

When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RO**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_ns | `0x0088` | MPAMF_CSUMON_IDR_ns |

When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RO**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rt | `0x0088` | MPAMF_CSUMON_IDR_rt |

When FEAT_RME is implemented and (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RO**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rl | `0x0088` | MPAMF_CSUMON_IDR_rl |

When FEAT_RME is implemented and (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RO**.
