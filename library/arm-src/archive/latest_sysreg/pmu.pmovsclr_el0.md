# PMOVSCLR_EL0 — Performance Monitors Overflow Flag Status Clear register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/pmu.pmovsclr_el0.html)

Allows software to clear the unsigned overflow flags for the following counters to 0:

- The cycle counter [PMCCNTR_EL0](pmu.pmccntr_el0.md).
- The event counters [PMEVCNTR\<n\>_EL0](pmu.pmevcntrn_el0.md).
- When FEAT_PMUv3_ICNTR is implemented, the instruction counter [PMICNTR_EL0](pmu.pmicntr_el0.md).

Reading from this register shows the current unsigned overflow flag values.

### Configuration

External register PMOVSCLR_EL0 bits [31:0] are architecturally mapped to AArch64 System register [PMOVSSET_EL0[31:0]](AArch64-pmovsset_el0.md) when FEAT_PMUv3_EXT32 is implemented and FEAT_PMUv3p9 is not implemented.

External register PMOVSCLR_EL0 bits [31:0] are architecturally mapped to AArch64 System register [PMOVSCLR_EL0[31:0]](AArch64-pmovsclr_el0.md) when FEAT_PMUv3_EXT32 is implemented and FEAT_PMUv3p9 is not implemented.

External register PMOVSCLR_EL0 bits [63:32] are architecturally mapped to AArch64 System register [PMOVSSET_EL0[63:32]](AArch64-pmovsset_el0.md) when FEAT_PMUv3_EXT64 is implemented or FEAT_PMUv3p9 is implemented.

External register PMOVSCLR_EL0 bits [63:32] are architecturally mapped to AArch64 System register [PMOVSCLR_EL0[63:32]](AArch64-pmovsclr_el0.md) when FEAT_PMUv3_EXT64 is implemented or FEAT_PMUv3p9 is implemented.

External register PMOVSCLR_EL0 bits [31:0] are architecturally mapped to AArch32 System register [PMOVSR[31:0]](AArch32-pmovsr.md).

External register PMOVSCLR_EL0 bits [31:0] are architecturally mapped to AArch32 System register [PMOVSSET[31:0]](AArch32-pmovsset.md).

This register is present only when FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented. Otherwise, direct accesses to PMOVSCLR_EL0 are **RES0**.

PMOVSCLR_EL0 is in the Core power domain.

### Attributes

PMOVSCLR_EL0 is a:

- 64-bit register when FEAT_PMUv3_EXT64 is implemented, or FEAT_PMUv3p9 is implemented, or FEAT_PMUv3_ICNTR is implemented
- 32-bit register otherwise

This register is part of the [PMU](pmu.md) block.

## Field descriptions

### When FEAT_PMUv3_EXT64 is implemented, or FEAT_PMUv3p9 is implemented, or FEAT_PMUv3_ICNTR is implemented:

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

Unsigned overflow flag for [PMICNTR_EL0](pmu.pmicntr_el0.md) clear. On writes, allows software to clear the unsigned overflow flag for [PMICNTR_EL0](pmu.pmicntr_el0.md) to 0. On reads, returns the unsigned overflow flag for [PMICNTR_EL0](pmu.pmicntr_el0.md).

| F0 | Meaning |
| --- | --- |
| 0b0 | [PMICNTR_EL0](pmu.pmicntr_el0.md) has not overflowed. |
| 0b1 | [PMICNTR_EL0](pmu.pmicntr_el0.md) has overflowed. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- When SoftwareLockStatus(addrdesc), access to this field is **RO**.
- Otherwise, access to this field is **W1C**.

#### Otherwise

Reserved, **RES0**.

#### C, bit [31]

Unsigned overflow flag for [PMCCNTR_EL0](pmu.pmccntr_el0.md) clear. On writes, allows software to clear the unsigned overflow flag for [PMCCNTR_EL0](pmu.pmccntr_el0.md) to 0. On reads, returns the unsigned overflow flag for [PMCCNTR_EL0](pmu.pmccntr_el0.md) overflow status.

| C | Meaning |
| --- | --- |
| 0b0 | [PMCCNTR_EL0](pmu.pmccntr_el0.md) has not overflowed. |
| 0b1 | [PMCCNTR_EL0](pmu.pmccntr_el0.md) has overflowed. |

