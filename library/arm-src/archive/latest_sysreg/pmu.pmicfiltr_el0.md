# PMICFILTR_EL0 — Performance Monitors Instruction Counter Filter Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/pmu.pmicfiltr_el0.html)

Configures the Instruction Counter.

### Configuration

External register PMICFILTR_EL0 bits [63:0] are architecturally mapped to AArch64 System register [PMICFILTR_EL0[63:0]](AArch64-pmicfiltr_el0.md).

This register is present only when FEAT_PMUv3_ICNTR is implemented and FEAT_PMUv3_EXT is implemented. Otherwise, direct accesses to PMICFILTR_EL0 are **RES0**.

PMICFILTR_EL0 is in the Core power domain.

### Attributes

PMICFILTR_EL0 is a 64-bit register.

This register is part of the [PMU](pmu.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:58]` | RES0 |
| `[57:56]` | VS |
| `[55:32]` | RES0 |
| `[31]` | P |
| `[30]` | U |
| `[29]` | NSK |
| `[28]` | NSU |
| `[27]` | NSH |
| `[26]` | M |
| `[25]` | RES0 |
| `[24]` | SH |
| `[23]` | RES0 |
| `[22]` | RLK |
| `[21]` | RLU |
| `[20]` | RLH |
| `[19:16]` | RES0 |
| `[15:0]` | evtCount |

#### Bits [63:58]

Reserved, **RES0**.

#### VS, bits [57:56] when FEAT_PMUv3_SME is implemented

SVE mode filtering. Controls counting instructions in Streaming and Non-streaming SVE modes.

| VS | Meaning |
| --- | --- |
| 0b00 | This mechanism has no effect on the filtering of instructions. |
| 0b01 | The PE does not count instructions in Streaming SVE mode. |
| 0b10 | The PE does not count instructions in Non-streaming SVE mode. |

All other values are reserved.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [55:32]

Reserved, **RES0**.

#### P, bit [31]

EL1 filtering. Controls counting instructions in EL1.

| P | Meaning |
| --- | --- |
| 0b0 | This mechanism has no effect on filtering of instructions. |
| 0b1 | The PE does not count instructions in EL1. |

If Secure and Non-secure states are implemented, then counting instructions in Non-secure EL1 is further controlled by PMICFILTR_EL0.NSK.

If FEAT_RME is implemented, then counting instructions in Realm EL1 is further controlled by PMICFILTR_EL0.RLK.

If EL3 is implemented, then counting instructions at EL3 is further controlled by PMICFILTR_EL0.M.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### U, bit [30]

EL0 filtering. Controls counting instructions in EL0.

| U | Meaning |
| --- | --- |
| 0b0 | This mechanism has no effect on filtering of instructions. |
| 0b1 | The PE does not count instructions in EL0. |

If Secure and Non-secure states are implemented, then counting instructions in Non-secure EL0 is further controlled by PMICFILTR_EL0.NSU.

If FEAT_RME is implemented, then counting instructions in Realm EL0 is further controlled by PMICFILTR_EL0.RLU.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### NSK, bit [29] when EL3 is implemented

Non-secure EL1 filtering. Controls counting instructions in Non-secure EL1. If PMICFILTR_EL0.NSK is not equal to PMICFILTR_EL0.P, then the PE does not count instructions in Non-secure EL1. Otherwise, this mechanism has no effect on filtering of instructions in Non-secure EL1.

| NSK | Meaning |
| --- | --- |
| 0b0 | When PMICFILTR_EL0.P == 0, this mechanism has no effect on filtering of instructions.<br>When PMICFILTR_EL0.P == 1, the PE does not count instructions in Non-secure EL1. |
| 0b1 | When PMICFILTR_EL0.P == 0, the PE does not count instructions in Non-secure EL1.<br>When PMICFILTR_EL0.P == 1, this mechanism has no effect on filtering of instructions. |

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### NSU, bit [28] when EL3 is implemented

Non-secure EL0 filtering. Controls counting instructions in Non-secure EL0. If PMICFILTR_EL0.NSU is not equal to PMICFILTR_EL0.U, then the PE does not count instructions in Non-secure EL0. Otherwise, this mechanism has no effect on filtering of instructions in Non-secure EL0.

| NSU | Meaning |
| --- | --- |
| 0b0 | When PMICFILTR_EL0.U == 0, this mechanism has no effect on filtering of instructions.<br>When PMICFILTR_EL0.U == 1, the PE does not count instructions in Non-secure EL0. |
| 0b1 | When PMICFILTR_EL0.U == 0, the PE does not count instructions in Non-secure EL0.<br>When PMICFILTR_EL0.U == 1, this mechanism has no effect on filtering of instructions. |

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### NSH, bit [27] when EL2 is implemented

EL2 filtering. Controls counting instructions in EL2.

| NSH | Meaning |
| --- | --- |
| 0b0 | The PE does not count instructions in EL2. |
| 0b1 | This mechanism has no effect on filtering of instructions. |

If EL3 is implemented and FEAT_SEL2 is implemented, then counting instructions in Secure EL2 is further controlled by PMICFILTR_EL0.SH.

If FEAT_RME is implemented, then counting instructions in Realm EL2 is further controlled by PMICFILTR_EL0.RLH.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### M, bit [26] when EL3 is implemented

EL3 filtering. Controls counting instructions in EL3. If PMICFILTR_EL0.M is not equal to PMICFILTR_EL0.P, then the PE does not count instructions in EL3. Otherwise, this mechanism has no effect on filtering of instructions in EL3.

| M | Meaning |
| --- | --- |
| 0b0 | When PMICFILTR_EL0.P == 0, this mechanism has no effect on filtering of instructions.<br>When PMICFILTR_EL0.P == 1, the PE does not count instructions in EL3. |
| 0b1 | When PMICFILTR_EL0.P == 0, the PE does not count instructions in EL3.<br>When PMICFILTR_EL0.P == 1, this mechanism has no effect on filtering of instructions. |

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit [25]

Reserved, **RES0**.

#### SH, bit [24] when EL3 is implemented and FEAT_SEL2 is implemented

Secure EL2 filtering. Controls counting instructions in Secure EL2. If PMICFILTR_EL0.SH is equal to PMICFILTR_EL0.NSH, then the PE does not count instructions in Secure EL2. Otherwise, this mechanism has no effect on filtering of instructions in Secure EL2.

| SH | Meaning |
| --- | --- |
| 0b0 | When PMICFILTR_EL0.NSH == 0, the PE does not count instructions in Secure EL2.<br>When PMICFILTR_EL0.NSH == 1, this mechanism has no effect on filtering of instructions. |
| 0b1 | When PMICFILTR_EL0.NSH == 0, this mechanism has no effect on filtering of instructions.<br>When PMICFILTR_EL0.NSH == 1, the PE does not count instructions in Secure EL2. |

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

When Secure EL2 is not implemented, access to this field is ****RES0****.

#### Otherwise

Reserved, **RES0**.

#### Bit [23]

Reserved, **RES0**.

#### RLK, bit [22] when FEAT_RME is implemented

Realm EL1 filtering. Controls counting instructions in Realm EL1. If PMICFILTR_EL0.RLK is not equal to PMICFILTR_EL0.P, then the PE does not count instructions in Realm EL1. Otherwise, this mechanism has no effect on filtering of instructions in Realm EL1.

| RLK | Meaning |
| --- | --- |
| 0b0 | When PMICFILTR_EL0.P == 0, this mechanism has no effect on filtering of instructions.<br>When PMICFILTR_EL0.P == 1, the PE does not count instructions in Realm EL1. |
| 0b1 | When PMICFILTR_EL0.P == 0, the PE does not count instructions in Realm EL1.<br>When PMICFILTR_EL0.P == 1, this mechanism has no effect on filtering of instructions. |

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### RLU, bit [21] when FEAT_RME is implemented

Realm EL0 filtering. Controls counting instructions in Realm EL0. If PMICFILTR_EL0.RLU is not equal to PMICFILTR_EL0.U, then the PE does not count instructions in Realm EL0. Otherwise, this mechanism has no effect on filtering of instructions in Realm EL0.

| RLU | Meaning |
| --- | --- |
| 0b0 | When PMICFILTR_EL0.U == 0, this mechanism has no effect on filtering of instructions.<br>When PMICFILTR_EL0.U == 1, the PE does not count instructions in Realm EL0. |
| 0b1 | When PMICFILTR_EL0.U == 0, the PE does not count instructions in Realm EL0.<br>When PMICFILTR_EL0.U == 1, this mechanism has no effect on filtering of instructions. |

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### RLH, bit [20] when FEAT_RME is implemented

Realm EL2 filtering. Controls counting instructions in Realm EL2. If PMICFILTR_EL0.RLH is equal to PMICFILTR_EL0.NSH, then the PE does not count instructions in Realm EL2. Otherwise, this mechanism has no effect on filtering of instructions in Realm EL2.

| RLH | Meaning |
| --- | --- |
| 0b0 | When PMICFILTR_EL0.NSH == 0, the PE does not count instructions in Realm EL2.<br>When PMICFILTR_EL0.NSH == 1, this mechanism has no effect on filtering of instructions. |
| 0b1 | When PMICFILTR_EL0.NSH == 0, this mechanism has no effect on filtering of instructions.<br>When PMICFILTR_EL0.NSH == 1, the PE does not count instructions in Realm EL2. |

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [19:16]

Reserved, **RES0**.

#### evtCount, bits [15:0]

Event to count.

Reads as `0x0008`.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings:

#### When FEAT_PMUv3_EXT32 is implemented

[31:0] Accessible at offset `0x480` from PMU

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == '0') and OSLockStatus(), accesses to this register generate an error response.
- When SoftwareLockStatus(addrdesc), accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.

#### When FEAT_PMUv3_EXT64 is implemented

[63:0] Accessible at offset `0x500` from PMU

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == '0') and OSLockStatus(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RW**.

#### When FEAT_PMUv3_EXT32 is implemented

[63:32] Accessible at offset `0xA80` from PMU

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == '0') and OSLockStatus(), accesses to this register generate an error response.
- When SoftwareLockStatus(addrdesc), accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
