# MSMON_CFG_CSU_FLT — MPAM Memory System Monitor Configure Cache Storage Usage Monitor Filter Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-msmon_cfg_csu_flt.html)

Configures PARTID and PMG to measure or count in the CSU monitor selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).

### Configuration

The power domain of MSMON_CFG_CSU_FLT is **IMPLEMENTATION DEFINED**.

This register is present only when FEAT_MPAM_MSC_MSMON is implemented and MPAMF_MSMON_IDR.MSMON_CSU == '1'. Otherwise, direct accesses to MSMON_CFG_CSU_FLT are **RES0**.

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, the monitor instance filter configuration accessed is for the resource instance currently selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).RIS and the monitor instance of that resource instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).MON_SEL.

If FEAT_MPAMv2_MSC_MON_SEC is implemented, the following statement applies:

- [MSMON_CSU_ROOTCR](ext-msmon_csu_rootcr.md).PAS controls the PAS this register applies to.

If FEAT_MPAMv0p1 or FEAT_MPAMv1p0 is implemented, the register is banked and the following statements apply:

- MSMON_CFG_CSU_FLT_s sets filter conditions for the Secure cache storage usage monitor instance selected by the Secure instance of [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).
- MSMON_CFG_CSU_CTL_ns sets filter conditions for the Non-secure cache storage usage monitor instance selected by the Non-secure instance of [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).
- If FEAT_RME is implemented, the following statements also apply:
  - MSMON_CFG_CSU_FLT_rt sets the filter conditions for the Root PARTID selected by the Root instance of [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).
  - MSMON_CFG_CSU_FLT_rl sets the filter conditions for the Realm PARTID selected by the Realm instance of [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).

The power and reset domain of each MSC component is specific to that component.

### Attributes

MSMON_CFG_CSU_FLT is a 32-bit register.

## Field descriptions

### When FEAT_MPAMv2_MSC is implemented:

| Bits | Field |
| --- | --- |
| `[31:16]` | PMG |
| `[15:0]` | PARTID |

#### PMG, bits [31:16]

Performance monitoring group to filter cache storage usage monitoring.

If [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).MATCH_PMG is 0, this field is not used to match cache storage to a PMG and the contents of this field is ignored.

If [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).MATCH_PMG is 1 and [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).MATCH_PARTID is 1, the monitor instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md) measures or counts cache storage labeled with PMG equal to this field and PARTID equal to the PARTID field.

If [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).MATCH_PMG is 1 and [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).MATCH_PARTID is 0, the behavior of the monitor instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md) is **CONSTRAINED UNPREDICTABLE**. See [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).MATCH_PMG for more information.

#### PARTID, bits [15:0]

Partition ID to filter cache storage usage monitoring.

If [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).MATCH_PARTID is 0 and [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).MATCH_PMG is 0, the monitor measures all allocated cache storage.

If [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).MATCH_PARTID is 0 and [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).MATCH_PMG is 1, the behavior of the monitor is **CONSTRAINED UNPREDICTABLE**. See the description of [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).MATCH_PMG.

If [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).MATCH_PARTID is 1 and [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).MATCH_PMG is 0, the monitor selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md) measures or counts cache storage labeled with PARTID equal to this field.

If [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).MATCH_PARTID is 1 and [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).MATCH_PMG is 1, the monitor selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md) measures or counts cache storage labeled with PARTID equal to this field and PMG equal to the PMG field.

### When FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p1 is implemented:

| Bits | Field |
| --- | --- |
| `[31]` | XCL |
| `[30:24]` | RES0 |
| `[23:16]` | PMG |
| `[15:0]` | PARTID |

#### XCL, bit [31] when (FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p1 is implemented) and MPAMF_CSUMON_IDR.HAS_XCL == '1'

Exclude Clean. The monitor instance does not count cache storage used by lines in an unmodified cache state.

| XCL | Meaning |
| --- | --- |
| 0b0 | Monitor instance counts cache storage in modified and unmodified cache lines. |
| 0b1 | Monitor instance counts cache storage in modified cache lines only. |

#### Otherwise

Reserved, **RES0**.

#### Bits [30:24]

Reserved, **RES0**.

#### PMG, bits [23:16]

Performance monitoring group to filter cache storage usage monitoring.

If [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).MATCH_PMG is 0, this field is not used to match cache storage to a PMG and the contents of this field is ignored.

If [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).MATCH_PMG is 1 and [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).MATCH_PARTID is 1, the monitor instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md) measures or counts cache storage labeled with PMG equal to this field and PARTID equal to the PARTID field.

If [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).MATCH_PMG is 1 and [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).MATCH_PARTID is 0, the behavior of the monitor instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md) is **CONSTRAINED UNPREDICTABLE**. See [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).MATCH_PMG for more information.

#### PARTID, bits [15:0]

Partition ID to filter cache storage usage monitoring.

If [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).MATCH_PARTID is 0 and [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).MATCH_PMG is 0, the monitor measures all allocated cache storage.

