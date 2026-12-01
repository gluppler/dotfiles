# PMZR_EL0 — Performance Monitors Zero with Mask

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/pmu.pmzr_el0.html)

Zero the set of counters specified by the mask written to PMZR_EL0.

### Configuration

External register PMZR_EL0 bits [63:0] are architecturally mapped to AArch64 System register [PMZR_EL0[63:0]](AArch64-pmzr_el0.md).

This register is present only when FEAT_PMUv3_EXT is implemented and FEAT_PMUv3p9 is implemented.

PMZR_EL0 is in the Core power domain.

### Attributes

PMZR_EL0 is a 64-bit register.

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

Zero [PMICNTR_EL0](pmu.pmicntr_el0.md).

| F0 | Meaning |
| --- | --- |
| 0b0 | Write is ignored. |
| 0b1 | Set [PMICNTR_EL0](pmu.pmicntr_el0.md) to zero. |

Accessing this field has the following behavior:

- When SoftwareLockStatus(addrdesc), access to this field is **RAZ/WI**.
- Otherwise, access to this field is **WO/RAZ**.

#### Otherwise

Reserved, **RES0**.

#### C, bit [31]

Zero [PMCCNTR_EL0](pmu.pmccntr_el0.md).

| C | Meaning |
| --- | --- |
| 0b0 | Write is ignored. |
| 0b1 | Set [PMCCNTR_EL0](pmu.pmccntr_el0.md) to zero. |

Accessing this field has the following behavior:

- When SoftwareLockStatus(addrdesc), access to this field is **RAZ/WI**.
- Otherwise, access to this field is **WO/RAZ**.

#### P<m>, bit [m], for m = 30 to 0

Zero [PMEVCNTR\<m\>_EL0](pmu.pmevcntrn_el0.md).

| P\<m\> | Meaning |
| --- | --- |
| 0b0 | Write is ignored. |
| 0b1 | Set [PMEVCNTR\<m\>_EL0](pmu.pmevcntrn_el0.md) to zero. |

Accessing this field has the following behavior:

- When m >= NUM_PMU_COUNTERS, access to this field is **RAZ/WI**.
- Access to this field is **RAZ/WI** if all the following are true:
  - FEAT_PMUv3_EXTPMN is implemented.
  - m >= UInt(EffectiveEPMN()).
  - !IsMostSecureAccess(addrdesc).
- When SoftwareLockStatus(addrdesc), access to this field is **RAZ/WI**.
- Otherwise, access to this field is **WO/RAZ**.

## Access Instructions

When FEAT_PMUv3_EXT is implemented and FEAT_PMUv3p9 is not implemented, then this location might be used for [PMSWINC_EL0](pmu.pmswinc_el0.md). If [PMSWINC_EL0](pmu.pmswinc_el0.md) is not implemented, then accesses to this location are **RES0**.

Accesses to this register use the following encodings:

Accessible at offset `0xCA0` from PMU

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == '0') and OSLockStatus(), accesses to this register generate an error response.
- When SoftwareLockStatus(addrdesc), accesses to this register are **WI**.
- Otherwise, accesses to this register are **WO**.
