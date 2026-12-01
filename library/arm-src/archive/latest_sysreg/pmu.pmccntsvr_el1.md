# PMCCNTSVR_EL1 — Performance Monitors Cycle Count Saved Value Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/pmu.pmccntsvr_el1.html)

Captures the PMU Cycle counter, [PMCCNTR_EL0](pmu.pmccntr_el0.md).

### Configuration

External register PMCCNTSVR_EL1 bits [63:0] are architecturally mapped to AArch64 System register [PMCCNTSVR_EL1[63:0]](AArch64-pmccntsvr_el1.md).

This register is present only when FEAT_PMUv3_SS is implemented and FEAT_PMUv3_EXT is implemented. Otherwise, direct accesses to PMCCNTSVR_EL1 are **RES0**.

### Attributes

PMCCNTSVR_EL1 is a 64-bit register.

This register is part of the [PMU](pmu.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | CCNT |

#### CCNT, bits [63:0]

Sampled Cycle Count. The value of [PMCCNTR_EL0](pmu.pmccntr_el0.md) at the last successful Capture event.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x6F8` from PMU

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMSSAccess(addrdesc), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
