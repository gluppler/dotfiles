# AMCGCR — Activity Monitors Counter Group Configuration Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/amu.amcgcr.html)

Provides information on the number of activity monitor event counters implemented within each counter group.

### Configuration

External register AMCGCR bits [31:0] are architecturally mapped to AArch64 System register [AMCGCR_EL0[31:0]](AArch64-amcgcr_el0.md) when FEAT_AMU_EXT32 is implemented.

External register AMCGCR bits [63:0] are architecturally mapped to AArch64 System register [AMCGCR_EL0[63:0]](AArch64-amcgcr_el0.md) when FEAT_AMU_EXT64 is implemented.

External register AMCGCR bits [31:0] are architecturally mapped to AArch32 System register [AMCGCR[31:0]](AArch32-amcgcr.md).

It is **IMPLEMENTATION DEFINED** whether AMCGCR is implemented in the Core power domain or in the Debug power domain.

This register is present only when FEAT_AMUv1 is implemented and FEAT_AMU_EXT is implemented. Otherwise, direct accesses to AMCGCR are **RES0**.

### Attributes

AMCGCR is a:

- 64-bit register when FEAT_AMU_EXT64 is implemented
- 32-bit register otherwise

This register is part of the [AMU](amu.md) block.

## Field descriptions

### When FEAT_AMU_EXT64 is implemented:

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:16]` | RES0 |
| `[15:8]` | CG1NC |
| `[7:0]` | CG0NC |

#### Bits [63:16]

Reserved, **RES0**.

#### CG1NC, bits [15:8]

Counter Group 1 Number of Counters. Highest index of the implemented counters in the auxiliary counter group, plus one. Zero indicates that there are no counters in the auxiliary counter group.

In an implementation that includes FEAT_AMUv1, the permitted range of values is 0 to 16.

If FEAT_AMUv1p1 is implemented, then [AMCG1IDR_EL0](AArch64-amcg1idr_el0.md) further defines which auxiliary counters are implemented, and the counters in the auxiliary counter group might be implemented non-contiguously.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### CG0NC, bits [7:0]

Counter Group 0 Number of Counters. The number of counters in the architected counter group.

Reads as `0x04`.

Access to this field is **RO**.

### Otherwise:

| Bits | Field |
| --- | --- |
| `[31:16]` | RES0 |
| `[15:8]` | CG1NC |
| `[7:0]` | CG0NC |

#### Bits [31:16]

Reserved, **RES0**.

#### CG1NC, bits [15:8]

Counter Group 1 Number of Counters. Highest index of the implemented counters in the auxiliary counter group, plus one. Zero indicates that there are no counters in the auxiliary counter group.

In an implementation that includes FEAT_AMUv1, the permitted range of values is 0 to 16.

If FEAT_AMUv1p1 is implemented, then [AMCG1IDR_EL0](AArch64-amcg1idr_el0.md) further defines which auxiliary counters are implemented, and the counters in the auxiliary counter group might be implemented non-contiguously.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### CG0NC, bits [7:0]

Counter Group 0 Number of Counters. The number of counters in the architected counter group.

Reads as `0x04`.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings:

#### When FEAT_AMU_EXT64 is implemented

Accessible at offset `0xCE0` from AMU

- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Secure, and AMROOTCR().RA IN {'001', '000'}, accesses to this register are **RAZ/WI**.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Realm, and AMROOTCR().RA IN {'010', '000'}, accesses to this register are **RAZ/WI**.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMROOTCR().RA != '011', accesses to this register are **RAZ/WI**.
- When FEAT_RME is not implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMSCR().NSRA == '0', accesses to this register are **RAZ/WI**.
- Otherwise, accesses to this register are **RO**.

#### When FEAT_AMU_EXT32 is implemented

Accessible at offset `0xCE0` from AMU

- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Secure, and AMROOTCR().RA IN {'001', '000'}, accesses to this register are **RAZ/WI**.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Realm, and AMROOTCR().RA IN {'010', '000'}, accesses to this register are **RAZ/WI**.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMROOTCR().RA != '011', accesses to this register are **RAZ/WI**.
- When FEAT_RME is not implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMSCR().NSRA == '0', accesses to this register are **RAZ/WI**.
- Otherwise, accesses to this register are **RO**.
