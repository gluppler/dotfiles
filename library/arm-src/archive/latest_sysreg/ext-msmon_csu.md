# MSMON_CSU — MPAM Cache Storage Usage Monitor Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-msmon_csu.html)

Accesses the CSU monitor instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).

### Configuration

The power domain of MSMON_CSU is **IMPLEMENTATION DEFINED**.

This register is present only when FEAT_MPAM_MSC_MSMON is implemented and MPAMF_MSMON_IDR.MSMON_CSU == '1'. Otherwise, direct accesses to MSMON_CSU are **RES0**.

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, the monitor instance register accessed is for the resource instance currently selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).RIS and the monitor instance of that resource instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).MON_SEL.

If FEAT_MPAMv2_MSC_MON_SEC is implemented, the following statement applies:

- [MSMON_CSU_ROOTCR](ext-msmon_csu_rootcr.md).PAS controls the PAS this register applies to.

If FEAT_MPAMv0p1 or FEAT_MPAMv1p0 is implemented, the register is banked and the following statements apply:

- MSMON_CSU_s is the Secure cache storage usage monitor instance selected by the Secure instance of [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).
- MSMON_CSU_ns is the Non-secure cache storage usage monitor instance selected by the Non-secure instance of [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).
- If FEAT_RME is implemented, the following statements also apply:
  - MSMON_CSU_rt is the Root cache storage usage monitor instance selected by the Root instance of [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).
  - MSMON_CSU_rl is the Realm cache storage usage monitor instance selected by the Realm instance of [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).

The power and reset domain of each MSC component is specific to that component.

### Attributes

MSMON_CSU is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | NRDY |
| `[30:0]` | VALUE |

#### NRDY, bit [31]

Not Ready. Indicates whether the monitor instance has possibly inaccurate data.

| NRDY | Meaning |
| --- | --- |
| 0b0 | The monitor instance is ready and the MSMON_CSU.VALUE field is accurate. |
| 0b1 | The monitor instance is not ready and the contents of the MSMON_CSU.VALUE field might be inaccurate or otherwise not represent the actual cache storage usage. |

#### VALUE, bits [30:0]

Cache storage usage measurement value if MSMON_CSU.NRDY is 0. Invalid if MSMON_CSU.NRDY is 1.

VALUE is the cache storage usage measured in bytes meeting the criteria set in [MSMON_CFG_CSU_FLT](ext-msmon_cfg_csu_flt.md) and [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md) for the monitor instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).

## Accessing MSMON_CSU

If both FEAT_MPAM and FEAT_RME are implemented, the following statements apply:

- In a system that supports Secure, Non-secure, Root, and Realm memory maps, there must be MPAM feature pages in all four address maps:
- MSMON_CSU_s must only be accessible from the Secure MPAM feature page.
- MSMON_CSU_ns must only be accessible from the Non-secure MPAM feature page.
- MSMON_CSU_rt must only be accessible from the Root MPAM feature page.
- MSMON_CSU_rl must only be accessible from the Realm MPAM feature page.
- MSMON_CSU_s, MSMON_CSU_ns, MSMON_CSU_rt, and MSMON_CSU_rl must be separate registers:
- The Secure instance (MSMON_CSU_s) accesses the cache storage usage monitor used for Secure PARTIDs.
- The Non-secure instance (MSMON_CSU_ns) accesses the cache storage usage monitor used for Non-secure PARTIDs.
- The Root instance (MSMON_CSU_rt) accesses the cache storage usage monitor used for Root PARTIDs.
- The Realm instance (MSMON_CSU_rl) accesses the cache storage usage monitor used for Realm PARTIDs.

If FEAT_MPAMv2_MSC_MON_SEC is implemented, all of the following apply:

- Access to MSMON_CSU is permitted only if the PA space of the access is allowed by both:
  - The feature page PA assignment, as defined by one of the following:
    - MPAMF_ROOTCR.PAS_MAP.
    - Non-secure when MPAMF_IDR.PAS_CFG is 0.
  - The monitor instance PA assignment, as defined by MSMON_CSU_ROOTCR.PAS.
- Otherwise, accesses to MSMON_CSU are RAZ/WI.
- The PA space can be configured independently for each monitor instance selected by MSMON_CFG_MON_SEL, and by MSMON_CFG_MON_SEL.RIS when implemented.

If any one of these features is implemented:

- FEAT_MPAMv0p1
- FEAT_MPAMv1p1
- FEAT_MPAMv2_MSC

then, the following statements apply:

- When RIS is implemented, reads and writes to MSMON_CSU access the cache storage usage monitor monitor instance for the cache resource instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).RIS and the cache storage usage monitor instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).MON_SEL.
- When RIS is not implemented, reads and writes to MSMON_CSU access the cache storage usage monitor monitor instance for the cache storage usage monitor instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).MON_SEL.

Otherwise, the following statements apply:

- Reads and writes to MSMON_CSU access the cache storage usage monitor monitor for the cache storage usage monitor instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).MON_SEL.

#### MSMON_CSU can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_s | `0x0840` | MSMON_CSU_s |

Accessible as follows:

- When (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented) and MPAMF_CSUMON_IDR.CSU_RO == '0', accesses to this register are **RW**.
- When (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented) and MPAMF_CSUMON_IDR.CSU_RO == '1', accesses to this register are **RO**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_ns | `0x0840` | MSMON_CSU_ns |

Accessible as follows:

- When (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented) and MPAMF_CSUMON_IDR.CSU_RO == '0', accesses to this register are **RW**.
- When (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented) and MPAMF_CSUMON_IDR.CSU_RO == '1', accesses to this register are **RO**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rt | `0x0840` | MSMON_CSU_rt |

Accessible as follows:

- When FEAT_RME is implemented, (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), and MPAMF_CSUMON_IDR.CSU_RO == '0', accesses to this register are **RW**.
- When FEAT_RME is implemented, (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), and MPAMF_CSUMON_IDR.CSU_RO == '1', accesses to this register are **RO**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rl | `0x0840` | MSMON_CSU_rl |

Accessible as follows:

- When FEAT_RME is implemented, (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), and MPAMF_CSUMON_IDR.CSU_RO == '0', accesses to this register are **RW**.
- When FEAT_RME is implemented, (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), and MPAMF_CSUMON_IDR.CSU_RO == '1', accesses to this register are **RO**.
