# PMCR_EL0 — Performance Monitors Control Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/pmu.pmcr_el0.html)

Configures and controls the Performance Monitors counters.

### Configuration

External register PMCR_EL0 bits [63:32] are architecturally mapped to AArch64 System register [PMCR_EL0[63:32]](AArch64-pmcr_el0.md) when FEAT_PMUv3_EXT64 is implemented.

External register PMCR_EL0 bits [31:0] are architecturally mapped to AArch64 System register [PMCR_EL0[31:0]](AArch64-pmcr_el0.md).

External register PMCR_EL0 bits [10:0] are architecturally mapped to AArch32 System register [PMCR[10:0]](AArch32-pmcr.md).

This register is present only when FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented. Otherwise, direct accesses to PMCR_EL0 are **RES0**.

PMCR_EL0 is in the Core power domain.

This register is only partially mapped to the internal [PMCR](AArch32-pmcr.md) System register. An external agent must use other means to discover the information held in [PMCR](AArch32-pmcr.md)[31:11], such as accessing [PMCFGR](pmu.pmcfgr.md) and the ID registers.

### Attributes

PMCR_EL0 is a:

- 64-bit register when FEAT_PMUv3_EXT64 is implemented
- 32-bit register otherwise

This register is part of the [PMU](pmu.md) block.

## Field descriptions

### When FEAT_PMUv3_EXT64 is implemented:

| Bits | Field |
| --- | --- |
| `[63:33]` | RES0 |
| `[32]` | FZS |
| `[31:11]` | RAZ/WI |
| `[10]` | RES0 |
| `[9]` | FZO |
| `[8]` | RES0 |
| `[7]` | LP |
| `[6]` | LC |
| `[5]` | DP |
| `[4]` | X |
| `[3]` | D |
| `[2]` | C |
| `[1]` | P |
| `[0]` | E |

#### Bits [63:33]

Reserved, **RES0**.

#### FZS, bit [32] when FEAT_SPEv1p2 is implemented

Freeze-on-SPE event. Stop counters when [PMBLIMITR_EL1](AArch64-pmblimitr_el1.md).{PMFZ,E} is {1,1} and profiling is stopped.

| FZS | Meaning |
| --- | --- |
| 0b0 | Do not freeze on a Statistical Profiling Buffer Management event. |
| 0b1 | Affected counters do not count following a Statistical Profiling Buffer Management event. |

The pseudocode function `SPEProfilingStopped()` describes when profiling is stopped.

The counters affected by this field are:

- The event counters in the first range.
- If FEAT_PMUv3_ICNTR is implemented, the instruction counter [PMICNTR_EL0](pmu.pmicntr_el0.md).
- If FEAT_SPE_DPFZS is implemented and PMCR_EL0.DP is 1, the cycle counter [PMCCNTR_EL0](pmu.pmccntr_el0.md).

Other event counters are not affected by this field.

When FEAT_SPE_DPFZS is not implemented or PMCR_EL0.DP is 0, [PMCCNTR_EL0](pmu.pmccntr_el0.md) is not affected by this field.

For more information about event counter ranges, see [MDCR_EL2](AArch64-mdcr_el2.md).HPMN.

The reset behavior of this field is:

- On a Warm reset:
  - When FEAT_AA32 is implemented, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [31:11]

Reserved, RAZ/WI.

Hardware must implement this field as RAZ/WI. Software must not rely on the register reading as zero, and must use a read-modify-write sequence to write to the register.

#### Bit [10]

Reserved, **RES0**.

#### FZO, bit [9] when FEAT_PMUv3p7 is implemented

Freeze-on-overflow. Stop event counters on overflow.

| FZO | Meaning |
| --- | --- |
| 0b0 | Do not freeze on overflow. |
| 0b1 | Affected counters do not count when any of the following applies:<br>• For any event counter [PMEVCNTR\<m\>_EL0](pmu.pmevcntrn_el0.md) in the first range, [PMOVSCLR_EL0](pmu.pmovsclr_el0.md)[m] is 1.<br>• FEAT_PMUv3_ICNTR is implemented and [PMOVSCLR_EL0](pmu.pmovsclr_el0.md).F0 is 1. |

