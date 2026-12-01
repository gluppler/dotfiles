# PMEVCNTR<n>_EL0, n = 0 - 30 — Performance Monitors Event Count Registers

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/pmu.pmevcntrn_el0.html)

Holds event counter \<n\>, which counts events, where \<n\> is 0 to 30.

### Configuration

External register PMEVCNTR\<n\>_EL0 bits [63:0] are architecturally mapped to AArch64 System register [PMEVCNTR\<n\>_EL0[63:0]](AArch64-pmevcntrn_el0.md) when FEAT_PMUv3_EXT64 is implemented or FEAT_PMUv3p5 is implemented.

External register PMEVCNTR\<n\>_EL0 bits [31:0] are architecturally mapped to AArch64 System register [PMEVCNTR\<n\>_EL0[31:0]](AArch64-pmevcntrn_el0.md) when FEAT_PMUv3_EXT32 is implemented and FEAT_PMUv3p5 is not implemented.

External register PMEVCNTR\<n\>_EL0 bits [31:0] are architecturally mapped to AArch32 System register [PMEVCNTR\<n\>[31:0]](AArch32-pmevcntrn.md).

This register is present only when FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented. Otherwise, direct accesses to PMEVCNTR\<n\>_EL0 are **RES0**.

PMEVCNTR\<n\>_EL0 is in the Core power domain.

### Attributes

PMEVCNTR\<n\>_EL0 is a:

- 64-bit register when FEAT_PMUv3p5 is implemented
- 32-bit register otherwise

This register is part of the [PMU](pmu.md) block.

## Field descriptions

### When FEAT_PMUv3p5 is implemented:

| Bits | Field |
| --- | --- |
| `[63:0]` | EVCNT |

#### EVCNT, bits [63:0]

Event counter n. Value of event counter n, where n is the number of this register and is a number from 0 to 30.

If the highest implemented Exception level is using AArch32, the optional external interface to the performance monitors is implemented, and the [PMCR](AArch32-pmcr.md).LP and [HDCR](AArch32-hdcr.md).HLP bits are RAZ/WI, then locations in the external interface to the performance monitors that map to PMEVCNTR\<n\>_EL0[63:32] return **UNKNOWN** values on reads.

If the implementation does not support AArch64, bits [63:32] of the event counters are not required to be implemented.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

### Otherwise:

| Bits | Field |
| --- | --- |
| `[31:0]` | EVCNT |

#### EVCNT, bits [31:0]

Event counter n. Value of event counter n, where n is the number of this register and is a number from 0 to 30.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

If FEAT_PMUv3p5 is not implemented, when `IsCorePowered()`, `DoubleLockStatus()`, `OSLockStatus()` or !`AllowExternalPMUAccess()`, 32-bit accesses to `0x004`+8×n have a **CONSTRAINED UNPREDICTABLE** behavior.

Accesses to this register use the following encodings:

#### When FEAT_PMUv3_EXT64 is implemented

[63:0] Accessible at offset `0x000 + (8 * n)` from PMU

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == '0') and OSLockStatus(), accesses to this register generate an error response.
- When FEAT_PMUv3_EXTPMN is implemented, IsRange3Counter(n), and !IsMostSecureAccess(addrdesc), accesses to this register are **RAZ/WI**.
- Otherwise, accesses to this register are **RW**.

#### When FEAT_PMUv3_EXT32 is implemented and FEAT_PMUv3p5 is implemented

[63:0] Accessible at offset `0x000 + (8 * n)` from PMU

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == '0') and OSLockStatus(), accesses to this register generate an error response.
- When FEAT_PMUv3_EXTPMN is implemented, IsRange3Counter(n), and !IsMostSecureAccess(addrdesc), accesses to this register are **RAZ/WI**.
- When SoftwareLockStatus(addrdesc), accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.

#### When FEAT_PMUv3_EXT32 is implemented and FEAT_PMUv3p5 is not implemented

[31:0] Accessible at offset `0x000 + (8 * n)` from PMU

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == '0') and OSLockStatus(), accesses to this register generate an error response.
- When SoftwareLockStatus(addrdesc), accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