If [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).MATCH_PARTID is 0 and [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).MATCH_PMG is 1, the behavior of the monitor is **CONSTRAINED UNPREDICTABLE**. See the description of [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).MATCH_PMG.

If [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).MATCH_PARTID is 1 and [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).MATCH_PMG is 0, the monitor selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md) measures or counts cache storage labeled with PARTID equal to this field.

If [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).MATCH_PARTID is 1 and [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).MATCH_PMG is 1, the monitor selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md) measures or counts cache storage labeled with PARTID equal to this field and PMG equal to the PMG field.

## Accessing MSMON_CFG_CSU_FLT

This register is within the MPAM feature page memory frames.

If FEAT_MPAM is implemented, the following statements apply:

- In a system that supports Secure and Non-secure memory maps, there must be both Secure and Non-secure MPAM feature pages.
- MSMON_CFG_CSU_FLT_s must only be accessible from the Secure MPAM feature page. MSMON_CFG_CSU_FLT_ns must only be accessible from the Non-secure MPAM feature page.
- MSMON_CFG_CSU_FLT_s and MSMON_CFG_CSU_FLT_ns must be separate registers. The Secure instance (MSMON_CFG_CSU_FLT_s) accesses the PARTID and PMG matching for a cache storage usage monitor used for Secure PARTIDs, and the Non-secure instance (MSMON_CFG_CSU_FLT_ns) accesses the PARTID and PMG matching for a cache storage usage monitor used for Non-secure PARTIDs.

If both FEAT_MPAM and FEAT_RME are implemented, the following statements apply:

- In a system that supports Secure, Non-secure, Root, and Realm memory maps, there must be MPAM feature pages in all four address maps:
- MSMON_CFG_CSU_FLT_s must only be accessible from the Secure MPAM feature page.
- MSMON_CFG_CSU_FLT_ns must only be accessible from the Non-secure MPAM feature page.
- MSMON_CFG_CSU_FLT_rt must only be accessible from the Root MPAM feature page.
- MSMON_CFG_CSU_FLT_rl must only be accessible from the Realm MPAM feature page.
- MSMON_CFG_CSU_FLT_s, MSMON_CFG_CSU_FLT_ns, MSMON_CFG_CSU_FLT_rt, and MSMON_CFG_CSU_FLT_rl must be separate registers:
- The Secure instance (MSMON_CFG_CSU_FLT_s) accesses the PARTID and PMG matching for a cache storage usage monitor used for Secure PARTIDs.
- The Non-secure instance (MSMON_CFG_CSU_FLT_ns) accesses the PARTID and PMG matching for a cache storage usage monitor used for Non-secure PARTIDs.
- The Root instance (MSMON_CFG_CSU_FLT_rt) accesses the PARTID and PMG matching for a cache storage usage monitor used for Root PARTIDs.
- The Realm instance (MSMON_CFG_CSU_FLT_rl) accesses the PARTID and PMG matching for a cache storage usage monitor used for Realm PARTIDs.

If FEAT_MPAMv2_MSC_MON_SEC is implemented, all of the following apply:

- Access to MSMON_CFG_CSU_FLT is permitted only if the PA space of the access is allowed by both:
  - The feature page PA assignment, as defined by one of the following:
    - MPAMF_ROOTCR.PAS_MAP.
    - Non-secure when MPAMF_IDR.PAS_CFG is 0.
  - The monitor instance PA assignment, as defined by MSMON_CSU_ROOTCR.PAS.
- Otherwise, accesses to MSMON_CFG_CSU_FLT are RAZ/WI.
- The PA space can be configured independently for each monitor instance selected by MSMON_CFG_MON_SEL, and by MSMON_CFG_MON_SEL.RIS when implemented.

If any one of these features is implemented:

- FEAT_MPAMv0p1
- FEAT_MPAMv1p1
- FEAT_MPAMv2_MSC

then, the following statements apply:

- When RIS is implemented, loads and stores to MSMON_CFG_CSU_FLT access the monitor configuration settings for the resource instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).RIS and the cache storage usage monitor instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).MON_SEL.
- When RIS is not implemented, loads and stores to MSMON_CFG_CSU_FLT access the monitor configuration settings for the cache storage usage monitor instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).MON_SEL.

Otherwise, the following statements apply:

- Loads and stores to MSMON_CFG_CSU_FLT access the monitor configuration settings for the cache storage usage monitor instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).MON_SEL.

#### MSMON_CFG_CSU_FLT can be accessed through the memory-mapped interfaces

| Component | Offset |
| --- | --- |
| MPAM | `0x0810` |

When FEAT_MPAMv2_MSC is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_s | `0x0810` | MSMON_CFG_CSU_FLT_s |

When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_ns | `0x0810` | MSMON_CFG_CSU_FLT_ns |

When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rt | `0x0810` | MSMON_CFG_CSU_FLT_rt |

When FEAT_RME is implemented and (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rl | `0x0810` | MSMON_CFG_CSU_FLT_rl |

When FEAT_RME is implemented and (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RW**.
