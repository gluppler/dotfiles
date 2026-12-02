# EDCIDSR — External Debug Context ID Sample Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-edcidsr.html)

Contains the sampled value of the Context ID, captured on reading [EDPCSR](ext-edpcsr.md)[31:0].

### Configuration

EDCIDSR is in the Core power domain.

This register is present only when FEAT_PCSRv8 is implemented and FEAT_PCSRv8p2 is not implemented. Otherwise, direct accesses to EDCIDSR are **RES0**.

Implemented only if the **OPTIONAL** PC Sample-based Profiling Extension is implemented in the external debug registers space.

> FEAT_PCSRv8p2 implements the PC Sample-based Profiling Extension in the Performance Monitors registers space.

### Attributes

EDCIDSR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | CONTEXTIDR |

#### CONTEXTIDR, bits [31:0]

Context ID. The value of CONTEXTIDR that is associated with the most recent [EDPCSR](ext-edpcsr.md) sample. When the most recent [EDPCSR](ext-edpcsr.md) sample is generated:

- If EL1 is using AArch64, then the Context ID is sampled from [CONTEXTIDR_EL1](AArch64-contextidr_el1.md).
- If EL1 is using AArch32, then the Context ID is sampled from [CONTEXTIDR](AArch32-contextidr.md).
- If EL3 is implemented and is using AArch32, then [CONTEXTIDR](AArch32-contextidr.md) is a banked register, and EDCIDSR samples the current banked copy of [CONTEXTIDR](AArch32-contextidr.md) for the Security state that is associated with the most recent [EDPCSR](ext-edpcsr.md) sample.

Because the value written to EDCIDSR is an indirect read of CONTEXTIDR, it is **CONSTRAINED UNPREDICTABLE** whether EDCIDSR is set to the original or new value if [EDPCSR](ext-edpcsr.md) samples:

- An instruction that writes to CONTEXTIDR.
- The next Context synchronization event.
- Any instruction executed between these two instructions.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

## Accessing EDCIDSR

**IMPLEMENTATION DEFINED** extensions to external debug might make the value of this register **UNKNOWN**, see 'Permitted behavior that might make the PC Sample-based profiling registers UNKNOWN'.

#### EDCIDSR can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| Debug | `0x0A4` | EDCIDSR |

Accessible as follows:

- When DoubleLockStatus(), or !IsCorePowered(), or OSLockStatus(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
