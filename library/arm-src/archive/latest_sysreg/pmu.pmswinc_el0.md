# PMSWINC_EL0 — Performance Monitors Software Increment Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/pmu.pmswinc_el0.html)

Increments a counter that is configured to count the Software increment event, event `0x00`. For more information, see 'SW_INCR'.

### Configuration

External register PMSWINC_EL0 bits [31:0] are architecturally mapped to AArch64 System register [PMSWINC_EL0[31:0]](AArch64-pmswinc_el0.md).

External register PMSWINC_EL0 bits [31:0] are architecturally mapped to AArch32 System register [PMSWINC[31:0]](AArch32-pmswinc.md).

This register is present only when FEAT_PMUv3_EXT32 is implemented, FEAT_PMUv3p9 is not implemented, and an implementation implements PMSWINC_EL0.

PMSWINC_EL0 is in the Core power domain.

If this register is implemented, use of it is deprecated.

If 1 is written to bit [n] from the external debug interface, it is **CONSTRAINED UNPREDICTABLE** whether or not a SW_INCR event is created for counter n. This is consistent with not implementing the register in the external debug interface.

### Attributes

PMSWINC_EL0 is a 32-bit register.

This register is part of the [PMU](pmu.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | RES0 |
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

#### Bit [31]

Reserved, **RES0**.

#### P<m>, bit [m], for m = 30 to 0

Event counter software increment bit for [PMEVCNTR\<m\>_EL0](pmu.pmevcntrn_el0.md).

| P\<m\> | Meaning |
| --- | --- |
| 0b0 | No action. The write to this bit is ignored. |
| 0b1 | It is **CONSTRAINED UNPREDICTABLE** whether a SW_INCR event is generated for event counter m. |

Accessing this field has the following behavior:

- When m >= NUM_PMU_COUNTERS, access to this field is **RAZ/WI**.
- When SoftwareLockStatus(addrdesc), access to this field is **RAZ/WI**.
- Otherwise, access to this field is **WO/RAZ**.

## Access Instructions

If FEAT_PMUv3p9 or FEAT_PMUv3_EXT64 are implemented, this location is used for accesses to [PMZR_EL0](pmu.pmzr_el0.md).

Accesses to this register use the following encodings:

Accessible at offset `0xCA0` from PMU

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == '0') and OSLockStatus(), accesses to this register generate an error response.
- When SoftwareLockStatus(addrdesc), accesses to this register are **WI**.
- Otherwise, accesses to this register are **WO**.
