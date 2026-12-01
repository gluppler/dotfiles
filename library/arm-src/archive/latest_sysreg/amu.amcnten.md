# AMCNTEN — Activity Monitors Count Set and Clear Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/amu.amcnten.html)

Control bits for the architected and auxiliary activity monitors event counters, AMEVCNTR0\<n\>. and AMEVCNTR1\<n\>.

### Configuration

It is **IMPLEMENTATION DEFINED** whether AMCNTEN is implemented in the Core power domain or in the Debug power domain.

This register is present only when FEAT_AMUv1 is implemented and FEAT_AMU_EXT64 is implemented. Otherwise, direct accesses to AMCNTEN are **RES0**.

### Attributes

AMCNTEN is a 64-bit register.

This register is part of the [AMU](amu.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:48]` | RES0 |
| `[47]` | P115 |
| `[46]` | P114 |
| `[45]` | P113 |
| `[44]` | P112 |
| `[43]` | P111 |
| `[42]` | P110 |
| `[41]` | P19 |
| `[40]` | P18 |
| `[39]` | P17 |
| `[38]` | P16 |
| `[37]` | P15 |
| `[36]` | P14 |
| `[35]` | P13 |
| `[34]` | P12 |
| `[33]` | P11 |
| `[32]` | P10 |
| `[31:16]` | RES0 |
| `[15:4]` | RAZ/WI |
| `[3]` | P03 |
| `[2]` | P02 |
| `[1]` | P01 |
| `[0]` | P00 |

#### Bits [63:48]

Reserved, **RES0**.

#### P1<n>, bit [n+32], for n = 15 to 0

Activity monitor event counter control bit for [AMEVCNTR1\<n\>](amu.amevcntr1n.md).

Possible values of each bit are:

| P1\<n\> | Meaning |
| --- | --- |
| 0b0 | When read, means that [AMEVCNTR1\<n\>](amu.amevcntr1n.md) is disabled. |
| 0b1 | When read, means that [AMEVCNTR1\<n\>](amu.amevcntr1n.md) is enabled. |

The reset behavior of this field is:

- On an AMU reset, this field resets to the expression `0x00000000`.

When n >= UInt(AMU.AMCGCR.CG1NC), access to this field is **RAZ/WI**.

#### Bits [31:16]

Reserved, **RES0**.

#### Bits [15:4]

Reserved, RAZ/WI.

This field is reserved for additional architected activity monitor event counters, which Arm might define in a future version of the Activity Monitors architecture.

#### P0<n>, bit [n], for n = 3 to 0

Activity monitor event counter control bit for [AMEVCNTR0\<n\>](amu.amevcntr0n.md).

> [AMCGCR](amu.amcgcr.md).CG0NC identifies the number of architected activity monitor event counters. In an implementation that includes FEAT_AMUv1, the number of architected activity monitor event counters is 4.

Possible values of each bit are:

| P0\<n\> | Meaning |
| --- | --- |
| 0b0 | When read, means that [AMEVCNTR0\<n\>](amu.amevcntr0n.md) is disabled. |
| 0b1 | When read, means that [AMEVCNTR0\<n\>](amu.amevcntr0n.md) is enabled. |

The reset behavior of this field is:

- On an AMU reset, this field resets to the expression `0x00000000`.

When n >= 4, access to this field is **RAZ/WI**.

## Access Instructions

If there are no auxiliary monitor event counters implemented, reads of AMCNTEN[63:32] are RAZ. Software must treat reserved accesses as **RES0**. See 'Access requirements for reserved and unallocated registers'.

> There are no implemented auxiliary activity monitor event counters when [AMCFGR](amu.amcfgr.md).NCG == `0b0000`.

Accesses to this register use the following encodings:

Accessible at offset `0xC10` from AMU

- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Secure, and AMROOTCR().RA IN {'001', '000'}, accesses to this register are **RAZ/WI**.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Realm, and AMROOTCR().RA IN {'010', '000'}, accesses to this register are **RAZ/WI**.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMROOTCR().RA != '011', accesses to this register are **RAZ/WI**.
- When FEAT_RME is not implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMSCR().NSRA == '0', accesses to this register are **RAZ/WI**.
- Otherwise, accesses to this register are **RO**.
