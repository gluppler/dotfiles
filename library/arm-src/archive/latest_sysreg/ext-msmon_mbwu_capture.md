# MSMON_MBWU_CAPTURE — MPAM Memory Bandwidth Usage Monitor Capture Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-msmon_mbwu_capture.html)

Accesses the captured MSMON_MBWU monitor instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).

### Configuration

The power domain of MSMON_MBWU_CAPTURE is **IMPLEMENTATION DEFINED**.

This register is present only when FEAT_MPAM_MSC_MSMON is implemented, MPAMF_MSMON_IDR.MSMON_MBWU == '1', and MPAMF_MBWUMON_IDR.HAS_CAPTURE == '1'. Otherwise, direct accesses to MSMON_MBWU_CAPTURE are **RES0**.

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, the monitor instance capture register accessed is for the resource instance currently selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).RIS and the monitor instance of that resource instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).MON_SEL.

If FEAT_MPAMv2_MSC_MON_SEC is implemented, the following statement applies:

- [MSMON_MBWU_ROOTCR](ext-msmon_mbwu_rootcr.md).PAS controls the PAS this register applies to.

If FEAT_MPAMv0p1 or FEAT_MPAMv1p0 is implemented, the register is banked and the following statements apply:

- MSMON_MBWU_CAPTURE_s is the Secure memory bandwidth usage monitor capture instance selected by the Secure instance of [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).
- MSMON_MBWU_CAPTURE_ns is the Non-secure memory bandwidth usage monitor capture instance selected by the Non-secure instance of [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).
- If FEAT_RME is implemented, the following statements also apply:
  - MSMON_MBWU_CAPTURE_rt is the Root memory bandwidth usage monitor capture instance selected by the Root instance of [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).
  - MSMON_MBWU_CAPTURE_rl is the Realm memory bandwidth usage monitor capture instance selected by the Realm instance of [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).

The power and reset domain of each MSC component is specific to that component.

### Attributes

MSMON_MBWU_CAPTURE is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | NRDY |
| `[30:0]` | VALUE |

#### NRDY, bit [31]

Not Ready. The captured NRDY bit from the corresponding instance of [MSMON_MBWU](ext-msmon_mbwu.md). This bit indicates whether the captured monitor value has possibly inaccurate data.

| NRDY | Meaning |
| --- | --- |
| 0b0 | The captured monitor instance was ready and the MSMON_MBWU_CAPTURE.VALUE field is accurate. |
| 0b1 | The captured monitor instance was not ready and the contents of the MSMON_MBWU_CAPTURE.VALUE field might be inaccurate or otherwise not represent the actual memory bandwidth usage. |

#### VALUE, bits [30:0]

Captured memory bandwidth usage counter value if MSMON_MBWU_CAPTURE.NRDY is 0. Invalid if MSMON_MBWU_CAPTURE.NRDY is 1.

VALUE is the captured VALUE field from the corresponding instance of [MSMON_MBWU](ext-msmon_mbwu.md), the count of bytes transferred since the monitor was last reset that meet the criteria set in [MSMON_CFG_MBWU_FLT](ext-msmon_cfg_mbwu_flt.md) and [MSMON_CFG_MBWU_CTL](ext-msmon_cfg_mbwu_ctl.md) for the monitor instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).

VALUE captures the [MSMON_MBWU](ext-msmon_mbwu.md).VALUE and preserves any scaling that had been performed on the VALUE field in that register.

## Accessing MSMON_MBWU_CAPTURE

If both FEAT_MPAM and FEAT_RME are implemented, the following statements apply:

- In a system that supports Secure, Non-secure, Root, and Realm memory maps, there must be MPAM feature pages in all four address maps:
- MSMON_MBWU_CAPTURE_s must only be accessible from the Secure MPAM feature page.
- MSMON_MBWU_CAPTURE_ns must only be accessible from the Non-secure MPAM feature page.
- MSMON_MBWU_CAPTURE_rt must only be accessible from the Root MPAM feature page.
- MSMON_MBWU_CAPTURE_rl must only be accessible from the Realm MPAM feature page.
- MSMON_MBWU_CAPTURE_s, MSMON_MBWU_CAPTURE_ns, MSMON_MBWU_CAPTURE_rt, and MSMON_MBWU_CAPTURE_rl must be separate registers:
- The Secure instance (MSMON_MBWU_CAPTURE_s) accesses the captured memory bandwidth usage monitor used for Secure PARTIDs.
- The Non-secure instance (MSMON_MBWU_CAPTURE_ns) accesses the captured memory bandwidth usage monitor used for Non-secure PARTIDs.
- The Root instance (MSMON_MBWU_CAPTURE_rt) accesses the captured memory bandwidth usage monitor used for Root PARTIDs.
- The Realm instance (MSMON_MBWU_CAPTURE_rl) accesses the captured memory bandwidth usage monitor used for Realm PARTIDs.

If FEAT_MPAMv2_MSC_MON_SEC is implemented, all of the following apply:

- Access to MSMON_MBWU_CAPTURE is permitted only if the PA space of the access is allowed by both:
  - The feature page PA assignment, as defined by one of the following:
    - MPAMF_ROOTCR.PAS_MAP.
    - Non-secure when MPAMF_IDR.PAS_CFG is 0.
  - The monitor instance PA assignment, as defined by MSMON_MBWU_ROOTCR.PAS.
- Otherwise, accesses to MSMON_MBWU_CAPTURE are RAZ/WI.
- The PA space can be configured independently for each monitor instance selected by MSMON_CFG_MON_SEL, and by MSMON_CFG_MON_SEL.RIS when implemented.

If any one of these features is implemented:

- FEAT_MPAMv0p1
- FEAT_MPAMv1p1
- FEAT_MPAMv2_MSC

then, the following statements apply:

- When RIS is implemented, reads and writes to MSMON_MBWU_CAPTURE access the monitor instance for the bandwidth resource instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).RIS and the memory bandwidth usage monitor instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).MON_SEL.
- When RIS is not implemented, reads and writes to MSMON_MBWU_CAPTURE access the monitor instance for the memory bandwidth usage monitor instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).MON_SEL.

Otherwise, the following statements apply:

- Reads and writes to MSMON_MBWU_CAPTURE access the monitor for the memory bandwidth usage monitor instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).MON_SEL.

#### MSMON_MBWU_CAPTURE can be accessed through the memory-mapped interfaces

| Component | Offset |
| --- | --- |
| MPAM | `0x0868` |

When FEAT_MPAMv2_MSC is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_s | `0x0868` | MSMON_MBWU_CAPTURE_s |

When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_ns | `0x0868` | MSMON_MBWU_CAPTURE_ns |

When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rt | `0x0868` | MSMON_MBWU_CAPTURE_rt |

When FEAT_RME is implemented and (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rl | `0x0868` | MSMON_MBWU_CAPTURE_rl |

When FEAT_RME is implemented and (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RW**.