The counters affected by this field are:

- The event counters in the first range.
- If FEAT_PMUv3_ICNTR is implemented, the instruction counter [PMICNTR_EL0](pmu.pmicntr_el0.md).
- If PMCR_EL0.DP is 1, the cycle counter [PMCCNTR_EL0](pmu.pmccntr_el0.md).

Other event counters are not affected by this field.

When PMCR_EL0.DP is 0, [PMCCNTR_EL0](pmu.pmccntr_el0.md) is not affected by this field.

For more information about event counter ranges, see [MDCR_EL2](AArch64-mdcr_el2.md).HPMN.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit [8]

Reserved, **RES0**.

#### LP, bit [7] when FEAT_PMUv3p5 is implemented

Long event counter enable. Determines when unsigned overflow is recorded by [PMOVSCLR_EL0](pmu.pmovsclr_el0.md).P[n].

| LP | Meaning |
| --- | --- |
| 0b0 | Event counter overflow on increment that causes unsigned overflow of [PMEVCNTR\<n\>_EL0](pmu.pmevcntrn_el0.md)[31:0]. |
| 0b1 | Event counter overflow on increment that causes unsigned overflow of [PMEVCNTR\<n\>_EL0](pmu.pmevcntrn_el0.md)[63:0]. |

When FEAT_EBEP is implemented and the PMU Profiling exception is enabled, the Effective value of this field is 1.

The counters affected by this field are the event counters in the first range. For more information about event counter ranges, see [MDCR_EL2](AArch64-mdcr_el2.md).HPMN.

Other event counters and [PMCCNTR_EL0](pmu.pmccntr_el0.md) are not affected by this field.

When FEAT_PMUv3_ICNTR is implemented, [PMICNTR_EL0](pmu.pmicntr_el0.md) is not affected by this field.

The reset behavior of this field is:

- On a Warm reset:
  - When FEAT_AA64 is not implemented, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### LC, bit [6] when FEAT_AA32 is implemented

Long cycle counter enable. Determines when unsigned overflow is recorded by [PMOVSCLR_EL0](pmu.pmovsclr_el0.md).C.

| LC | Meaning |
| --- | --- |
| 0b0 | Cycle counter overflow on increment that causes unsigned overflow of [PMCCNTR_EL0](pmu.pmccntr_el0.md)[31:0]. |
| 0b1 | Cycle counter overflow on increment that causes unsigned overflow of [PMCCNTR_EL0](pmu.pmccntr_el0.md)[63:0]. |

When FEAT_EBEP is implemented and the PMU Profiling exception is enabled, the Effective value of this field is 1.

Arm deprecates use of PMCR_EL0.LC = 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES1**.

#### DP, bit [5] when EL3 is implemented, or (FEAT_PMUv3p1 is implemented and EL2 is implemented), or FEAT_PMUv3p7 is implemented, or FEAT_SPE_DPFZS is implemented

Disable cycle counter when event counting is prohibited.

| DP | Meaning |
| --- | --- |
| 0b0 | Cycle counting by [PMCCNTR_EL0](pmu.pmccntr_el0.md) is not affected by this mechanism. |
| 0b1 | Cycle counting by [PMCCNTR_EL0](pmu.pmccntr_el0.md) is disabled in prohibited regions and when event counting is frozen:<br>• If FEAT_PMUv3p1 is implemented, EL2 is implemented, and [MDCR_EL2](AArch64-mdcr_el2.md).HPMD or [HDCR](AArch32-hdcr.md).HPMD is 1, then cycle counting by [PMCCNTR_EL0](pmu.pmccntr_el0.md) is disabled at EL2.<br>• If FEAT_SPE_DPFZS is implemented and event counting is frozen by PMCR_EL0.FZS, then cycle counting by [PMCCNTR_EL0](pmu.pmccntr_el0.md) is disabled.<br>• If FEAT_PMUv3p7 is implemented and event counting is frozen by PMCR_EL0.FZO, then cycle counting by [PMCCNTR_EL0](pmu.pmccntr_el0.md) is disabled.<br>• If FEAT_PMUv3p7 is implemented, EL3 is implemented and using AArch64, and [MDCR_EL3](AArch64-mdcr_el3.md).MPMX is 1, then cycle counting by [PMCCNTR_EL0](pmu.pmccntr_el0.md) is disabled at EL3.<br>• If EL3 is implemented, [MDCR_EL3](AArch64-mdcr_el3.md).SPME or [SDCR](AArch32-sdcr.md).SPME is 0, and one of FEAT_PMUv3p7 is not implemented, EL3 is using AArch32, or [MDCR_EL3](AArch64-mdcr_el3.md).MPMX is 0, then cycle counting by [PMCCNTR_EL0](pmu.pmccntr_el0.md) is disabled at EL3 and in Secure state. |

