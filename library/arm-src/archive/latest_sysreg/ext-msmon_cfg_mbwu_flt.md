# MSMON_CFG_MBWU_FLT — MPAM Memory System Monitor Configure Memory Bandwidth Usage Monitor Filter Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-msmon_cfg_mbwu_flt.html)

Controls PARTID and PMG to measure or count in the MBWU monitor selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).

### Configuration

The power domain of MSMON_CFG_MBWU_FLT is **IMPLEMENTATION DEFINED**.

This register is present only when FEAT_MPAM_MSC_MSMON is implemented and MPAMF_MSMON_IDR.MSMON_MBWU == '1'. Otherwise, direct accesses to MSMON_CFG_MBWU_FLT are **RES0**.

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, the monitor instance filter configuration accessed is for the resource instance currently selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).RIS and the monitor instance of that resource instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).MON_SEL.

If FEAT_MPAMv2_MSC_MON_SEC is implemented, the following statement applies:

- [MSMON_MBWU_ROOTCR](ext-msmon_mbwu_rootcr.md).PAS controls the PAS this register applies to.

If FEAT_MPAMv0p1 or FEAT_MPAMv1p0 is implemented, the register is banked and the following statements apply:

- MSMON_CFG_MBWU_FLT_s sets filter conditions for the Secure memory bandwidth usage monitor instance selected by the Secure instance of [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).
- MSMON_CFG_MBWU_CTL_ns sets filter conditions for the Non-secure memory bandwidth usage monitor instance selected by the Non-secure instance of [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).
- If FEAT_RME is implemented, the following statements also apply:
  - MSMON_CFG_MBWU_FLT_rt sets the filter conditions for the Root PARTID selected by the Root instance of [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).
  - MSMON_CFG_MBWU_FLT_rl sets the filter conditions for the Realm PARTID selected by the Realm instance of [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).

The power and reset domain of each MSC component is specific to that component.

### Attributes

MSMON_CFG_MBWU_FLT is a 32-bit register.

## Field descriptions

### When FEAT_MPAMv2_MSC is implemented:

| Bits | Field |
| --- | --- |
| `[31:16]` | PMG |
| `[15:0]` | PARTID |

#### PMG, bits [31:16]

Performance monitoring group to filter memory bandwidth usage monitoring.

If [MSMON_CFG_MBWU_CTL](ext-msmon_cfg_mbwu_ctl.md).MATCH_PMG == 0, this field is not used to match memory bandwidth to a PMG and the contents of this field is ignored.

If [MSMON_CFG_MBWU_CTL](ext-msmon_cfg_mbwu_ctl.md).MATCH_PMG == 1, the monitor selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md) measures or counts memory bandwidth labeled with PMG equal to this field.

#### PARTID, bits [15:0]

Partition ID to filter memory bandwidth usage monitoring.

If [MSMON_CFG_MBWU_CTL](ext-msmon_cfg_mbwu_ctl.md).MATCH_PARTID == 0, this field is not used to match memory bandwidth to a PARTID and the contents of this field is ignored.

If [MSMON_CFG_MBWU_CTL](ext-msmon_cfg_mbwu_ctl.md).MATCH_PARTID == 1, the monitor selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md) measures or counts memory bandwidth labeled with PARTID equal to this field.

### When FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p1 is implemented:

| Bits | Field |
| --- | --- |
| `[31:30]` | RWBW |
| `[29:24]` | RES0 |
| `[23:16]` | PMG |
| `[15:0]` | PARTID |

RW filtering.

#### RWBW, bits [31:30] when MPAMF_MBWUMON_IDR.HAS_RWBW == '1'

Read/write bandwidth filter. Configures the selected monitor instance to count all bandwidth, only read bandwidth or only write bandwidth.

| RWBW | Meaning |
| --- | --- |
| 0b00 | Monitor instance counts read bandwidth and write bandwidth. |
| 0b01 | Monitor instance counts write bandwidth only. |
| 0b10 | Monitor instance counts read bandwidth only. |
| 0b11 | Reserved. |

#### Otherwise

Reserved, **RES0**.

#### Bits [29:24]

Reserved, **RES0**.

#### PMG, bits [23:16]

Performance monitoring group to filter memory bandwidth usage monitoring.

If [MSMON_CFG_MBWU_CTL](ext-msmon_cfg_mbwu_ctl.md).MATCH_PMG == 0, this field is not used to match memory bandwidth to a PMG and the contents of this field is ignored.

If [MSMON_CFG_MBWU_CTL](ext-msmon_cfg_mbwu_ctl.md).MATCH_PMG == 1, the monitor selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md) measures or counts memory bandwidth labeled with PMG equal to this field.

#### PARTID, bits [15:0]

Partition ID to filter memory bandwidth usage monitoring.

If [MSMON_CFG_MBWU_CTL](ext-msmon_cfg_mbwu_ctl.md).MATCH_PARTID == 0, this field is not used to match memory bandwidth to a PARTID and the contents of this field is ignored.

