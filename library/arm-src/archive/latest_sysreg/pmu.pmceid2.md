# PMCEID2 — Performance Monitors Common Event Identification register 2

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/pmu.pmceid2.html)

Defines which Common architectural events and Common microarchitectural events are implemented, or counted, using PMU events in the range `0x4000` to `0x401F`.

For more information about the Common events and the use of the PMCEIDn registers, see 'The PMU event number space and common events'.

Use of this register is deprecated.

### Configuration

External register PMCEID2 bits [31:0] are architecturally mapped to AArch64 System register [PMCEID0_EL0[63:32]](AArch64-pmceid0_el0.md).

External register PMCEID2 bits [31:0] are architecturally mapped to AArch32 System register [PMCEID2[31:0]](AArch32-pmceid2.md).

This register is present only when FEAT_PMUv3_EXT32 is implemented and FEAT_PMUv3p1 is implemented. Otherwise, direct accesses to PMCEID2 are **RES0**.

PMCEID2 is in the Core power domain.

### Attributes

PMCEID2 is a 32-bit register.

This register is part of the [PMU](pmu.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | IDhi31 |
| `[30]` | IDhi30 |
| `[29]` | IDhi29 |
| `[28]` | IDhi28 |
| `[27]` | IDhi27 |
| `[26]` | IDhi26 |
| `[25]` | IDhi25 |
| `[24]` | IDhi24 |
| `[23]` | IDhi23 |
| `[22]` | IDhi22 |
| `[21]` | IDhi21 |
| `[20]` | IDhi20 |
| `[19]` | IDhi19 |
| `[18]` | IDhi18 |
| `[17]` | IDhi17 |
| `[16]` | IDhi16 |
| `[15]` | IDhi15 |
| `[14]` | IDhi14 |
| `[13]` | IDhi13 |
| `[12]` | IDhi12 |
| `[11]` | IDhi11 |
| `[10]` | IDhi10 |
| `[9]` | IDhi9 |
| `[8]` | IDhi8 |
| `[7]` | IDhi7 |
| `[6]` | IDhi6 |
| `[5]` | IDhi5 |
| `[4]` | IDhi4 |
| `[3]` | IDhi3 |
| `[2]` | IDhi2 |
| `[1]` | IDhi1 |
| `[0]` | IDhi0 |

#### IDhi<n>, bit [n], for n = 31 to 0

IDhi[n] corresponds to Common event (`0x4000` + n).

For each bit:

| IDhi\<n\> | Meaning |
| --- | --- |
| 0b0 | The Common event is not implemented, or not counted. |
| 0b1 | The Common event is implemented. |

When the value of a bit in the field is 1, the corresponding Common event is implemented and counted.

> Arm recommends that if a Common event is never counted, the value of the corresponding bit is 0.

A bit that corresponds to a reserved event number is reserved. The value might be used in a future revision of the architecture to identify an additional Common event.

> Such an event might be added retrospectively to an earlier version of the PMU architecture, provided the event does not require any additional PMU features and has an event number that can be represented in the PMCEID\<n\> registers of that earlier version of the PMU architecture.

## Access Instructions

> `AllowExternalPMUAccess()` has a new definition from Armv8.4. Refer to the Pseudocode definitions for more information.

Accesses to this register use the following encodings:

Accessible at offset `0xE28` from PMU

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == '0') and OSLockStatus(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
