# PMINTENCLR_EL1 — Performance Monitors Interrupt Enable Clear Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/pmu.pmintenclr_el1.html)

Allows software to disable the generation of interrupt requests or, when FEAT_EBEP is implemented, PMU Profiling exceptions on overflows from the following counters:

- The cycle counter [PMCCNTR_EL0](pmu.pmccntr_el0.md).
- The event counters [PMEVCNTR\<n\>_EL0](pmu.pmevcntrn_el0.md).
- When FEAT_PMUv3_ICNTR is implemented, the instruction counter [PMICNTR_EL0](pmu.pmicntr_el0.md).

Reading from this register shows which overflow interrupt requests or PMU Profiling exceptions are enabled.

### Configuration

External register PMINTENCLR_EL1 bits [31:0] are architecturally mapped to AArch64 System register [PMINTENCLR_EL1[31:0]](AArch64-pmintenclr_el1.md) when FEAT_PMUv3_EXT32 is implemented and FEAT_PMUv3p9 is not implemented.

External register PMINTENCLR_EL1 bits [31:0] are architecturally mapped to AArch64 System register [PMINTENSET_EL1[31:0]](AArch64-pmintenset_el1.md) when FEAT_PMUv3_EXT32 is implemented and FEAT_PMUv3p9 is not implemented.

External register PMINTENCLR_EL1 bits [63:0] are architecturally mapped to AArch64 System register [PMINTENCLR_EL1[63:0]](AArch64-pmintenclr_el1.md) when FEAT_PMUv3_EXT64 is implemented or FEAT_PMUv3p9 is implemented.

External register PMINTENCLR_EL1 bits [63:0] are architecturally mapped to AArch64 System register [PMINTENSET_EL1[63:0]](AArch64-pmintenset_el1.md) when FEAT_PMUv3_EXT64 is implemented or FEAT_PMUv3p9 is implemented.

External register PMINTENCLR_EL1 bits [31:0] are architecturally mapped to AArch32 System register [PMINTENCLR[31:0]](AArch32-pmintenclr.md).

External register PMINTENCLR_EL1 bits [31:0] are architecturally mapped to AArch32 System register [PMINTENSET[31:0]](AArch32-pmintenset.md).

This register is present only when FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented. Otherwise, direct accesses to PMINTENCLR_EL1 are **RES0**.

PMINTENCLR_EL1 is in the Core power domain.

### Attributes

PMINTENCLR_EL1 is a:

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

Interrupt request or PMU Profiling exception on unsigned overflow of [PMICNTR_EL0](pmu.pmicntr_el0.md) disable. On writes, allows software to disable the interrupt request or PMU Profiling exception on unsigned overflow of [PMICNTR_EL0](pmu.pmicntr_el0.md). On reads, returns the interrupt request or PMU Profiling exception on unsigned overflow of [PMICNTR_EL0](pmu.pmicntr_el0.md) enable status.

| F0 | Meaning |
| --- | --- |
| 0b0 | Interrupt request or PMU Profiling exception on unsigned overflow of [PMICNTR_EL0](pmu.pmicntr_el0.md) disabled. |
| 0b1 | Interrupt request or PMU Profiling exception on unsigned overflow of [PMICNTR_EL0](pmu.pmicntr_el0.md) enabled. |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

Accessing this field has the following behavior:

- When SoftwareLockStatus(addrdesc), access to this field is **RO**.
- Otherwise, access to this field is **W1C**.

#### Otherwise

Reserved, **RES0**.

#### C, bit [31]

Interrupt request or PMU Profiling exception on unsigned overflow of [PMCCNTR_EL0](pmu.pmccntr_el0.md) disable. On writes, allows software to disable the interrupt request or PMU Profiling exception on unsigned overflow of [PMCCNTR_EL0](pmu.pmccntr_el0.md). On reads, returns the interrupt request or PMU Profiling exception on unsigned overflow of [PMCCNTR_EL0](pmu.pmccntr_el0.md) enable status.

