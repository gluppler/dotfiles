# PMVIDSR — VMID Sample Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/pmu.pmvidsr.html)

PC Sample-based Profiling Extension register that contains the sampled VMID value that is captured on reading [PMPCSR](pmu.pmpcsr.md)[31:0].

### Configuration

This register is present only when FEAT_PMUv3_EXT32 is implemented, FEAT_PCSRv8p2 is implemented, and EL2 is implemented.

PMVIDSR is in the Core power domain.

### Attributes

PMVIDSR is a 32-bit register.

This register is part of the [PMU](pmu.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:16]` | RES0 |
| `[15:8]` | VMID[15:8] |
| `[7:0]` | VMID |

#### Bits [31:16]

Reserved, **RES0**.

#### VMID[15:8], bits [15:8] when FEAT_VMID16 is implemented

Extension to VMID[7:0]. For more information, see VMID[7:0].

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### VMID, bits [7:0]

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

## Access Instructions

If FEAT_PMUv3_EXT64 is implemented, then the same content is present in the same location, and can be accessed using PMVCIDSR[63:32].

**IMPLEMENTATION DEFINED** extensions to external debug might make the value of this register **UNKNOWN**, see 'Permitted behavior that might make the PC Sample-based profiling registers UNKNOWN'.

Accesses to this register use the following encodings:

Accessible at offset `0x20C` from PMU

- When DoubleLockStatus() or !IsCorePowered(), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == '0') and OSLockStatus(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
