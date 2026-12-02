# AMEVTYPER0<n>, n = 0 - 3 — Activity Monitors Event Type Registers 0

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/amu.amevtyper0n.html)

Provides information on the events that an architected activity monitor event counter [AMEVCNTR0\<n\>](amu.amevcntr0n.md) counts.

### Configuration

External register AMEVTYPER0\<n\> bits [31:0] are architecturally mapped to AArch64 System register [AMEVTYPER0\<n\>_EL0[31:0]](AArch64-amevtyper0n_el0.md) when FEAT_AMU_EXT32 is implemented.

External register AMEVTYPER0\<n\> bits [63:0] are architecturally mapped to AArch64 System register [AMEVTYPER0\<n\>_EL0[63:0]](AArch64-amevtyper0n_el0.md) when FEAT_AMU_EXT64 is implemented.

External register AMEVTYPER0\<n\> bits [31:0] are architecturally mapped to AArch32 System register [AMEVTYPER0\<n\>[31:0]](AArch32-amevtyper0n.md).

It is **IMPLEMENTATION DEFINED** whether AMEVTYPER0\<n\> is implemented in the Core power domain or in the Debug power domain.

This register is present only when FEAT_AMUv1 is implemented and FEAT_AMU_EXT is implemented. Otherwise, direct accesses to AMEVTYPER0\<n\> are **RES0**.

### Attributes

AMEVTYPER0\<n\> is a:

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

Event to count. The event number of the event that is counted by the architected activity monitor event counter [AMEVCNTR0\<n\>](amu.amevcntr0n.md). The value of this field is architecturally mandated for each architected counter.

The following table shows the mapping between required event numbers and the corresponding counters:

| evtCount | Meaning | Applies when |
| --- | --- | --- |
| 0x0011 | Processor frequency cycles. | When n == 0 |
| 0x4004 | Constant frequency cycles. | When n == 1 |
| 0x0008 | Instructions retired. | When n == 2 |
| 0x4005 | Memory stall cycles. | When n == 3 |

Access to this field is **RO**.

### Otherwise:

| Bits | Field |
| --- | --- |
| `[31:16]` | RES0 |
| `[15:0]` | evtCount |

#### Bits [31:16]

Reserved, **RES0**.

#### evtCount, bits [15:0]

Event to count. The event number of the event that is counted by the architected activity monitor event counter [AMEVCNTR0\<n\>](amu.amevcntr0n.md). The value of this field is architecturally mandated for each architected counter.

The following table shows the mapping between required event numbers and the corresponding counters:

| evtCount | Meaning | Applies when |
| --- | --- | --- |
| 0x0011 | Processor frequency cycles. | When n == 0 |
| 0x4004 | Constant frequency cycles. | When n == 1 |
| 0x0008 | Instructions retired. | When n == 2 |
| 0x4005 | Memory stall cycles. | When n == 3 |

Access to this field is **RO**.

## Access Instructions

If \<n\> is greater than or equal to the number of architected activity monitor event counters, reads of AMEVTYPER0\<n\> are RAZ. Software must treat reserved accesses as **RES0**. See 'Access requirements for reserved and unallocated registers'.

> [AMCGCR](amu.amcgcr.md).CG0NC identifies the number of architected activity monitor event counters.

Accesses to this register use the following encodings:

#### When FEAT_AMU_EXT64 is implemented

Accessible at offset `0x400 + (8 * n)` from AMU

- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Secure, and AMROOTCR().RA IN {'001', '000'}, accesses to this register are **RAZ/WI**.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Realm, and AMROOTCR().RA IN {'010', '000'}, accesses to this register are **RAZ/WI**.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMROOTCR().RA != '011', accesses to this register are **RAZ/WI**.
- When FEAT_RME is not implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMSCR().NSRA == '0', accesses to this register are **RAZ/WI**.
- Otherwise, accesses to this register are **RO**.

#### When FEAT_AMU_EXT32 is implemented

Accessible at offset `0x400 + (4 * n)` from AMU

- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Secure, and AMROOTCR().RA IN {'001', '000'}, accesses to this register are **RAZ/WI**.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Realm, and AMROOTCR().RA IN {'010', '000'}, accesses to this register are **RAZ/WI**.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMROOTCR().RA != '011', accesses to this register are **RAZ/WI**.
- When FEAT_RME is not implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMSCR().NSRA == '0', accesses to this register are **RAZ/WI**.
- Otherwise, accesses to this register are **RO**.
