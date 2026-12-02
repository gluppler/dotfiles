# PMCEID0 — Performance Monitors Common Event Identification register 0

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/pmu.pmceid0.html)

Defines which Common architectural events and Common microarchitectural events are implemented, or counted, using PMU events in the range `0x0000` to `0x001F`.

For more information about the Common events and the use of the PMCEIDn registers, see 'The PMU event number space and common events'.

Use of this register is deprecated.

> This view of the register was previously called PMCEID0_EL0.

### Configuration

External register PMCEID0 bits [31:0] are architecturally mapped to AArch64 System register [PMCEID0_EL0[31:0]](AArch64-pmceid0_el0.md).

External register PMCEID0 bits [31:0] are architecturally mapped to AArch32 System register [PMCEID0[31:0]](AArch32-pmceid0.md).

This register is present only when FEAT_PMUv3_EXT32 is implemented and FEAT_PMUv3 is implemented. Otherwise, direct accesses to PMCEID0 are **RES0**.

PMCEID0 is in the Core power domain.

### Attributes

PMCEID0 is a 32-bit register.

This register is part of the [PMU](pmu.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | ID31 |
| `[30]` | ID30 |
| `[29]` | ID29 |
| `[28]` | ID28 |
| `[27]` | ID27 |
| `[26]` | ID26 |
| `[25]` | ID25 |
| `[24]` | ID24 |
| `[23]` | ID23 |
| `[22]` | ID22 |
| `[21]` | ID21 |
| `[20]` | ID20 |
| `[19]` | ID19 |
| `[18]` | ID18 |
| `[17]` | ID17 |
| `[16]` | ID16 |
| `[15]` | ID15 |
| `[14]` | ID14 |
| `[13]` | ID13 |
| `[12]` | ID12 |
| `[11]` | ID11 |
| `[10]` | ID10 |
| `[9]` | ID9 |
| `[8]` | ID8 |
| `[7]` | ID7 |
| `[6]` | ID6 |
| `[5]` | ID5 |
| `[4]` | ID4 |
| `[3]` | ID3 |
| `[2]` | ID2 |
| `[1]` | ID1 |
| `[0]` | ID0 |

#### ID<n>, bit [n], for n = 31 to 0

ID[n] corresponds to Common event n.

For each bit:

| ID\<n\> | Meaning |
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

Accessible at offset `0xE20` from PMU

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == '0') and OSLockStatus(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
