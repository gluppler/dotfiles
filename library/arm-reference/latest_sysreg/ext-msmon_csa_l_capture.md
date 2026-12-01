# MSMON_CSA_L_CAPTURE — MPAM Long Cache Storage Allocation Monitor Capture Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-msmon_csa_l_capture.html)

Accesses the captured [MSMON_CSA_L](ext-msmon_csa_l.md) monitor instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).

### Configuration

The power domain of MSMON_CSA_L_CAPTURE is **IMPLEMENTATION DEFINED**.

This register is present only when FEAT_MPAM_CSA is implemented, MPAMF_CSAMON_IDR.HAS_CAPTURE == '1', and MPAMF_CSAMON_IDR.HAS_LONG == '1'. Otherwise, direct accesses to MSMON_CSA_L_CAPTURE are **RES0**.

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, the monitor instance long capture register accessed is for the resource instance currently selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).RIS and the monitor instance of that resource instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).MON_SEL.

If FEAT_MPAMv2_MSC_MON_SEC is implemented, the following statement applies:

- [MSMON_CSA_ROOTCR](ext-msmon_csa_rootcr.md).PAS controls the PAS this register applies to.

If FEAT_MPAMv0p1 or FEAT_MPAMv1p0 is implemented, the register is banked and the following statements apply:

- MSMON_CSA_L_CAPTURE_s is the Secure long cache storage allocation monitor capture instance selected by the Secure instance of [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).
- MSMON_CSA_L_CAPTURE_ns is the Non-secure long cache storage allocation monitor capture instance selected by the Non-secure instance of [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).
- If FEAT_RME is implemented, the following statements also apply:
  - MSMON_CSA_L_CAPTURE_rt is the Root long cache storage allocation monitor capture instance selected by the Root instance of [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).
  - MSMON_CSA_L_CAPTURE_rl is the Realm long cache storage allocation monitor capture instance selected by the Realm instance of [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).

The power and reset domain of each MSC component is specific to that component.

### Attributes

MSMON_CSA_L_CAPTURE is a 64-bit register.

## Field descriptions

### When MPAMF_CSAMON_IDR.LWD == '0':

| Bits | Field |
| --- | --- |
| `[63]` | NRDY |
| `[62:44]` | RES0 |
| `[43:0]` | VALUE |

#### NRDY, bit [63]

Not Ready. Indicates whether the monitor has possibly inaccurate data.

| NRDY | Meaning |
| --- | --- |
| 0b0 | The captured monitor instance was ready and the MSMON_CSA_L_CAPTURE.VALUE field is accurate. |
| 0b1 | The captured monitor instance was not ready and the contents of the MSMON_CSA_L_CAPTURE.VALUE field might be inaccurate or otherwise not represent the actual cache storage allocations. |

#### Bits [62:44]

Reserved, **RES0**.

#### VALUE, bits [43:0]

Captured long cache storage allocation counter value if MSMON_CSA_L_CAPTURE.NRDY is 0. Invalid if MSMON_CSA_L_CAPTURE.NRDY is 1.

VALUE is the captured 44-bit count of bytes allocated since the monitor instance was last reset that met the criteria set in [MSMON_CFG_CSA_FLT](ext-msmon_cfg_csa_flt.md) and [MSMON_CFG_CSA_CTL](ext-msmon_cfg_csa_ctl.md) for the monitor instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).

### When MPAMF_CSAMON_IDR.LWD == '1':

| Bits | Field |
| --- | --- |
| `[63]` | NRDY |
| `[62:0]` | VALUE |

#### NRDY, bit [63]

Not Ready. Indicates whether the monitor has possibly inaccurate data.

| NRDY | Meaning |
| --- | --- |
| 0b0 | The captured monitor instance was ready and the MSMON_CSA_L_CAPTURE.VALUE field is accurate. |
| 0b1 | The captured monitor instance was not ready and the contents of the MSMON_CSA_L_CAPTURE.VALUE field might be inaccurate or otherwise not represent the actual cache storage allocations. |

#### VALUE, bits [62:0]

The captured long cache storage allocation counter value if MSMON_CSA_L_CAPTURE.NRDY is 0. Invalid if MSMON_CSA_L_CAPTURE.NRDY is 1.

VALUE is the captured 63-bit count of bytes allocated since the monitor instance was last reset that met the criteria set in [MSMON_CFG_CSA_FLT](ext-msmon_cfg_csa_flt.md) and [MSMON_CFG_CSA_CTL](ext-msmon_cfg_csa_ctl.md) for the monitor instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).

