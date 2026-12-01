# AMEVTYPER1<n>, n = 0 - 15 — Activity Monitors Event Type Registers 1

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/amu.amevtyper1n.html)

Provides information on the events that an auxiliary activity monitor event counter [AMEVCNTR1\<n\>](amu.amevcntr1n.md) counts.

### Configuration

External register AMEVTYPER1\<n\> bits [31:0] are architecturally mapped to AArch64 System register [AMEVTYPER1\<n\>_EL0[31:0]](AArch64-amevtyper1n_el0.md) when FEAT_AMU_EXT32 is implemented.

External register AMEVTYPER1\<n\> bits [63:0] are architecturally mapped to AArch64 System register [AMEVTYPER1\<n\>_EL0[63:0]](AArch64-amevtyper1n_el0.md) when FEAT_AMU_EXT64 is implemented.

External register AMEVTYPER1\<n\> bits [31:0] are architecturally mapped to AArch32 System register [AMEVTYPER1\<n\>[31:0]](AArch32-amevtyper1n.md).

It is **IMPLEMENTATION DEFINED** whether AMEVTYPER1\<n\> is implemented in the Core power domain or in the Debug power domain.

This register is present only when FEAT_AMUv1 is implemented and FEAT_AMU_EXT is implemented. Otherwise, direct accesses to AMEVTYPER1\<n\> are **RES0**.

### Attributes

AMEVTYPER1\<n\> is a:

- 64-bit register when FEAT_AMU_EXT64 is implemented
- 32-bit register otherwise

This register is part of the [AMU](amu.md) block.

## Field descriptions

### When FEAT_AMU_EXT64 is implemented:

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:16]` | RES0 |
| `[15:0]` | evtCount |

#### Bits [63:16]

Reserved, **RES0**.

#### evtCount, bits [15:0]

Event to count. The event number of the event that is counted by the auxiliary activity monitor event counter [AMEVCNTR1\<n\>](amu.amevcntr1n.md).

It is **IMPLEMENTATION DEFINED** what values are supported by each counter.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

### Otherwise:

| Bits | Field |
| --- | --- |
| `[31:16]` | RES0 |
| `[15:0]` | evtCount |

#### Bits [31:16]

Reserved, **RES0**.

#### evtCount, bits [15:0]

Event to count. The event number of the event that is counted by the auxiliary activity monitor event counter [AMEVCNTR1\<n\>](amu.amevcntr1n.md).

It is **IMPLEMENTATION DEFINED** what values are supported by each counter.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

If \<n\> is greater than or equal to [AMCGCR](amu.amcgcr.md).CG1NC or FEAT_AMUv1p1 is implemented and auxiliary counter \<n\> is not implemented, then reads of AMEVTYPER1\<n\> are RAZ. Software must treat reserved accesses as **RES0**. See 'Access requirements for reserved and unallocated registers'.

Accesses to this register use the following encodings:

#### When FEAT_AMU_EXT32 is implemented

Accessible at offset `0x480 + (4 * n)` from AMU

- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Secure, and AMROOTCR().RA IN {'001', '000'}, accesses to this register are **RAZ/WI**.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Realm, and AMROOTCR().RA IN {'010', '000'}, accesses to this register are **RAZ/WI**.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMROOTCR().RA != '011', accesses to this register are **RAZ/WI**.
- When FEAT_RME is not implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMSCR().NSRA == '0', accesses to this register are **RAZ/WI**.
- Otherwise, accesses to this register are **RO**.

#### When FEAT_AMU_EXT64 is implemented

Accessible at offset `0x500 + (8 * n)` from AMU

- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Secure, and AMROOTCR().RA IN {'001', '000'}, accesses to this register are **RAZ/WI**.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Realm, and AMROOTCR().RA IN {'010', '000'}, accesses to this register are **RAZ/WI**.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMROOTCR().RA != '011', accesses to this register are **RAZ/WI**.
- When FEAT_RME is not implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMSCR().NSRA == '0', accesses to this register are **RAZ/WI**.
- Otherwise, accesses to this register are **RO**.
