# PMOVS — Performance Monitors Overflow Flag Status register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/pmu.pmovs.html)

The unsigned overflow flags for the Cycle Count Register, [PMCCNTR_EL0](pmu.pmccntr_el0.md), and each of the implemented event counters [PMEVCNTR\<n\>](AArch32-pmevcntrn.md).

### Configuration

External register PMOVS bits [63:0] are architecturally mapped to AArch64 System register [PMOVSSET_EL0[63:0]](AArch64-pmovsset_el0.md).

External register PMOVS bits [63:0] are architecturally mapped to AArch64 System register [PMOVSCLR_EL0[63:0]](AArch64-pmovsclr_el0.md).

External register PMOVS bits [31:0] are architecturally mapped to AArch32 System register [PMOVSR[31:0]](AArch32-pmovsr.md).

External register PMOVS bits [31:0] are architecturally mapped to AArch32 System register [PMOVSSET[31:0]](AArch32-pmovsset.md).

This register is present only when FEAT_PMUv3_EXT64 is implemented and FEAT_PMUv3 is implemented. Otherwise, direct accesses to PMOVS are **RES0**.

### Attributes

PMOVS is a 64-bit register.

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

[PMICNTR_EL0](pmu.pmicntr_el0.md) unsigned overflow flag.

| F0 | Meaning |
| --- | --- |
| 0b0 | [PMICNTR_EL0](pmu.pmicntr_el0.md) has not overflowed. |
| 0b1 | [PMICNTR_EL0](pmu.pmicntr_el0.md) has overflowed. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

#### Otherwise

Reserved, **RES0**.

#### C, bit [31]

Cycle counter unsigned overflow flag.

| C | Meaning |
| --- | --- |
| 0b0 | The cycle counter has not overflowed since this bit was last cleared to 0. |
| 0b1 | The cycle counter has overflowed since this bit was last cleared to 0. |

[PMCR_EL0](pmu.pmcr_el0.md).LC controls whether an overflow is detected from unsigned overflow of [PMCCNTR_EL0](pmu.pmccntr_el0.md)[31:0] or unsigned overflow of [PMCCNTR_EL0](pmu.pmccntr_el0.md)[63:0].

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### P<m>, bit [m], for m = 30 to 0

Event counter unsigned overflow bit for [PMEVCNTR\<m\>_EL0](pmu.pmevcntrn_el0.md).

| P\<m\> | Meaning |
| --- | --- |
| 0b0 | [PMEVCNTR\<m\>_EL0](pmu.pmevcntrn_el0.md) has not overflowed since this bit was last cleared to 0. |
| 0b1 | [PMEVCNTR\<m\>_EL0](pmu.pmevcntrn_el0.md) has overflowed since this bit was last cleared to 0. |

If FEAT_PMUv3p5 is implemented, [MDCR_EL2](AArch64-mdcr_el2.md).HLP and [PMCR_EL0](pmu.pmcr_el0.md).LP control whether an overflow is detected from unsigned overflow of [PMEVCNTR\<m\>_EL0](pmu.pmevcntrn_el0.md)[31:0] or unsigned overflow of [PMEVCNTR\<m\>_EL0](pmu.pmevcntrn_el0.md)[63:0].

When FEAT_PMUv3_EXTPMN is implemented, [MDCR_EL2](AArch64-mdcr_el2.md).HLP and [PMCR_EL0](pmu.pmcr_el0.md).LP are applicable only for event counters in the second and first range. For more information about event counter ranges, see [MDCR_EL2](AArch64-mdcr_el2.md).HPMN.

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

Accessible at offset `0xC90` from PMU

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == '0') and OSLockStatus(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RW**.