The conditions when this field disables the cycle counter are the same as when event counting by an event counter in the first range is prohibited or frozen. For more information about event counter ranges, see [MDCR_EL2](AArch64-mdcr_el2.md).HPMN.

If FEAT_PMUv3p7 and FEAT_SPEv1p2 are implemented, meaning PMCR_EL0.FZS is implemented, and FEAT_SPE_DPFZS is not implemented, then cycle counting by [PMCCNTR_EL0](pmu.pmccntr_el0.md) is not affected by PMCR_EL0.FZS.

For more information, see 'Prohibiting event and cycle counting'.

The reset behavior of this field is:

- On a Warm reset:
  - When FEAT_AA64 is not implemented, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### X, bit [4] when the implementation includes a PMU event export bus

Enable export of events in an **IMPLEMENTATION DEFINED** PMU event export bus.

| X | Meaning |
| --- | --- |
| 0b0 | Do not export events. |
| 0b1 | Export events where not prohibited. |

This field enables the exporting of events over an **IMPLEMENTATION DEFINED** PMU event export bus to another device.

No events are exported when counting is prohibited.

This field does not affect the generation of Performance Monitors overflow interrupt requests or signaling to a cross-trigger interface (CTI) that can be implemented as signals exported from the PE.

If FEAT_ETE is implemented, this field does not affect the use of PMU events as an External Input by the trace unit.

If FEAT_ETMv4 is implemented, this field does affect the use of PMU events as an External Input by the trace unit.

The reset behavior of this field is:

- On a Warm reset:
  - When FEAT_AA64 is not implemented, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### D, bit [3] when FEAT_AA32 is implemented

Clock divider.

| D | Meaning |
| --- | --- |
| 0b0 | When enabled, [PMCCNTR_EL0](pmu.pmccntr_el0.md) counts every clock cycle. |
| 0b1 | When enabled, [PMCCNTR_EL0](pmu.pmccntr_el0.md) counts once every 64 clock cycles. |

If the Effective value of PMCR_EL0.LC is 1, then this field is ignored and the cycle counter counts every clock cycle.

Arm deprecates use of PMCR_EL0.D = 1.

The reset behavior of this field is:

- On a Warm reset:
  - When FEAT_AA64 is not implemented, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### C, bit [2]

Cycle counter reset. The effects of writing to this field are:

| C | Meaning |
| --- | --- |
| 0b0 | No action. |
| 0b1 | Reset [PMCCNTR_EL0](pmu.pmccntr_el0.md) to zero. |

> Resetting [PMCCNTR_EL0](pmu.pmccntr_el0.md) does not change the cycle counter overflow field. The value of PMCR_EL0.LC is ignored, and bits [63:0] of the cycle counter are reset.

Access to this field is **WO/RAZ**.

#### P, bit [1]

Event counter reset.

| P | Meaning |
| --- | --- |
| 0b0 | No action. |
| 0b1 | Reset all affected event counters [PMEVCNTR\<n\>_EL0](pmu.pmevcntrn_el0.md) to zero. |

The event counters affected by this field are:

- If FEAT_PMUv3_EXTPMN is implemented and the access to this register is a Most secure access, all event counters.
- Otherwise, only event counters in the first and second ranges.

Writes to this field do not affect other event counters, the cycle counter [PMCCNTR_EL0](pmu.pmccntr_el0.md), or the instruction counter [PMICNTR_EL0](pmu.pmicntr_el0.md).

