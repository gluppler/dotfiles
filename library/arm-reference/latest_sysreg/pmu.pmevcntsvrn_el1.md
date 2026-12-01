# PMEVCNTSVR<n>_EL1, n = 0 - 30 — Performance Monitors Event Count Saved Value Registers

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/pmu.pmevcntsvrn_el1.html)

Captures the PMU Event counter \<n\>, [PMEVCNTR\<n\>_EL0](pmu.pmevcntrn_el0.md).

### Configuration

External register PMEVCNTSVR\<n\>_EL1 bits [63:0] are architecturally mapped to AArch64 System register [PMEVCNTSVR\<n\>_EL1[63:0]](AArch64-pmevcntsvrn_el1.md).

This register is present only when FEAT_PMUv3_SS is implemented and FEAT_PMUv3_EXT is implemented. Otherwise, direct accesses to PMEVCNTSVR\<n\>_EL1 are **RES0**.

PMEVCNTSVR\<n\>_EL1 is in the Core power domain.

If event counter n is not implemented:

- When `IsCorePowered()` && !`DoubleLockStatus()` && !`OSLockStatus()` && `AllowExternalPMUAccess(addrdesc)`, accesses are **RES0**.
- Otherwise, it is **CONSTRAINED UNPREDICTABLE** whether accesses to this register are **RES0** or generate an error response.

### Attributes

PMEVCNTSVR\<n\>_EL1 is a 64-bit register.

This register is part of the [PMU](pmu.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | EVCNT |

#### EVCNT, bits [63:0]

Sampled Event Count. The value of [PMEVCNTR\<n\>_EL0](pmu.pmevcntrn_el0.md) at the last successful Capture event.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x600 + (8 * n)` from PMU

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMSSAccess(addrdesc), accesses to this register generate an error response.
- When FEAT_PMUv3_EXTPMN is implemented, IsRange3Counter(n), and !IsMostSecureAccess(addrdesc), accesses to this register are **RAZ/WI**.
- Otherwise, accesses to this register are **RO**.