[PMCR_EL0](pmu.pmcr_el0.md).LC controls whether an overflow is detected from unsigned overflow of [PMCCNTR_EL0](pmu.pmccntr_el0.md)[31:0] or unsigned overflow of [PMCCNTR_EL0](pmu.pmccntr_el0.md)[63:0].

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- When SoftwareLockStatus(addrdesc), access to this field is **RO**.
- Otherwise, access to this field is **W1C**.

#### P<m>, bit [m], for m = 30 to 0

Unsigned overflow flag for [PMEVCNTR\<m\>_EL0](pmu.pmevcntrn_el0.md) clear. On writes, allows software to clear the unsigned overflow flag for [PMEVCNTR\<m\>_EL0](pmu.pmevcntrn_el0.md) to 0. On reads, returns the unsigned overflow flag for [PMEVCNTR\<m\>_EL0](pmu.pmevcntrn_el0.md) overflow status.

| P\<m\> | Meaning |
| --- | --- |
| 0b0 | [PMEVCNTR\<m\>_EL0](pmu.pmevcntrn_el0.md) has not overflowed. |
| 0b1 | [PMEVCNTR\<m\>_EL0](pmu.pmevcntrn_el0.md) has overflowed. |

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
- When SoftwareLockStatus(addrdesc), access to this field is **RO**.
- Otherwise, access to this field is **W1C**.

### Otherwise:

| Bits | Field |
| --- | --- |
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

#### C, bit [31]

Unsigned overflow flag for [PMCCNTR_EL0](pmu.pmccntr_el0.md) clear. On writes, allows software to clear the unsigned overflow flag for [PMCCNTR_EL0](pmu.pmccntr_el0.md) to 0. On reads, returns the unsigned overflow flag for [PMCCNTR_EL0](pmu.pmccntr_el0.md) overflow status.

| C | Meaning |
| --- | --- |
| 0b0 | [PMCCNTR_EL0](pmu.pmccntr_el0.md) has not overflowed. |
| 0b1 | [PMCCNTR_EL0](pmu.pmccntr_el0.md) has overflowed. |

[PMCR_EL0](pmu.pmcr_el0.md).LC controls whether an overflow is detected from unsigned overflow of [PMCCNTR_EL0](pmu.pmccntr_el0.md)[31:0] or unsigned overflow of [PMCCNTR_EL0](pmu.pmccntr_el0.md)[63:0].

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- When SoftwareLockStatus(addrdesc), access to this field is **RO**.
- Otherwise, access to this field is **W1C**.

#### P<m>, bit [m], for m = 30 to 0

Unsigned overflow flag for [PMEVCNTR\<m\>_EL0](pmu.pmevcntrn_el0.md) clear. On writes, allows software to clear the unsigned overflow flag for [PMEVCNTR\<m\>_EL0](pmu.pmevcntrn_el0.md) to 0. On reads, returns the unsigned overflow flag for [PMEVCNTR\<m\>_EL0](pmu.pmevcntrn_el0.md) overflow status.

| P\<m\> | Meaning |
| --- | --- |
| 0b0 | [PMEVCNTR\<m\>_EL0](pmu.pmevcntrn_el0.md) has not overflowed. |
| 0b1 | [PMEVCNTR\<m\>_EL0](pmu.pmevcntrn_el0.md) has overflowed. |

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
- When SoftwareLockStatus(addrdesc), access to this field is **RO**.
- Otherwise, access to this field is **W1C**.

## Access Instructions

Accesses to this register use the following encodings:

#### When FEAT_PMUv3_EXT64 is implemented, or FEAT_PMUv3_ICNTR is implemented, or FEAT_PMUv3p9 is implemented

[63:0] Accessible at offset `0xC80` from PMU

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == '0') and OSLockStatus(), accesses to this register generate an error response.
- When FEAT_PMUv3_EXT32 is implemented and SoftwareLockStatus(addrdesc), accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.

#### When FEAT_PMUv3_EXT32 is implemented, FEAT_PMUv3_ICNTR is not implemented, and FEAT_PMUv3p9 is not implemented

[31:0] Accessible at offset `0xC80` from PMU

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == '0') and OSLockStatus(), accesses to this register generate an error response.
- When SoftwareLockStatus(addrdesc), accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