For more information about event counter ranges, see [MDCR_EL2](AArch64-mdcr_el2.md).HPMN.

> Resetting the event counters does not change the event counter overflow fields. If FEAT_PMUv3p5 is implemented, the values of [MDCR_EL2](AArch64-mdcr_el2.md).HLP or [HDCR](AArch32-hdcr.md).HLP and PMCR_EL0.LP are ignored, and bits [63:0] of all affected event counters are reset.

Access to this field is **WO/RAZ**.

#### E, bit [0]

Enable.

| E | Meaning |
| --- | --- |
| 0b0 | Affected counters are disabled and do not count. |
| 0b1 | Affected counters are enabled by [PMCNTENSET_EL0](pmu.pmcntenset_el0.md). |

The counters affected by this field are:

- The event counters in the first range. For more information about event counter ranges, see [MDCR_EL2](AArch64-mdcr_el2.md).HPMN.
- If FEAT_PMUv3_ICNTR is implemented, the instruction counter [PMICNTR_EL0](pmu.pmicntr_el0.md).
- The cycle counter [PMCCNTR_EL0](pmu.pmccntr_el0.md).

Other event counters are not affected by this field.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

### Otherwise:

| Bits | Field |
| --- | --- |
| `[31:11]` | RAZ/WI |
| `[10]` | RES0 |
| `[9]` | FZO |
| `[8]` | RES0 |
| `[7]` | LP |
| `[6]` | LC |
| `[5]` | DP |
| `[4]` | X |
| `[3]` | D |
| `[2]` | C |
| `[1]` | P |
| `[0]` | E |

#### Bits [31:11]

Reserved, RAZ/WI.

Hardware must implement this field as RAZ/WI. Software must not rely on the register reading as zero, and must use a read-modify-write sequence to write to the register.

#### Bit [10]

Reserved, **RES0**.

#### FZO, bit [9] when FEAT_PMUv3p7 is implemented

Freeze-on-overflow. Stop event counters on overflow.

| FZO | Meaning |
| --- | --- |
| 0b0 | Do not freeze on overflow. |
| 0b1 | Affected counters do not count when any of the following applies:<br>• For any event counter [PMEVCNTR\<m\>_EL0](pmu.pmevcntrn_el0.md) in the first range, [PMOVSCLR_EL0](pmu.pmovsclr_el0.md)[m] is 1.<br>• FEAT_PMUv3_ICNTR is implemented and [PMOVSCLR_EL0](pmu.pmovsclr_el0.md).F0 is 1. |

The counters affected by this field are:

- The event counters in the first range.
- If FEAT_PMUv3_ICNTR is implemented, the instruction counter [PMICNTR_EL0](pmu.pmicntr_el0.md).
- If PMCR_EL0.DP is 1, the cycle counter [PMCCNTR_EL0](pmu.pmccntr_el0.md).

Other event counters are not affected by this field.

When PMCR_EL0.DP is 0, [PMCCNTR_EL0](pmu.pmccntr_el0.md) is not affected by this field.

For more information about event counter ranges, see [MDCR_EL2](AArch64-mdcr_el2.md).HPMN.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit [8]

Reserved, **RES0**.

#### LP, bit [7] when FEAT_PMUv3p5 is implemented

Long event counter enable. Determines when unsigned overflow is recorded by [PMOVSCLR_EL0](pmu.pmovsclr_el0.md).P[n].

| LP | Meaning |
| --- | --- |
| 0b0 | Event counter overflow on increment that causes unsigned overflow of [PMEVCNTR\<n\>_EL0](pmu.pmevcntrn_el0.md)[31:0]. |
| 0b1 | Event counter overflow on increment that causes unsigned overflow of [PMEVCNTR\<n\>_EL0](pmu.pmevcntrn_el0.md)[63:0]. |

When FEAT_EBEP is implemented and the PMU Profiling exception is enabled, the Effective value of this field is 1.

The counters affected by this field are the event counters in the first range. For more information about event counter ranges, see [MDCR_EL2](AArch64-mdcr_el2.md).HPMN.

Other event counters and [PMCCNTR_EL0](pmu.pmccntr_el0.md) are not affected by this field.

