# PMVCIDSR — CONTEXTIDR_EL1 and VMID Sample Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/pmu.pmvcidsr.html)

PC Sample-based Profiling Extension register that contains the sampled CONTEXTIDR_EL1 and VMID values that are captured on reading [PMPCSR](pmu.pmpcsr.md).

### Configuration

External register PMVCIDSR bits [31:0] are architecturally mapped to External register [PMCCIDSR[31:0]](pmu.pmccidsr.md).

This register is present only when FEAT_PMUv3_EXT64 is implemented and FEAT_PCSRv8p2 is implemented.

### Attributes

PMVCIDSR is a 64-bit register.

This register is part of the [PMU](pmu.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:48]` | RES0 |
| `[47:40]` | VMID[15:8] |
| `[39:32]` | VMID |
| `[31:0]` | CONTEXTIDR_EL1 |

#### Bits [63:48]

Reserved, **RES0**.

#### VMID[15:8], bits [47:40] when FEAT_VMID16 is implemented

Extension to VMID[7:0]. For more information, see VMID[7:0].

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### VMID, bits [39:32]

VMID sample. The VMID associated with the most recent [PMPCSR](pmu.pmpcsr.md) sample. When the most recent [PMPCSR](pmu.pmpcsr.md) sample was generated:

- This field is set to an **UNKNOWN** value if any of the following apply:
  - EL2 is disabled in the current Security state.
  - The PE is executing at EL2.
  - The PE is executing at EL0, and the Effective value of [HCR_EL2](AArch64-hcr_el2.md).{E2H, TGE} is {1, 1}.
- Otherwise:
  - If EL2 is using AArch64 and either FEAT_VMID16 is not implemented or [VTCR_EL2](AArch64-vtcr_el2.md).VS is 1, this field is set to [VTTBR_EL2](AArch64-vttbr_el2.md).VMID.
  - If EL2 is using AArch64, FEAT_VMID16 is implemented, and [VTCR_EL2](AArch64-vtcr_el2.md).VS is 0, PMVIDSR.VMID[7:0] is set to [VTTBR_EL2](AArch64-vttbr_el2.md).VMID[7:0] and PMVIDSR.VMID[15:8] is **RES0**.
  - If EL2 is using AArch32, this field is set to [VTTBR](AArch32-vttbr.md).VMID.

Because the value written to PMVIDSR is an indirect read of the VMID value, it is **CONSTRAINED UNPREDICTABLE** whether PMVIDSR is set to the original or new value if [PMPCSR](pmu.pmpcsr.md) samples:

- An instruction that writes to the VMID value.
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

If FEAT_PCSRv8p2 and FEAT_PMUv3_EXT32 are implemented, then the same content is present in the same locations, and can be accessed using PMVIDSR[31:0] and PMCID1SR[31:0].

**IMPLEMENTATION DEFINED** extensions to external debug might make the value of this register **UNKNOWN**, see 'Permitted behavior that might make the PC Sample-based profiling registers UNKNOWN'.

Accesses to this register use the following encodings:

Accessible at offset `0x208` from PMU

- When DoubleLockStatus() or !IsCorePowered(), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == '0') and OSLockStatus(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