| C | Meaning |
| --- | --- |
| 0b0 | Interrupt request or PMU Profiling exception on unsigned overflow of [PMCCNTR_EL0](pmu.pmccntr_el0.md) disabled. |
| 0b1 | Interrupt request or PMU Profiling exception on unsigned overflow of [PMCCNTR_EL0](pmu.pmccntr_el0.md) enabled. |

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- When SoftwareLockStatus(addrdesc), access to this field is **RO**.
- Otherwise, access to this field is **W1C**.

#### P<m>, bit [m], for m = 30 to 0

Interrupt request or PMU Profiling exception on unsigned overflow of [PMEVCNTR\<m\>_EL0](pmu.pmevcntrn_el0.md) disable. On writes, allows software to disable the interrupt request or PMU Profiling exception on unsigned overflow of [PMEVCNTR\<m\>_EL0](pmu.pmevcntrn_el0.md). On reads, returns the interrupt request or PMU Profiling exception on unsigned overflow of [PMEVCNTR\<m\>_EL0](pmu.pmevcntrn_el0.md) enable status.

| P\<m\> | Meaning |
| --- | --- |
| 0b0 | Interrupt request or PMU Profiling exception on unsigned overflow of [PMEVCNTR\<m\>_EL0](pmu.pmevcntrn_el0.md) disabled. |
| 0b1 | Interrupt request or PMU Profiling exception on unsigned overflow of [PMEVCNTR\<m\>_EL0](pmu.pmevcntrn_el0.md) enabled. |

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

Interrupt request or PMU Profiling exception on unsigned overflow of [PMCCNTR_EL0](pmu.pmccntr_el0.md) disable. On writes, allows software to disable the interrupt request or PMU Profiling exception on unsigned overflow of [PMCCNTR_EL0](pmu.pmccntr_el0.md). On reads, returns the interrupt request or PMU Profiling exception on unsigned overflow of [PMCCNTR_EL0](pmu.pmccntr_el0.md) enable status.

| C | Meaning |
| --- | --- |
| 0b0 | Interrupt request or PMU Profiling exception on unsigned overflow of [PMCCNTR_EL0](pmu.pmccntr_el0.md) disabled. |
| 0b1 | Interrupt request or PMU Profiling exception on unsigned overflow of [PMCCNTR_EL0](pmu.pmccntr_el0.md) enabled. |

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- When SoftwareLockStatus(addrdesc), access to this field is **RO**.
- Otherwise, access to this field is **W1C**.

#### P<m>, bit [m], for m = 30 to 0

Interrupt request or PMU Profiling exception on unsigned overflow of [PMEVCNTR\<m\>_EL0](pmu.pmevcntrn_el0.md) disable. On writes, allows software to disable the interrupt request or PMU Profiling exception on unsigned overflow of [PMEVCNTR\<m\>_EL0](pmu.pmevcntrn_el0.md). On reads, returns the interrupt request or PMU Profiling exception on unsigned overflow of [PMEVCNTR\<m\>_EL0](pmu.pmevcntrn_el0.md) enable status.

| P\<m\> | Meaning |
| --- | --- |
| 0b0 | Interrupt request or PMU Profiling exception on unsigned overflow of [PMEVCNTR\<m\>_EL0](pmu.pmevcntrn_el0.md) disabled. |
| 0b1 | Interrupt request or PMU Profiling exception on unsigned overflow of [PMEVCNTR\<m\>_EL0](pmu.pmevcntrn_el0.md) enabled. |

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

[63:0] Accessible at offset `0xC60` from PMU

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == '0') and OSLockStatus(), accesses to this register generate an error response.
- When FEAT_PMUv3_EXT32 is implemented and SoftwareLockStatus(addrdesc), accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.

#### When FEAT_PMUv3_EXT32 is implemented, FEAT_PMUv3_ICNTR is not implemented, and FEAT_PMUv3p9 is not implemented

[31:0] Accessible at offset `0xC60` from PMU

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == '0') and OSLockStatus(), accesses to this register generate an error response.
- When SoftwareLockStatus(addrdesc), accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