When FEAT_PMUv3_ICNTR is implemented, [PMICNTR_EL0](pmu.pmicntr_el0.md) is not affected by this field.

The reset behavior of this field is:

- On a Warm reset:
  - When FEAT_AA64 is not implemented, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### LC, bit [6] when FEAT_AA32 is implemented

Long cycle counter enable. Determines when unsigned overflow is recorded by [PMOVSCLR_EL0](pmu.pmovsclr_el0.md).C.

| LC | Meaning |
| --- | --- |
| 0b0 | Cycle counter overflow on increment that causes unsigned overflow of [PMCCNTR_EL0](pmu.pmccntr_el0.md)[31:0]. |
| 0b1 | Cycle counter overflow on increment that causes unsigned overflow of [PMCCNTR_EL0](pmu.pmccntr_el0.md)[63:0]. |

When FEAT_EBEP is implemented and the PMU Profiling exception is enabled, the Effective value of this field is 1.

Arm deprecates use of PMCR_EL0.LC = 0.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES1**.

#### DP, bit [5] when EL3 is implemented, or (FEAT_PMUv3p1 is implemented and EL2 is implemented), or FEAT_PMUv3p7 is implemented, or FEAT_SPE_DPFZS is implemented

Disable cycle counter when event counting is prohibited.

| DP | Meaning |
| --- | --- |
| 0b0 | Cycle counting by [PMCCNTR_EL0](pmu.pmccntr_el0.md) is not affected by this mechanism. |
| 0b1 | Cycle counting by [PMCCNTR_EL0](pmu.pmccntr_el0.md) is disabled in prohibited regions and when event counting is frozen:<br>• If FEAT_PMUv3p1 is implemented, EL2 is implemented, and [MDCR_EL2](AArch64-mdcr_el2.md).HPMD or [HDCR](AArch32-hdcr.md).HPMD is 1, then cycle counting by [PMCCNTR_EL0](pmu.pmccntr_el0.md) is disabled at EL2.<br>• If FEAT_SPE_DPFZS is implemented and event counting is frozen by PMCR_EL0.FZS, then cycle counting by [PMCCNTR_EL0](pmu.pmccntr_el0.md) is disabled.<br>• If FEAT_PMUv3p7 is implemented and event counting is frozen by PMCR_EL0.FZO, then cycle counting by [PMCCNTR_EL0](pmu.pmccntr_el0.md) is disabled.<br>• If FEAT_PMUv3p7 is implemented, EL3 is implemented and using AArch64, and [MDCR_EL3](AArch64-mdcr_el3.md).MPMX is 1, then cycle counting by [PMCCNTR_EL0](pmu.pmccntr_el0.md) is disabled at EL3.<br>• If EL3 is implemented, [MDCR_EL3](AArch64-mdcr_el3.md).SPME or [SDCR](AArch32-sdcr.md).SPME is 0, and one of FEAT_PMUv3p7 is not implemented, EL3 is using AArch32, or [MDCR_EL3](AArch64-mdcr_el3.md).MPMX is 0, then cycle counting by [PMCCNTR_EL0](pmu.pmccntr_el0.md) is disabled at EL3 and in Secure state. |

The conditions when this field disables the cycle counter are the same as when event counting by an event counter in the first range is prohibited or frozen. For more information about event counter ranges, see [MDCR_EL2](AArch64-mdcr_el2.md).HPMN.

If FEAT_PMUv3p7 and FEAT_SPEv1p2 are implemented, meaning PMCR_EL0.FZS is implemented, and FEAT_SPE_DPFZS is not implemented, then cycle counting by [PMCCNTR_EL0](pmu.pmccntr_el0.md) is not affected by PMCR_EL0.FZS.

For more information, see 'Prohibiting event and cycle counting'.

The reset behavior of this field is:

- On a Warm reset:
  - When FEAT_AA64 is not implemented, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### X, bit [4] when the implementation includes a PMU event export bus

Enable export of events in an **IMPLEMENTATION DEFINED** PMU event export bus.

| X | Meaning |
| --- | --- |
| 0b0 | Do not export events. |
| 0b1 | Export events where not prohibited. |

