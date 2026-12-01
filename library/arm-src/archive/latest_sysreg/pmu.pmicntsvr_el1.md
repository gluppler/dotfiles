# PMICNTSVR_EL1 — Performance Monitors Instruction Count Saved Value Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/pmu.pmicntsvr_el1.html)

Captures the PMU Instruction counter, [PMICNTR_EL0](pmu.pmicntr_el0.md).

### Configuration

External register PMICNTSVR_EL1 bits [63:0] are architecturally mapped to AArch64 System register [PMICNTSVR_EL1[63:0]](AArch64-pmicntsvr_el1.md).

This register is present only when FEAT_PMUv3_ICNTR is implemented, FEAT_PMUv3_SS is implemented, and FEAT_PMUv3_EXT is implemented. Otherwise, direct accesses to PMICNTSVR_EL1 are **RES0**.

### Attributes

PMICNTSVR_EL1 is a 64-bit register.

This register is part of the [PMU](pmu.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | ICNT |

#### ICNT, bits [63:0]

Sampled Instruction Count. The value of [PMICNTR_EL0](pmu.pmicntr_el0.md) at the last successful Capture event.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x700` from PMU

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMSSAccess(addrdesc), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