If [MSMON_CFG_MBWU_CTL](ext-msmon_cfg_mbwu_ctl.md).MATCH_PARTID == 1, the monitor selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md) measures or counts memory bandwidth labeled with PARTID equal to this field.

## Accessing MSMON_CFG_MBWU_FLT

This register is within the MPAM feature page memory frames.

If FEAT_MPAM is implemented, the following statements apply:

- In a system that supports Secure and Non-secure memory maps, there must be both Secure and Non-secure MPAM feature pages.
- MSMON_CFG_MBWU_FLT_s must only be accessible from the Secure MPAM feature page. MSMON_CFG_MBWU_FLT_ns must only be accessible from the Non-secure MPAM feature page.
- MSMON_CFG_MBWU_FLT_s and MSMON_CFG_MBWU_FLT_ns must be separate registers. The Secure instance (MSMON_CFG_MBWU_FLT_s) accesses the PARTID and PMG matching for a memory bandwidth usage monitor used for Secure PARTIDs, and the Non-secure instance (MSMON_CFG_MBWU_FLT_ns) accesses the PARTID and PMG matching for a memory bandwidth usage monitor used for Non-secure PARTIDs.

If both FEAT_MPAM and FEAT_RME are implemented, the following statements apply:

- In a system that supports Secure, Non-secure, Root, and Realm memory maps, there must be MPAM feature pages in all four address maps:
- MSMON_CFG_MBWU_FLT_s must only be accessible from the Secure MPAM feature page.
- MSMON_CFG_MBWU_FLT_ns must only be accessible from the Non-secure MPAM feature page.
- MSMON_CFG_MBWU_FLT_rt must only be accessible from the Root MPAM feature page.
- MSMON_CFG_MBWU_FLT_rl must only be accessible from the Realm MPAM feature page.
- MSMON_CFG_MBWU_FLT_s, MSMON_CFG_MBWU_FLT_ns, MSMON_CFG_MBWU_FLT_rt, and MSMON_CFG_MBWU_FLT_rl must be separate registers:
- The Secure instance (MSMON_CFG_MBWU_FLT_s) accesses the PARTID and PMG matching for a memory bandwidth usage monitor used for Secure PARTIDs.
- The Non-secure instance (MSMON_CFG_MBWU_FLT_ns) accesses the PARTID and PMG matching for a memory bandwidth usage monitor used for Non-secure PARTIDs.
- The Root instance (MSMON_CFG_MBWU_FLT_rt) accesses the PARTID and PMG matching for a memory bandwidth usage monitor used for Root PARTIDs.
- The Realm instance (MSMON_CFG_MBWU_FLT_rl) accesses the PARTID and PMG matching for a memory bandwidth usage monitor used for Realm PARTIDs.

If FEAT_MPAMv2_MSC_MON_SEC is implemented, all of the following apply:

- Access to MSMON_CFG_MBWU_FLT is permitted only if the PA space of the access is allowed by both:
  - The feature page PA assignment, as defined by one of the following:
    - MPAMF_ROOTCR.PAS_MAP.
    - Non-secure when MPAMF_IDR.PAS_CFG is 0.
  - The monitor instance PA assignment, as defined by MSMON_MBWU_ROOTCR.PAS.
- Otherwise, accesses to MSMON_CFG_MBWU_FLT are RAZ/WI.
- The PA space can be configured independently for each monitor instance selected by MSMON_CFG_MON_SEL, and by MSMON_CFG_MON_SEL.RIS when implemented.

If any one of these features is implemented:

- FEAT_MPAMv0p1
- FEAT_MPAMv1p1
- FEAT_MPAMv2_MSC

then, the following statements apply:

- When RIS is implemented, loads and stores to MSMON_CFG_MBWU_FLT access the monitor configuration settings for the bandwidth resource instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).RIS and the memory bandwidth usage monitor instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).MON_SEL.
- When RIS is not implemented, loads and stores to MSMON_CFG_MBWU_FLT access the monitor configuration settings for the memory bandwidth usage monitor instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).MON_SEL.

Otherwise, the following statements apply:

- Loads and stores to MSMON_CFG_MBWU_FLT access the monitor configuration settings for the memory bandwidth usage monitor instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).MON_SEL.

#### MSMON_CFG_MBWU_FLT can be accessed through the memory-mapped interfaces

| Component | Offset |
| --- | --- |
| MPAM | `0x0820` |

When FEAT_MPAMv2_MSC is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_s | `0x0820` | MSMON_CFG_MBWU_FLT_s |

When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_ns | `0x0820` | MSMON_CFG_MBWU_FLT_ns |

When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rt | `0x0820` | MSMON_CFG_MBWU_FLT_rt |

When FEAT_RME is implemented and (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rl | `0x0820` | MSMON_CFG_MBWU_FLT_rl |

When FEAT_RME is implemented and (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RW**.
