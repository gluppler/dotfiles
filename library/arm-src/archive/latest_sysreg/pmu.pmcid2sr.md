# PMCID2SR — CONTEXTIDR_EL2 Sample Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/pmu.pmcid2sr.html)

PC Sample-based Profiling Extension register that contains the sampled value of [CONTEXTIDR_EL2](AArch64-contextidr_el2.md), captured on reading [PMPCSR](pmu.pmpcsr.md)[31:0].

### Configuration

This register is present only when FEAT_PMUv3_EXT32 is implemented and FEAT_PCSRv8p2 is implemented.

PMCIDR2SR is in the Core power domain.

### Attributes

PMCID2SR is a 32-bit register.

This register is part of the [PMU](pmu.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | CONTEXTIDR_EL2 |

#### CONTEXTIDR_EL2, bits [31:0]

Context ID. The value of [CONTEXTIDR_EL2](AArch64-contextidr_el2.md) that is associated with the most recent [PMPCSR](pmu.pmpcsr.md) sample. When the most recent [PMPCSR](pmu.pmpcsr.md) sample is generated:

- If the PE is not executing at EL3, EL2 is using AArch64, and EL2 is enabled in the current Security state, then this field is set to the Context ID sampled from [CONTEXTIDR_EL2](AArch64-contextidr_el2.md).
- Otherwise, this field is set to an **UNKNOWN** value.

Because the value written to this field is an indirect read of [CONTEXTIDR_EL2](AArch64-contextidr_el2.md), it is **CONSTRAINED UNPREDICTABLE** whether this field is set to the original or new value if [PMPCSR](pmu.pmpcsr.md) samples:

- An instruction that writes to [CONTEXTIDR_EL2](AArch64-contextidr_el2.md).
- The next Context synchronization event.
- Any instruction executed between these two instructions.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

If FEAT_PMUv3_EXT64 is implemented, then the same content is present in the same location, and can be accessed using PMCCIDSR[63:32].

**IMPLEMENTATION DEFINED** extensions to external debug might make the value of this register **UNKNOWN**, see 'Permitted behavior that might make the PC Sample-based profiling registers UNKNOWN'.

Accesses to this register use the following encodings:

Accessible at offset `0x22C` from PMU

- When DoubleLockStatus() or !IsCorePowered(), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == '0') and OSLockStatus(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
