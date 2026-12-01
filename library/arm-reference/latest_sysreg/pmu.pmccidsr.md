# PMCCIDSR — CONTEXTIDR_ELx Sample Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/pmu.pmccidsr.html)

PC Sample-based Profiling Extension register that contains the sampled value of [CONTEXTIDR_EL1](AArch64-contextidr_el1.md) and [CONTEXTIDR_EL2](AArch64-contextidr_el2.md), captured on reading [PMPCSR](pmu.pmpcsr.md).

### Configuration

External register PMCCIDSR bits [31:0] are architecturally mapped to External register [PMVCIDSR[31:0]](pmu.pmvcidsr.md).

This register is present only when FEAT_PMUv3_EXT64 is implemented and FEAT_PCSRv8p2 is implemented.

### Attributes

PMCCIDSR is a 64-bit register.

This register is part of the [PMU](pmu.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | CONTEXTIDR_EL2 |
| `[31:0]` | CONTEXTIDR_EL1 |

#### CONTEXTIDR_EL2, bits [63:32]

Context ID. The value of [CONTEXTIDR_EL2](AArch64-contextidr_el2.md) that is associated with the most recent [PMPCSR](pmu.pmpcsr.md) sample. When the most recent [PMPCSR](pmu.pmpcsr.md) sample is generated:

- If the PE is not executing at EL3, EL2 is using AArch64, and EL2 is enabled in the current Security state, then this field is set to the Context ID sampled from [CONTEXTIDR_EL2](AArch64-contextidr_el2.md).
- Otherwise, this field is set to an **UNKNOWN** value.

Because the value written to this field is an indirect read of [CONTEXTIDR_EL2](AArch64-contextidr_el2.md), it is **CONSTRAINED UNPREDICTABLE** whether this field is set to the original or new value if [PMPCSR](pmu.pmpcsr.md) samples:

- An instruction that writes to [CONTEXTIDR_EL2](AArch64-contextidr_el2.md).
- The next Context synchronization event.
- Any instruction executed between these two instructions.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### CONTEXTIDR_EL1, bits [31:0]

Context ID. The value of CONTEXTIDR that is associated with the most recent [PMPCSR](pmu.pmpcsr.md) sample. When the most recent [PMPCSR](pmu.pmpcsr.md) sample is generated:

- If EL1 is using AArch64, then the Context ID is sampled from [CONTEXTIDR_EL1](AArch64-contextidr_el1.md).
- If EL1 is using AArch32, then the Context ID is sampled from [CONTEXTIDR](AArch32-contextidr.md).
- If EL3 is implemented and is using AArch32, then [CONTEXTIDR](AArch32-contextidr.md) is a banked register and this register samples the current banked copy of [CONTEXTIDR](AArch32-contextidr.md) for the Security state that is associated with the most recent [PMPCSR](pmu.pmpcsr.md) sample.

Because the value written to this register is an indirect read of CONTEXTIDR, it is **CONSTRAINED UNPREDICTABLE** whether this register is set to the original or new value if [PMPCSR](pmu.pmpcsr.md) samples:

- An instruction that writes to CONTEXTIDR.
- The next Context synchronization event.
- Any instruction executed between these two instructions.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

If FEAT_PCSRv8p2 and FEAT_PMUv3_EXT32 are implemented, then the same content is present in the same locations, and can be accessed using PMCID2SR[31:0] and PMCID1SR[31:0].

**IMPLEMENTATION DEFINED** extensions to external debug might make the value of this register **UNKNOWN**, see 'Permitted behavior that might make the PC Sample-based profiling registers UNKNOWN'.

Accesses to this register use the following encodings:

Accessible at offset `0x228` from PMU

- When DoubleLockStatus() or !IsCorePowered(), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == '0') and OSLockStatus(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
