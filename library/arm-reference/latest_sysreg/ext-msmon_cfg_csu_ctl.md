# MSMON_CFG_CSU_CTL — MPAM Memory System Monitor Configure Cache Storage Usage Monitor Control Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-msmon_cfg_csu_ctl.html)

Controls the CSU monitor selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).

### Configuration

The power domain of MSMON_CFG_CSU_CTL is **IMPLEMENTATION DEFINED**.

This register is present only when FEAT_MPAM_MSC_MSMON is implemented and MPAMF_MSMON_IDR.MSMON_CSU == '1'. Otherwise, direct accesses to MSMON_CFG_CSU_CTL are **RES0**.

If [MPAMF_IDR](ext-mpamf_idr.md).HAS_RIS is 1, the monitor instance configuration accessed is for the resource instance currently selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).RIS and the monitor instance of that resource instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).MON_SEL.

If FEAT_MPAMv2_MSC_MON_SEC is implemented, the following statement applies:

- [MSMON_CSU_ROOTCR](ext-msmon_csu_rootcr.md).PAS controls the PAS this register applies to.

If FEAT_MPAMv0p1 or FEAT_MPAMv1p0 is implemented, the register is banked and the following statements apply:

- MSMON_CFG_CSU_CTL_s controls the Secure cache storage usage monitor instance selected by the Secure instance of [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).
- MSMON_CFG_CSU_CTL_ns controls Non-secure cache storage usage monitor instance selected by the Non-secure instance of [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).
- If FEAT_RME is implemented, the following statements also apply:
  - MSMON_CFG_CSU_CTL_rt controls the monitor configuration for the Root PARTID selected by the Root instance of [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).
  - MSMON_CFG_CSU_CTL_rl controls the monitor configuration for the Realm PARTID selected by the Realm instance of [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).

The power and reset domain of each MSC component is specific to that component.

### Attributes

MSMON_CFG_CSU_CTL is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | EN |
| `[30:28]` | CAPT_EVNT |
| `[27]` | CAPT_RESET |
| `[26]` | OFLOW_STATUS |
| `[25]` | OFLOW_INTR |
| `[24]` | OFLOW_FRZ |
| `[23]` | OFLOW_CAPT |
| `[22:20]` | SUBTYPE |
| `[19]` | RES0 |
| `[18]` | CEVNT_OFLW |
| `[17]` | MATCH_PMG |
| `[16]` | MATCH_PARTID |
| `[15:11]` | RES0 |
| `[10:8]` | OFLOW_LNKG |
| `[7:0]` | TYPE |

#### EN, bit [31]

Enabled.

| EN | Meaning |
| --- | --- |
| 0b0 | The monitor instance is disabled and must not collect any information. |
| 0b1 | The monitor instance is enabled to collect information according to the configuration of the instance. |

#### CAPT_EVNT, bits [30:28]

Capture event selector.

Select the event that triggers capture from the following:

| CAPT_EVNT | Meaning |
| --- | --- |
| 0b000 | No capture event is triggered. |
| 0b001 | External capture event 1 (optional, but recommended) |
| 0b010 | External capture event 2 (optional) |
| 0b011 | External capture event 3 (optional) |
| 0b100 | External capture event 4 (optional) |
| 0b101 | External capture event 5 (optional) |
| 0b110 | External capture event 6 (optional) |
| 0b111 | Capture occurs when a MSMON_CAPT_EVNT register in this MSC is written and causes a capture event for the Security state of this monitor. (optional) |

The values marked as optional indicate capture event sources that can be omitted in an implementation. Those values representing non-implemented event sources must not trigger a capture event.

When MPAMF_CSUMON_IDR.HAS_CAPTURE == '0', access to this field is **RAZ/WI**.

#### CAPT_RESET, bit [27]

Reset after capture.

Controls whether the value of [MSMON_CSU](ext-msmon_csu.md) is reset to zero immediately after being copied to [MSMON_CSU_CAPTURE](ext-msmon_csu_capture.md).

| CAPT_RESET | Meaning |
| --- | --- |
| 0b0 | Monitor is not reset on capture. |
| 0b1 | Monitor is reset on capture. |