## Accessing MSMON_CSA_L_CAPTURE

This register is within the MPAM feature page memory frames.

If FEAT_MPAM is implemented, the following statements apply:

- In a system that supports Secure and Non-secure memory maps, there must be both Secure and Non-secure MPAM feature pages.
- MSMON_CSA_L_CAPTURE_s must only be accessible from the Secure MPAM feature page. MSMON_CSA_L_CAPTURE_ns must only be accessible from the Non-secure MPAM feature page.
- MSMON_CSA_L_CAPTURE_s and MSMON_CSA_L_CAPTURE_ns must be separate registers. The Secure instance (MSMON_CSA_L_CAPTURE_s) accesses the captured long cache storage allocation monitor used for Secure PARTIDs, and the Non-secure instance (MSMON_CSA_L_CAPTURE_ns) accesses the captured long cache storage allocation monitor used for Non-secure PARTIDs.

If both FEAT_MPAM and FEAT_RME are implemented, the following statements apply:

- In a system that supports Secure, Non-secure, Root, and Realm memory maps, there must be MPAM feature pages in all four address maps:
- MSMON_CSA_L_CAPTURE_s must only be accessible from the Secure MPAM feature page.
- MSMON_CSA_L_CAPTURE_ns must only be accessible from the Non-secure MPAM feature page.
- MSMON_CSA_L_CAPTURE_rt must only be accessible from the Root MPAM feature page.
- MSMON_CSA_L_CAPTURE_rl must only be accessible from the Realm MPAM feature page.
- MSMON_CSA_L_CAPTURE_s, MSMON_CSA_L_CAPTURE_ns, MSMON_CSA_L_CAPTURE_rt, and MSMON_CSA_L_CAPTURE_rl must be separate registers:
- The Secure instance (MSMON_CSA_L_CAPTURE_s) accesses the captured long cache storage allocation monitor used for Secure PARTIDs.
- The Non-secure instance (MSMON_CSA_L_CAPTURE_ns) accesses the captured long cache storage allocation monitor used for Non-secure PARTIDs.
- The Root instance (MSMON_CSA_L_CAPTURE_rt) accesses the captured long cache storage allocation monitor used for Root PARTIDs.
- The Realm instance (MSMON_CSA_L_CAPTURE_rl) accesses the captured long cache storage allocation monitor used for Realm PARTIDs.

If FEAT_MPAMv2_MSC_MON_SEC is implemented, all of the following apply:

- Access to MSMON_CSA_L_CAPTURE is permitted only if the PA space of the access is allowed by both:
  - The feature page PA assignment, as defined by one of the following:
    - MPAMF_ROOTCR.PAS_MAP.
    - Non-secure when MPAMF_IDR.PAS_CFG is 0.
  - The monitor instance PA assignment, as defined by MSMON_CSA_ROOTCR.PAS.
- Otherwise, accesses to MSMON_CSA_L_CAPTURE are RAZ/WI.
- The PA space can be configured independently for each monitor instance selected by MSMON_CFG_MON_SEL, and by MSMON_CFG_MON_SEL.RIS when implemented.

If any one of these features is implemented:

- FEAT_MPAMv0p1
- FEAT_MPAMv1p1
- FEAT_MPAMv2_MSC

then, the following statements apply:

- When RIS is implemented, reads and writes to MSMON_CSA_L_CAPTURE access the monitor instance for the cache resource instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).RIS and the cache storage allocation monitor instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).MON_SEL.
- When RIS is not implemented, reads and writes to MSMON_CSA_L_CAPTURE access the monitor instance for the cache storage allocation monitor instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).MON_SEL.

Otherwise, the following statements apply:

- Reads and writes to MSMON_CSA_L_CAPTURE access the monitor for the cache storage allocation monitor instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).MON_SEL.

#### MSMON_CSA_L_CAPTURE can be accessed through the memory-mapped interfaces

| Component | Offset |
| --- | --- |
| MPAM | `0x08B8` |

When FEAT_MPAMv2_MSC is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_s | `0x08B8` | MSMON_CSA_L_CAPTURE_s |

When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_ns | `0x08B8` | MSMON_CSA_L_CAPTURE_ns |

When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rt | `0x08B8` | MSMON_CSA_L_CAPTURE_rt |

When FEAT_RME is implemented and (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rl | `0x08B8` | MSMON_CSA_L_CAPTURE_rl |

When FEAT_RME is implemented and (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RW**.
