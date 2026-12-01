# AMCR — Activity Monitors Control Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/amu.amcr.html)

Global control register for the activity monitors implementation. AMCR is applicable to both the architected and the auxiliary counter groups.

### Configuration

External register AMCR bits [31:0] are architecturally mapped to AArch64 System register [AMCR_EL0[31:0]](AArch64-amcr_el0.md) when FEAT_AMU_EXT32 is implemented.

External register AMCR bits [63:0] are architecturally mapped to AArch64 System register [AMCR_EL0[63:0]](AArch64-amcr_el0.md) when FEAT_AMU_EXT64 is implemented.

External register AMCR bits [31:0] are architecturally mapped to AArch32 System register [AMCR[31:0]](AArch32-amcr.md).

It is **IMPLEMENTATION DEFINED** whether AMCR is implemented in the Core power domain or in the Debug power domain.

This register is present only when FEAT_AMUv1 is implemented and FEAT_AMU_EXT is implemented. Otherwise, direct accesses to AMCR are **RES0**.

### Attributes

AMCR is a:

- 64-bit register when FEAT_AMU_EXT64 is implemented
- 32-bit register otherwise

This register is part of the [AMU](amu.md) block.

## Field descriptions

### When FEAT_AMU_EXT64 is implemented:

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:18]` | RES0 |
| `[17]` | CG1RZ |
| `[16:11]` | RES0 |
| `[10]` | HDBG |
| `[9:0]` | RES0 |

#### Bits [63:18]

Reserved, **RES0**.

#### CG1RZ, bit [17] when FEAT_AMUv1p1 is implemented

Counter Group 1 Read Zero.

| CG1RZ | Meaning |
| --- | --- |
| 0b0 | System register reads of [AMEVCNTR1\<n\>](AArch32-amevcntr1n.md) return the event count at all implemented and enabled Exception levels. |
| 0b1 | If the current Exception level is the highest implemented Exception level, System register reads of [AMEVCNTR1\<n\>](AArch32-amevcntr1n.md) return the event count. Otherwise, reads of [AMEVCNTR1\<n\>](AArch32-amevcntr1n.md) return a zero value. |

> Reads from the memory-mapped view of AMEVCNTR1\<n\> are unaffected by this field.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [16:11]

Reserved, **RES0**.

#### HDBG, bit [10]

This bit controls whether activity monitor counting is halted when the PE is halted in Debug state.

| HDBG | Meaning |
| --- | --- |
| 0b0 | Activity monitors do not halt counting when the PE is halted in Debug state. |
| 0b1 | Activity monitors halt counting when the PE is halted in Debug state. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [9:0]

Reserved, **RES0**.

### Otherwise:

| Bits | Field |
| --- | --- |
| `[31:18]` | RES0 |
| `[17]` | CG1RZ |
| `[16:11]` | RES0 |
| `[10]` | HDBG |
| `[9:0]` | RES0 |

#### Bits [31:18]

Reserved, **RES0**.

#### CG1RZ, bit [17] when FEAT_AMUv1p1 is implemented

Counter Group 1 Read Zero.

| CG1RZ | Meaning |
| --- | --- |
| 0b0 | System register reads of [AMEVCNTR1\<n\>](AArch32-amevcntr1n.md) return the event count at all implemented and enabled Exception levels. |
| 0b1 | If the current Exception level is the highest implemented Exception level, System register reads of [AMEVCNTR1\<n\>](AArch32-amevcntr1n.md) return the event count. Otherwise, reads of [AMEVCNTR1\<n\>](AArch32-amevcntr1n.md) return a zero value. |

> Reads from the memory-mapped view of AMEVCNTR1\<n\> are unaffected by this field.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [16:11]

Reserved, **RES0**.

#### HDBG, bit [10]

This bit controls whether activity monitor counting is halted when the PE is halted in Debug state.

| HDBG | Meaning |
| --- | --- |
| 0b0 | Activity monitors do not halt counting when the PE is halted in Debug state. |
| 0b1 | Activity monitors halt counting when the PE is halted in Debug state. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [9:0]

Reserved, **RES0**.

## Access Instructions

Accesses to this register use the following encodings:

#### When FEAT_AMU_EXT32 is implemented

Accessible at offset `0xE04` from AMU

- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Secure, and AMROOTCR().RA IN {'001', '000'}, accesses to this register are **RAZ/WI**.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Realm, and AMROOTCR().RA IN {'010', '000'}, accesses to this register are **RAZ/WI**.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMROOTCR().RA != '011', accesses to this register are **RAZ/WI**.
- When FEAT_RME is not implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMSCR().NSRA == '0', accesses to this register are **RAZ/WI**.
- Otherwise, accesses to this register are **RO**.

#### When FEAT_AMU_EXT64 is implemented

Accessible at offset `0xE10` from AMU

- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Secure, and AMROOTCR().RA IN {'001', '000'}, accesses to this register are **RAZ/WI**.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Realm, and AMROOTCR().RA IN {'010', '000'}, accesses to this register are **RAZ/WI**.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMROOTCR().RA != '011', accesses to this register are **RAZ/WI**.
- When FEAT_RME is not implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMSCR().NSRA == '0', accesses to this register are **RAZ/WI**.
- Otherwise, accesses to this register are **RO**.