Because the CSU monitor type produces a measurement rather than a count, it might not make sense to ever reset the value after a capture. If there is no reason to ever reset a CSU monitor, this field is RAZ/WI.

When MPAMF_CSUMON_IDR.HAS_CAPTURE == '0', access to this field is **RAZ/WI**.

#### OFLOW_STATUS, bit [26]

Overflow status.

Indicates whether the value of [MSMON_CSU](ext-msmon_csu.md) has overflowed.

If [MPAMF_CSUMON_IDR](ext-mpamf_csumon_idr.md).HAS_CEVNT_OFLW is 1 or [MPAMF_CSUMON_IDR](ext-mpamf_csumon_idr.md).HAS_OFLOW_LNKG is 1, then a store to [MSMON_CSU](ext-msmon_csu.md) when this field is 1 resets this field to 0.

| OFLOW_STATUS | Meaning |
| --- | --- |
| 0b0 | No overflow has occurred. |
| 0b1 | At least one overflow has occurred since this bit was last written to zero. |

If overflow is not possible for a CSU monitor in the implementation, this field is RAZ/WI.

#### OFLOW_INTR, bit [25]

Overflow Interrupt.

Controls whether an overflow interrupt is generated when the value of [MSMON_CSU](ext-msmon_csu.md) has overflowed.

| OFLOW_INTR | Meaning |
| --- | --- |
| 0b0 | No interrupt is signaled on an overflow of [MSMON_CSU](ext-msmon_csu.md). |
| 0b1 | On overflow, an implementation-specific interrupt is signaled. |

When MSMON_CFG_CSU_CTL.OFLOW_INTR == '0', access to this field is **RAZ/WI**.

#### OFLOW_FRZ, bit [24]

Freeze Monitor on Overflow.

Controls whether the value of [MSMON_CSU](ext-msmon_csu.md).VALUE freezes on an overflow.

| OFLOW_FRZ | Meaning |
| --- | --- |
| 0b0 | Monitor count wraps on overflow. |
| 0b1 | Monitor count freezes on overflow. The frozen value might be 0 or another value if the monitor overflowed with an increment larger than 1. |

If overflow is not possible for a CSU monitor in the implementation, this field is RAZ/WI.

When a [MSMON_CSU](ext-msmon_csu.md).VALUE of a monitor instance is frozen it does not change until [MSMON_CSU](ext-msmon_csu.md) register for that instance has been written.

#### OFLOW_CAPT, bit [23] when (FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p1 is implemented) and MPAMF_CSUMON_IDR.HAS_OFLOW_CAPT == '1'

Capture Monitor on Overflow.

| OFLOW_CAPT | Meaning |
| --- | --- |
| 0b0 | Monitor is not captured on an overflow or when affected by an overflow linkage event. |
| 0b1 | Monitor is captured and the [MSMON_CSU](ext-msmon_csu.md).{NRDY, VALUE} fields are copied to the monitor instance's capture register on an overflow or when affected by an overflow linkage event. The monitor instance treats an overflow of this monitor instance as a private capture event. If [MSMON_CFG_CSU_CTL](ext-msmon_cfg_csu_ctl.md).CEVNT_OFLW is 1, this monitor instance also treats an overflow linkage event as a capture event.<br>If the OFLOW_FRZ field is 1, the monitor does not continue to count after the overflow or overflow linkage event. If the CAPT_RESET field is 1, the monitor instance resets to 0. |

#### Otherwise

Reserved, **RES0**.

#### SUBTYPE, bits [22:20]

Subtype. Type of cache storage usage counted by this monitor.

This field is not currently used for CSU monitors, but reserved for future use.

This field is RAZ/WI.

#### Bit [19]

Reserved, **RES0**.

#### CEVNT_OFLW, bit [18] when (FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p1 is implemented) and MPAMF_CSUMON_IDR.HAS_CEVNT_OFLW == '1'

Capture Event performs overflow behavior.