This field enables the exporting of events over an **IMPLEMENTATION DEFINED** PMU event export bus to another device.

No events are exported when counting is prohibited.

This field does not affect the generation of Performance Monitors overflow interrupt requests or signaling to a cross-trigger interface (CTI) that can be implemented as signals exported from the PE.

If FEAT_ETE is implemented, this field does not affect the use of PMU events as an External Input by the trace unit.

If FEAT_ETMv4 is implemented, this field does affect the use of PMU events as an External Input by the trace unit.

The reset behavior of this field is:

- On a Warm reset:
  - When FEAT_AA64 is not implemented, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, RAZ/WI.

#### D, bit [3] when FEAT_AA32 is implemented

Clock divider.

| D | Meaning |
| --- | --- |
| 0b0 | When enabled, [PMCCNTR_EL0](pmu.pmccntr_el0.md) counts every clock cycle. |
| 0b1 | When enabled, [PMCCNTR_EL0](pmu.pmccntr_el0.md) counts once every 64 clock cycles. |

If the Effective value of PMCR_EL0.LC is 1, then this field is ignored and the cycle counter counts every clock cycle.

Arm deprecates use of PMCR_EL0.D = 1.

The reset behavior of this field is:

- On a Warm reset:
  - When FEAT_AA64 is not implemented, this field resets to `'0'`.
  - Otherwise, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### C, bit [2]

Cycle counter reset. The effects of writing to this field are:

| C | Meaning |
| --- | --- |
| 0b0 | No action. |
| 0b1 | Reset [PMCCNTR_EL0](pmu.pmccntr_el0.md) to zero. |

> Resetting [PMCCNTR_EL0](pmu.pmccntr_el0.md) does not change the cycle counter overflow field. The value of PMCR_EL0.LC is ignored, and bits [63:0] of the cycle counter are reset.

Access to this field is **WO/RAZ**.

#### P, bit [1]

Event counter reset.

| P | Meaning |
| --- | --- |
| 0b0 | No action. |
| 0b1 | Reset all affected event counters [PMEVCNTR\<n\>_EL0](pmu.pmevcntrn_el0.md) to zero. |

The event counters affected by this field are:

- If FEAT_PMUv3_EXTPMN is implemented and the access to this register is a Most secure access, all event counters.
- Otherwise, only event counters in the first and second ranges.

Writes to this field do not affect other event counters, the cycle counter [PMCCNTR_EL0](pmu.pmccntr_el0.md), or the instruction counter [PMICNTR_EL0](pmu.pmicntr_el0.md).

For more information about event counter ranges, see [MDCR_EL2](AArch64-mdcr_el2.md).HPMN.

> Resetting the event counters does not change the event counter overflow fields. If FEAT_PMUv3p5 is implemented, the values of [MDCR_EL2](AArch64-mdcr_el2.md).HLP or [HDCR](AArch32-hdcr.md).HLP and PMCR_EL0.LP are ignored, and bits [63:0] of all affected event counters are reset.

Access to this field is **WO/RAZ**.

#### E, bit [0]

Enable.

| E | Meaning |
| --- | --- |
| 0b0 | Affected counters are disabled and do not count. |
| 0b1 | Affected counters are enabled by [PMCNTENSET_EL0](pmu.pmcntenset_el0.md). |

The counters affected by this field are:

- The event counters in the first range. For more information about event counter ranges, see [MDCR_EL2](AArch64-mdcr_el2.md).HPMN.
- If FEAT_PMUv3_ICNTR is implemented, the instruction counter [PMICNTR_EL0](pmu.pmicntr_el0.md).
- The cycle counter [PMCCNTR_EL0](pmu.pmccntr_el0.md).

Other event counters are not affected by this field.

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

## Access Instructions

Accesses to this register use the following encodings:

#### When FEAT_PMUv3_EXT32 is implemented

Accessible at offset `0xE04` from PMU

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == '0') and OSLockStatus(), accesses to this register generate an error response.
- When SoftwareLockStatus(addrdesc), accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.

#### When FEAT_PMUv3_EXT64 is implemented

Accessible at offset `0xE10` from PMU

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == '0') and OSLockStatus(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RW**.
