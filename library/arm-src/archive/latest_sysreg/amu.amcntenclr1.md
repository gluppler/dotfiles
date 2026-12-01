# AMCNTENCLR1 — Activity Monitors Count Enable Clear Register 1

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/amu.amcntenclr1.html)

Disable control bits for the auxiliary activity monitors event counters, [AMEVCNTR1\<n\>](amu.amevcntr1n.md).

### Configuration

External register AMCNTENCLR1 bits [31:0] are architecturally mapped to AArch64 System register [AMCNTENCLR1_EL0[31:0]](AArch64-amcntenclr1_el0.md).

External register AMCNTENCLR1 bits [31:0] are architecturally mapped to AArch64 System register [AMCNTENSET1_EL0[31:0]](AArch64-amcntenset1_el0.md).

External register AMCNTENCLR1 bits [31:0] are architecturally mapped to AArch32 System register [AMCNTENCLR1[31:0]](AArch32-amcntenclr1.md).

External register AMCNTENCLR1 bits [31:0] are architecturally mapped to AArch32 System register [AMCNTENSET1[31:0]](AArch32-amcntenset1.md).

External register AMCNTENCLR1 bits [31:0] are architecturally mapped to External register [AMCNTENSET1[31:0]](amu.amcntenset1.md).

It is **IMPLEMENTATION DEFINED** whether AMCNTENCLR1 is implemented in the Core power domain or in the Debug power domain.

This register is present only when FEAT_AMUv1 is implemented and FEAT_AMU_EXT is implemented. Otherwise, direct accesses to AMCNTENCLR1 are **RES0**.

### Attributes

AMCNTENCLR1 is a 32-bit register.

This register is part of the [AMU](amu.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:16]` | RES0 |
| `[15]` | P15 |
| `[14]` | P14 |
| `[13]` | P13 |
| `[12]` | P12 |
| `[11]` | P11 |
| `[10]` | P10 |
| `[9]` | P9 |
| `[8]` | P8 |
| `[7]` | P7 |
| `[6]` | P6 |
| `[5]` | P5 |
| `[4]` | P4 |
| `[3]` | P3 |
| `[2]` | P2 |
| `[1]` | P1 |
| `[0]` | P0 |

#### Bits [31:16]

Reserved, **RES0**.

#### P<n>, bit [n], for n = 15 to 0

Activity monitor event counter disable bit for [AMEVCNTR1\<n\>](amu.amevcntr1n.md).

Possible values of each bit are:

| P\<n\> | Meaning |
| --- | --- |
| 0b0 | When read, means that [AMEVCNTR1\<n\>](amu.amevcntr1n.md) is disabled. |
| 0b1 | When read, means that [AMEVCNTR1\<n\>](amu.amevcntr1n.md) is enabled. |

The reset behavior of this field is:

- On an AMU reset, this field resets to the expression `0x00000000`.

Accessing this field has the following behavior:

- When n >= UInt(AMU.AMCGCR.CG1NC), access to this field is **RAZ/WI**.
- When auxiliary activity monitor event counter \<n\> is not implemented, access to this field is **RAZ/WI**.

## Access Instructions

If there are no auxiliary monitor event counters implemented, reads of AMCNTENCLR1 are RAZ. Software must treat reserved accesses as **RES0**. See 'Access requirements for reserved and unallocated registers'.

> There are no implemented auxiliary activity monitor event counters when [AMCFGR](amu.amcfgr.md).NCG == `0b0000`.

Accesses to this register use the following encodings:

#### When FEAT_AMU_EXT32 is implemented

Accessible at offset `0xC24` from AMU

- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Secure, and AMROOTCR().RA IN {'001', '000'}, accesses to this register are **RAZ/WI**.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Realm, and AMROOTCR().RA IN {'010', '000'}, accesses to this register are **RAZ/WI**.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMROOTCR().RA != '011', accesses to this register are **RAZ/WI**.
- When FEAT_RME is not implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMSCR().NSRA == '0', accesses to this register are **RAZ/WI**.
- Otherwise, accesses to this register are **RO**.