| CEVNT_OFLW | Meaning |
| --- | --- |
| 0b0 | On a capture event matching the CAPT_EVNT field, the capture behaviors are performed.<br>The [MSMON_CSU](ext-msmon_csu.md).{VALUE, NRDY} fields are transferred to the monitor instance's capture register. |
| 0b1 | On a capture event matching the CAPT_EVNT field, the monitor instance treats a capture event as an overflow and the overflow behaviors are performed.<br>The behavior is controlled by the MSMON_CFG_CSU_CTL.{OFLOW_FRZ, OFLOW_CAPT, CAPT_RESET} fields. The MSMON_CFG_CSU_CTL.OFLOW_STATUS field is set for this monitor instance. |

#### Otherwise

Reserved, **RES0**.

#### MATCH_PMG, bit [17] when MPAMF_CSUMON_IDR.NO_MATCH_PMG == '0'

Match PMG.

Controls whether the monitor measures only storage used with PMG matching [MSMON_CFG_CSU_FLT](ext-msmon_cfg_csu_flt.md).PMG.

| MATCH_PMG | Meaning |
| --- | --- |
| 0b0 | The monitor measures storage used with any PMG value. |
| 0b1 | The monitor only measures storage used with the PMG value matching [MSMON_CFG_CSU_FLT](ext-msmon_cfg_csu_flt.md).PMG. |

If MATCH_PMG is 1 and MATCH_PARTID is 0, usage is reported for requests with a PMG matching [MSMON_CFG_CSU_FLT](ext-msmon_cfg_csu_flt.md).PMG regardless of their PARTID value.

#### Otherwise

Reserved, **RES0**.

#### MATCH_PARTID, bit [16] when MPAMF_CSUMON_IDR.NO_MATCH_PARTID == '0'

Match PARTID.

Controls whether the monitor measures only storage used with PARTID matching [MSMON_CFG_CSU_FLT](ext-msmon_cfg_csu_flt.md).PARTID.

| MATCH_PARTID | Meaning |
| --- | --- |
| 0b0 | The monitor measures storage used with any PARTID value. |
| 0b1 | The monitor only measures storage used with the PARTID value matching [MSMON_CFG_CSU_FLT](ext-msmon_cfg_csu_flt.md).PARTID. |

#### Otherwise

Reserved, **RES0**.

#### Bits [15:11]

Reserved, **RES0**.

#### OFLOW_LNKG, bits [10:8] when (FEAT_MPAMv0p1 is implemented or FEAT_MPAMv1p1 is implemented) and MPAMF_CSUMON_IDR.HAS_OFLOW_LNKG == '1'

Overflow linkage event.

Controls signaling of a capture event on overflow of this monitor instance.

| OFLOW_LNKG | Meaning |
| --- | --- |
| 0b000 | Overflow of the monitor instance only affects this monitor instance. |
| 0b001 | Overflow of this monitor instance signals Capture Event 1. |
| 0b010 | Overflow of this monitor instance signals Capture Event 2. |
| 0b011 | Overflow of this monitor instance signals Capture Event 3. |
| 0b100 | Overflow of this monitor instance signals Capture Event 4. |
| 0b101 | Overflow of this monitor instance signals Capture Event 5. |
| 0b110 | Overflow of this monitor instance signals Capture Event 6. |
| 0b111 | Reserved. |

#### Otherwise

Reserved, **RES0**.

#### TYPE, bits [7:0]

Monitor Type Code. The CSU monitor is TYPE = `0x43`.

TYPE is a read-only constant indicating the type of the monitor.

Reads as `0x43`.

Access to this field is **RO**.

## Accessing MSMON_CFG_CSU_CTL

This register is within the MPAM feature page memory frames.

If FEAT_MPAM is implemented, the following statements apply:

- In a system that supports Secure and Non-secure memory maps, there must be both Secure and Non-secure MPAM feature pages.
- MSMON_CFG_CSU_CTL_s must only be accessible from the Secure MPAM feature page. MSMON_CFG_CSU_CTL_ns must only be accessible from the Non-secure MPAM feature page.
- MSMON_CFG_CSU_CTL_s and MSMON_CFG_CSU_CTL_ns must be separate registers. The Secure instance (MSMON_CFG_CSU_CTL_s) accesses the cache storage usage monitor controls used for Secure PARTIDs, and the Non-secure instance (MSMON_CFG_CSU_CTL_ns) accesses the cache storage usage monitor controls used for Non-secure PARTIDs.

