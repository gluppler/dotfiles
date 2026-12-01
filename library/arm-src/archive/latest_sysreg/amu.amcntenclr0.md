# AMCNTENCLR0 — Activity Monitors Count Enable Clear Register 0

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/amu.amcntenclr0.html)

Disable control bits for the architected activity monitors event counters, [AMEVCNTR0\<n\>](amu.amevcntr0n.md).

### Configuration

External register AMCNTENCLR0 bits [31:0] are architecturally mapped to AArch64 System register [AMCNTENCLR0_EL0[31:0]](AArch64-amcntenclr0_el0.md).

External register AMCNTENCLR0 bits [31:0] are architecturally mapped to AArch64 System register [AMCNTENSET0_EL0[31:0]](AArch64-amcntenset0_el0.md).

External register AMCNTENCLR0 bits [31:0] are architecturally mapped to AArch32 System register [AMCNTENCLR0[31:0]](AArch32-amcntenclr0.md).

External register AMCNTENCLR0 bits [31:0] are architecturally mapped to AArch32 System register [AMCNTENSET0[31:0]](AArch32-amcntenset0.md).

External register AMCNTENCLR0 bits [31:0] are architecturally mapped to External register [AMCNTENSET0[31:0]](amu.amcntenset0.md).

It is **IMPLEMENTATION DEFINED** whether AMCNTENCLR0 is implemented in the Core power domain or in the Debug power domain.

This register is present only when FEAT_AMUv1 is implemented and FEAT_AMU_EXT32 is implemented. Otherwise, direct accesses to AMCNTENCLR0 are **RES0**.

### Attributes

AMCNTENCLR0 is a 32-bit register.

This register is part of the [AMU](amu.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:16]` | RES0 |
| `[15:4]` | RAZ/WI |
| `[3]` | P3 |
| `[2]` | P2 |
| `[1]` | P1 |
| `[0]` | P0 |

#### Bits [31:16]

Reserved, **RES0**.

#### Bits [15:4]

Reserved, RAZ/WI.

This field is reserved for additional architected activity monitor event counters, which Arm might define in a future version of the Activity Monitors architecture.

#### P<n>, bit [n], for n = 3 to 0

Activity monitor event counter disable bit for [AMEVCNTR0\<n\>](amu.amevcntr0n.md).

> [AMCGCR](amu.amcgcr.md).CG0NC identifies the number of architected activity monitor event counters. In an implementation that includes FEAT_AMUv1, the number of architected activity monitor event counters is 4.

Possible values of each bit are:

| P\<n\> | Meaning |
| --- | --- |
| 0b0 | When read, means that [AMEVCNTR0\<n\>](amu.amevcntr0n.md) is disabled. |
| 0b1 | When read, means that [AMEVCNTR0\<n\>](amu.amevcntr0n.md) is enabled. |

The reset behavior of this field is:

- On an AMU reset, this field resets to the expression `0x00000000`.

When n >= 4, access to this field is **RAZ/WI**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0xC20` from AMU

- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Secure, and AMROOTCR().RA IN {'001', '000'}, accesses to this register are **RAZ/WI**.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Realm, and AMROOTCR().RA IN {'010', '000'}, accesses to this register are **RAZ/WI**.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMROOTCR().RA != '011', accesses to this register are **RAZ/WI**.
- When FEAT_RME is not implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMSCR().NSRA == '0', accesses to this register are **RAZ/WI**.
- Otherwise, accesses to this register are **RO**.
