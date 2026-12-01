# PMINTEN — Performance Monitors Interrupt Enable register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/pmu.pminten.html)

Enables the generation of interrupt requests on overflows from the Cycle Count Register, [PMCCNTR_EL0](pmu.pmccntr_el0.md), and the event counters [PMEVCNTR\<n\>_EL0](pmu.pmevcntrn_el0.md).

### Configuration

External register PMINTEN bits [63:0] are architecturally mapped to AArch64 System register [PMINTENSET_EL1[63:0]](AArch64-pmintenset_el1.md).

External register PMINTEN bits [63:0] are architecturally mapped to AArch64 System register [PMINTENCLR_EL1[63:0]](AArch64-pmintenclr_el1.md).

External register PMINTEN bits [31:0] are architecturally mapped to AArch32 System register [PMINTENCLR[31:0]](AArch32-pmintenclr.md).

External register PMINTEN bits [31:0] are architecturally mapped to AArch32 System register [PMINTENSET[31:0]](AArch32-pmintenset.md).

This register is present only when FEAT_PMUv3_EXT64 is implemented and FEAT_PMUv3 is implemented. Otherwise, direct accesses to PMINTEN are **RES0**.

### Attributes

PMINTEN is a 64-bit register.

This register is part of the [PMU](pmu.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:33]` | RES0 |
| `[32]` | F0 |
| `[31]` | C |
| `[30]` | P30 |
| `[29]` | P29 |
| `[28]` | P28 |
| `[27]` | P27 |
| `[26]` | P26 |
| `[25]` | P25 |
| `[24]` | P24 |
| `[23]` | P23 |
| `[22]` | P22 |
| `[21]` | P21 |
| `[20]` | P20 |
| `[19]` | P19 |
| `[18]` | P18 |
| `[17]` | P17 |
| `[16]` | P16 |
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

#### Bits [63:33]

Reserved, **RES0**.

#### F0, bit [32] when FEAT_PMUv3_ICNTR is implemented

Interrupt request on unsigned overflow of [PMICNTR_EL0](pmu.pmicntr_el0.md) enable.

| F0 | Meaning |
| --- | --- |
| 0b0 | Interrupt request on unsigned overflow of [PMICNTR_EL0](pmu.pmicntr_el0.md) disabled. |
| 0b1 | Interrupt request on unsigned overflow of [PMICNTR_EL0](pmu.pmicntr_el0.md) enabled. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### C, bit [31]

[PMCCNTR_EL0](pmu.pmccntr_el0.md) unsigned overflow interrupt request enable bit. Possible values are:

| C | Meaning |
| --- | --- |
| 0b0 | The cycle counter overflow interrupt request is disabled. |
| 0b1 | The cycle counter overflow interrupt request is enabled. |

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### P<m>, bit [m], for m = 30 to 0

Event counter unsigned overflow interrupt request enable bit for [PMEVCNTR\<m\>_EL0](pmu.pmevcntrn_el0.md).

| P\<m\> | Meaning |
| --- | --- |
| 0b0 | The [PMEVCNTR\<m\>_EL0](pmu.pmevcntrn_el0.md) event counter interrupt request is disabled. |
| 0b1 | The [PMEVCNTR\<m\>_EL0](pmu.pmevcntrn_el0.md) event counter interrupt request is enabled. |

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- When m >= NUM_PMU_COUNTERS, access to this field is **RAZ/WI**.
- Access to this field is **RAZ/WI** if all the following are true:
  - FEAT_PMUv3_EXTPMN is implemented.
  - m >= UInt(EffectiveEPMN()).
  - !IsMostSecureAccess(addrdesc).
- Otherwise, access to this field is **RW**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0xC50` from PMU

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == '0') and OSLockStatus(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RW**.