If both FEAT_MPAM and FEAT_RME are implemented, the following statements apply:

- In a system that supports Secure, Non-secure, Root, and Realm memory maps, there must be MPAM feature pages in all four address maps:
- MSMON_CFG_CSU_CTL_s must only be accessible from the Secure MPAM feature page.
- MSMON_CFG_CSU_CTL_ns must only be accessible from the Non-secure MPAM feature page.
- MSMON_CFG_CSU_CTL_rt must only be accessible from the Root MPAM feature page.
- MSMON_CFG_CSU_CTL_rl must only be accessible from the Realm MPAM feature page.
- MSMON_CFG_CSU_CTL_s, MSMON_CFG_CSU_CTL_ns, MSMON_CFG_CSU_CTL_rt, and MSMON_CFG_CSU_CTL_rl must be separate registers:
- The Secure instance (MSMON_CFG_CSU_CTL_s) accesses the cache storage usage monitor controls used for Secure PARTIDs.
- The Non-secure instance (MSMON_CFG_CSU_CTL_ns) accesses the cache storage usage monitor controls used for Non-secure PARTIDs.
- The Root instance (MSMON_CFG_CSU_CTL_rt) accesses the cache storage usage monitor controls used for Root PARTIDs.
- The Realm instance (MSMON_CFG_CSU_CTL_rl) accesses the cache storage usage monitor controls used for Realm PARTIDs.

If FEAT_MPAMv2_MSC_MON_SEC is implemented, all of the following apply:

- Access to MSMON_CFG_CSU_CTL is permitted only if the PA space of the access is allowed by both:
  - The feature page PA assignment, as defined by one of the following:
    - MPAMF_ROOTCR.PAS_MAP.
    - Non-secure when MPAMF_IDR.PAS_CFG is 0.
  - The monitor instance PA assignment, as defined by MSMON_CSU_ROOTCR.PAS.
- Otherwise, accesses to MSMON_CFG_CSU_CTL are RAZ/WI.
- The PA space can be configured independently for each monitor instance selected by MSMON_CFG_MON_SEL, and by MSMON_CFG_MON_SEL.RIS when implemented.

If any one of these features is implemented:

- FEAT_MPAMv0p1
- FEAT_MPAMv1p1
- FEAT_MPAMv2_MSC

then, the following statements apply:

- When RIS is implemented, loads and stores to MSMON_CFG_CSU_CTL access the cache storage usage monitor configuration settings for the cache resource instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).RIS and the cache storage usage monitor instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).MON_SEL.
- When RIS is not implemented, loads and stores to MSMON_CFG_CSU_CTL access the cache storage usage monitor configuration settings for the cache storage usage monitor instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).MON_SEL.

Otherwise, the following statements apply:

- Loads and stores to MSMON_CFG_CSU_CTL access the cache storage usage monitor configuration settings for the cache storage usage monitor instance selected by [MSMON_CFG_MON_SEL](ext-msmon_cfg_mon_sel.md).MON_SEL.

#### MSMON_CFG_CSU_CTL can be accessed through the memory-mapped interfaces

| Component | Offset |
| --- | --- |
| MPAM | `0x0818` |

When FEAT_MPAMv2_MSC is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_s | `0x0818` | MSMON_CFG_CSU_CTL_s |

When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_ns | `0x0818` | MSMON_CFG_CSU_CTL_ns |

When FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented, accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rt | `0x0818` | MSMON_CFG_CSU_CTL_rt |

When FEAT_RME is implemented and (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RW**.

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| MPAM | MPAMF_BASE_rl | `0x0818` | MSMON_CFG_CSU_CTL_rl |

When FEAT_RME is implemented and (FEAT_MPAMv1p0 is implemented or FEAT_MPAMv0p1 is implemented), accesses to this register are **RW**.
