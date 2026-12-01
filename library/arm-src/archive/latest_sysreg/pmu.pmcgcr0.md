# PMCGCR0 — Counter Group Configuration Register 0

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/pmu.pmcgcr0.html)

Encodes the number of counters accessible.

### Configuration

This register is present only when FEAT_PMUv3_ICNTR is implemented, FEAT_PMUv3_EXT is implemented, and FEAT_PMUv3 is implemented. Otherwise, direct accesses to PMCGCR0 are **RES0**.

PMCGCR0 is in the Core power domain.

### Attributes

PMCGCR0 is a:

- 64-bit register when FEAT_PMUv3_EXT64 is implemented
- 32-bit register otherwise

This register is part of the [PMU](pmu.md) block.

## Field descriptions

### When FEAT_PMUv3_EXT64 is implemented:

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:16]` | RES0 |
| `[15:8]` | CG1NC |
| `[7:0]` | CG0NC |

#### Bits [63:16]

Reserved, **RES0**.

#### CG1NC, bits [15:8]

Number of counters in group 1, which comprises the instruction counter [PMICNTR_EL0](pmu.pmicntr_el0.md).

| CG1NC | Meaning |
| --- | --- |
| 0x01 | [PMICNTR_EL0](pmu.pmicntr_el0.md) implemented. |

Other values are reserved.

Access to this field is **RO**.

#### CG0NC, bits [7:0]

Number of counters in group 0, which comprises the event counters [PMEVCNTR\<n\>_EL0](pmu.pmevcntrn_el0.md) and the cycle counter [PMCCNTR_EL0](pmu.pmccntr_el0.md).

When FEAT_PMUv3_EXTPMN is implemented and the external access to this register is not a Most secure access, this field reads as the Effective value of [PMCCR](pmu.pmccr.md).EPMN plus one.

Otherwise, this field reads as the number of event counters implemented plus one.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

### Otherwise:

| Bits | Field |
| --- | --- |
| `[31:16]` | RES0 |
| `[15:8]` | CG1NC |
| `[7:0]` | CG0NC |

#### Bits [31:16]

Reserved, **RES0**.

#### CG1NC, bits [15:8]

Number of counters in group 1, which comprises the instruction counter [PMICNTR_EL0](pmu.pmicntr_el0.md).

| CG1NC | Meaning |
| --- | --- |
| 0x01 | [PMICNTR_EL0](pmu.pmicntr_el0.md) implemented. |

Other values are reserved.

Access to this field is **RO**.

#### CG0NC, bits [7:0]

Number of counters in group 0, which comprises the event counters [PMEVCNTR\<n\>_EL0](pmu.pmevcntrn_el0.md) and the cycle counter [PMCCNTR_EL0](pmu.pmccntr_el0.md).

When FEAT_PMUv3_EXTPMN is implemented and the external access to this register is not a Most secure access, this field reads as the Effective value of [PMCCR](pmu.pmccr.md).EPMN plus one.

Otherwise, this field reads as the number of event counters implemented plus one.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings:

#### When FEAT_PMUv3_EXT32 is implemented

[31:0] Accessible at offset `0xCE0` from PMU

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == '0') and OSLockStatus(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.

#### When FEAT_PMUv3_EXT64 is implemented

[63:0] Accessible at offset `0xCE0` from PMU

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == '0') and OSLockStatus(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
