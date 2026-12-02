# PMCCR — PMU Configuration Control Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/pmu.pmccr.html)

Contains PMU configuration controls.

### Configuration

This register is present only when FEAT_PMUv3_EXTPMN is implemented. Otherwise, direct accesses to PMCCR are **RES0**.

### Attributes

PMCCR is a 64-bit register.

This register is part of the [PMU](pmu.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:9]` | RES0 |
| `[8]` | OSLO |
| `[7]` | EPME |
| `[6:5]` | RES0 |
| `[4:0]` | EPMN |

#### Bits [63:9]

Reserved, **RES0**.

#### OSLO, bit [8] when FEAT_PMUv3_EXTPMN is implemented

OS Lock Override.

| OSLO | Meaning |
| --- | --- |
| 0b0 | No external access to any Performance Monitor register is affected by this control. |
| 0b1 | For the purpose of determining the access permissions of Performance Monitor registers, an external access that is a Most secure access ignores [OSLSR_EL1](AArch64-oslsr_el1.md).OSLK. |

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### EPME, bit [7] when FEAT_PMUv3_EXTPMN is implemented

External Enable.

| EPME | Meaning |
| --- | --- |
| 0b0 | Affected counters are disabled and do not count. |
| 0b1 | Affected counters are enabled by [PMCNTENSET_EL0](pmu.pmcntenset_el0.md). |

The counters affected by this field are the event counters in the third range.

Other event counters, [PMCCNTR_EL0](pmu.pmccntr_el0.md), and, if FEAT_PMUv3_ICNTR is implemented, [PMICNTR_EL0](pmu.pmicntr_el0.md) are not affected by this field.

If the Effective value of PMCCR.EPMN is equal to NUM_PMU_COUNTERS, then this field has no effect.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### Bits [6:5]

Reserved, **RES0**.

#### EPMN, bits [4:0] when FEAT_PMUv3_EXTPMN is implemented

Defines the number of event counters [PMEVCNTR\<n\>_EL0](pmu.pmevcntrn_el0.md) and, if FEAT_PMUv3_SS is implemented, snapshot registers [PMEVCNTSVR\<n\>_EL1](pmu.pmevcntsvrn_el1.md), that are reserved for external use.

PMCCR.EPMN divides the event counters into event counters that are accessible from self-hosted software, and which might be further divided into first and second ranges by [MDCR_EL2](AArch64-mdcr_el2.md).HPMN, and a third range that is inaccessible from self-hosted software.

If PMCCR.EPMN is not 0 and is less than the number of PMU event counters implemented by the PE, NUM_PMU_COUNTERS, then event counters [0..(PMCCR.EPMN-1)] are in the first and second ranges, and event counters [PMCCR.EPMN..(NUM_PMU_COUNTERS-1)] are in the third range.

If PMCCR.EPMN is equal to NUM_PMU_COUNTERS, or FEAT_PMUv3_EXTPMN is not implemented, then all of the following apply:

- All counters are in the first and second ranges.
- No counters are in the third range.

If PMCCR.EPMN is zero, then all of the following apply:

- No counters are in the first and second ranges.
- All counters are in the third range.

All the following apply for an event counter [PMEVCNTR\<n\>_EL0](pmu.pmevcntrn_el0.md) in the third range:

- The counter is accessible to a Most secure access of [PMEVCNTR\<n\>_EL0](pmu.pmevcntrn_el0.md). That is, an external access which is one of the following:
  - Root access, when FEAT_RME is implemented.
  - Secure access, when FEAT_RME is not implemented and Secure state is implemented.
  - Non-secure access, otherwise.
- The counter is not accessible to other external accesses, or as the System register [PMEVCNTR\<n\>_EL0](AArch64-pmevcntrn_el0.md) at any Exception level.
- The counter overflow flag [PMOVSSET_EL0](pmu.pmovsset_el0.md)[n] is set on unsigned overflow of [PMEVCNTR\<n\>_EL0](pmu.pmevcntrn_el0.md)[63:0].
- PMCCR.EPME and [PMCNTENSET_EL0](pmu.pmcntenset_el0.md) enable operation of the event counter.

If FEAT_PMUv3_SS is implemented, then all of the following apply for an event counter snapshot register [PMEVCNTSVR\<n\>_EL1](pmu.pmevcntsvrn_el1.md) in the third range:

- The event counter snapshot register is accessible to a Most secure access of [PMEVCNTSVR\<n\>_EL1](pmu.pmevcntsvrn_el1.md).
- The event counter snapshot register is not accessible to other external accesses, or as the System register [PMEVCNTSVR\<n\>_EL1](AArch64-pmevcntsvrn_el1.md) at any Exception level.

For information about counters in the first and second ranges, see the description of [MDCR_EL2](AArch64-mdcr_el2.md).HPMN.

Values greater than NUM_PMU_COUNTERS are reserved.

If this field is set to a reserved value, then the following **CONSTRAINED UNPREDICTABLE** behaviors apply:

- The value returned by an external read of PMCCR.EPMN is **UNKNOWN** and less than or equal to 31.
- For the purpose of indirect reads of PMCCR.EPMN as a result of the following reads, the Effective value of PMCCR.EPMN is **UNKNOWN** and less than or equal to 31:
  - Direct reads of [PMCR_EL0](AArch64-pmcr_el0.md).N or [PMCR](AArch32-pmcr.md).N.
  - Direct reads of [MDCR_EL2](AArch64-mdcr_el2.md).HPMN.
  - External reads of [PMCFGR](pmu.pmcfgr.md).N.
  - If FEAT_PMUv3_ICNTR is implemented, external reads of [PMCGCR0](pmu.pmcgcr0.md).CG0NC.
- For all other purposes the Effective value of PMCCR.EPMN is **UNKNOWN** and less than or equal to NUM_PMU_COUNTERS.

If FEAT_PMUv3_EXTPMN is not implemented, then the Effective value of PMCCR.EPMN is NUM_PMU_COUNTERS.

The reset behavior of this field is:

- On a Cold reset, this field resets to the expression `NUM_PMU_COUNTERS`.

#### Otherwise

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0xE58` from PMU

- When DoubleLockStatus() or !IsCorePowered(), accesses to this register generate an error response.
- When !IsMostSecureAccess(addrdesc), accesses to this register are **RAZ/WI**.
- Otherwise, accesses to this register are **RW**.
