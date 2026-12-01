# PMCCFILTR_EL0 — Performance Monitors Cycle Counter Filter Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/pmu.pmccfiltr_el0.html)

Determines the modes in which the Cycle Counter, [PMCCNTR_EL0](pmu.pmccntr_el0.md), increments.

### Configuration

External register PMCCFILTR_EL0 bits [31:0] are architecturally mapped to AArch64 System register [PMCCFILTR_EL0[31:0]](AArch64-pmccfiltr_el0.md) when FEAT_PMUv3_EXT32 is implemented.

External register PMCCFILTR_EL0 bits [63:0] are architecturally mapped to AArch64 System register [PMCCFILTR_EL0[63:0]](AArch64-pmccfiltr_el0.md) when FEAT_PMUv3_EXT64 is implemented, or FEAT_PMUv3_TH is implemented, or FEAT_PMUv3p8 is implemented.

External register PMCCFILTR_EL0 bits [31:0] are architecturally mapped to AArch32 System register [PMCCFILTR[31:0]](AArch32-pmccfiltr.md).

This register is present only when FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented. Otherwise, direct accesses to PMCCFILTR_EL0 are **RES0**.

PMCCFILTR_EL0 is in the Core power domain.

### Attributes

PMCCFILTR_EL0 is a 64-bit register.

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
| `[19:0]` | RES0 |

#### Bits [63:58]

Reserved, **RES0**.

#### VS, bits [57:56] when FEAT_PMUv3_SME is implemented

SVE mode filtering. Controls counting cycles in Streaming and Non-streaming SVE modes.

| VS | Meaning |
| --- | --- |
| 0b00 | This mechanism has no effect on the filtering of cycles. |
| 0b01 | The PE does not count cycles in Streaming SVE mode. |
| 0b10 | The PE does not count cycles in Non-streaming SVE mode. |

All other values are reserved.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [55:32]

Reserved, **RES0**.

#### P, bit [31]

EL1 filtering. Controls counting cycles in EL1.

| P | Meaning |
| --- | --- |
| 0b0 | This mechanism has no effect on filtering of cycles. |
| 0b1 | The PE does not count cycles in EL1. |

If Secure and Non-secure states are implemented, then counting cycles in Non-secure EL1 is further controlled by PMCCFILTR_EL0.NSK.

If FEAT_RME is implemented, then counting cycles in Realm EL1 is further controlled by PMCCFILTR_EL0.RLK.

If EL3 is implemented, then counting cycles at EL3 is further controlled by PMCCFILTR_EL0.M.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset:
  - When FEAT_AA64 is not implemented, this field resets to `'0'`.
  - When FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### U, bit [30]

EL0 filtering. Controls counting cycles in EL0.

| U | Meaning |
| --- | --- |
| 0b0 | This mechanism has no effect on filtering of cycles. |
| 0b1 | The PE does not count cycles in EL0. |

If Secure and Non-secure states are implemented, then counting cycles in Non-secure EL0 is further controlled by PMCCFILTR_EL0.NSU.

If FEAT_RME is implemented, then counting cycles in Realm EL0 is further controlled by PMCCFILTR_EL0.RLU.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset:
  - When FEAT_AA64 is not implemented, this field resets to `'0'`.
  - When FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### NSK, bit [29] when EL3 is implemented

Non-secure EL1 filtering. Controls counting cycles in Non-secure EL1. If PMCCFILTR_EL0.NSK is not equal to PMCCFILTR_EL0.P, then the PE does not count cycles in Non-secure EL1. Otherwise, this mechanism has no effect on filtering of cycles in Non-secure EL1.

| NSK | Meaning |
| --- | --- |
| 0b0 | When PMCCFILTR_EL0.P == 0, this mechanism has no effect on filtering of cycles.<br>When PMCCFILTR_EL0.P == 1, the PE does not count cycles in Non-secure EL1. |
| 0b1 | When PMCCFILTR_EL0.P == 0, the PE does not count cycles in Non-secure EL1.<br>When PMCCFILTR_EL0.P == 1, this mechanism has no effect on filtering of cycles. |

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset:
  - When FEAT_AA64 is not implemented, this field resets to `'0'`.
  - When FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### NSU, bit [28] when EL3 is implemented

Non-secure EL0 filtering. Controls counting cycles in Non-secure EL0. If PMCCFILTR_EL0.NSU is not equal to PMCCFILTR_EL0.U, then the PE does not count cycles in Non-secure EL0. Otherwise, this mechanism has no effect on filtering of cycles in Non-secure EL0.

| NSU | Meaning |
| --- | --- |
| 0b0 | When PMCCFILTR_EL0.U == 0, this mechanism has no effect on filtering of cycles.<br>When PMCCFILTR_EL0.U == 1, the PE does not count cycles in Non-secure EL0. |
| 0b1 | When PMCCFILTR_EL0.U == 0, the PE does not count cycles in Non-secure EL0.<br>When PMCCFILTR_EL0.U == 1, this mechanism has no effect on filtering of cycles. |

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset:
  - When FEAT_AA64 is not implemented, this field resets to `'0'`.
  - When FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### NSH, bit [27] when EL2 is implemented

EL2 filtering. Controls counting cycles in EL2.

| NSH | Meaning |
| --- | --- |
| 0b0 | The PE does not count cycles in EL2. |
| 0b1 | This mechanism has no effect on filtering of cycles. |

If EL3 is implemented and FEAT_SEL2 is implemented, then counting cycles in Secure EL2 is further controlled by PMCCFILTR_EL0.SH.

If FEAT_RME is implemented, then counting cycles in Realm EL2 is further controlled by PMCCFILTR_EL0.RLH.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset:
  - When FEAT_AA64 is not implemented, this field resets to `'0'`.
  - When FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### M, bit [26] when EL3 is implemented and FEAT_AA64 is implemented

EL3 filtering. Controls counting cycles in EL3. If PMCCFILTR_EL0.M is not equal to PMCCFILTR_EL0.P, then the PE does not count cycles in EL3. Otherwise, this mechanism has no effect on filtering of cycles in EL3.

| M | Meaning |
| --- | --- |
| 0b0 | When PMCCFILTR_EL0.P == 0, this mechanism has no effect on filtering of cycles.<br>When PMCCFILTR_EL0.P == 1, the PE does not count cycles in EL3. |
| 0b1 | When PMCCFILTR_EL0.P == 0, the PE does not count cycles in EL3.<br>When PMCCFILTR_EL0.P == 1, this mechanism has no effect on filtering of cycles. |

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit [25]

Reserved, **RES0**.

#### SH, bit [24] when EL3 is implemented and FEAT_SEL2 is implemented

Secure EL2 filtering. Controls counting cycles in Secure EL2. If PMCCFILTR_EL0.SH is equal to PMCCFILTR_EL0.NSH, then the PE does not count cycles in Secure EL2. Otherwise, this mechanism has no effect on filtering of cycles in Secure EL2.

| SH | Meaning |
| --- | --- |
| 0b0 | When PMCCFILTR_EL0.NSH == 0, the PE does not count cycles in Secure EL2.<br>When PMCCFILTR_EL0.NSH == 1, this mechanism has no effect on filtering of cycles. |
| 0b1 | When PMCCFILTR_EL0.NSH == 0, this mechanism has no effect on filtering of cycles.<br>When PMCCFILTR_EL0.NSH == 1, the PE does not count cycles in Secure EL2. |

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

When Secure EL2 is not implemented, access to this field is ****RES0****.

#### Otherwise

Reserved, **RES0**.

#### Bit [23]

Reserved, **RES0**.

#### RLK, bit [22] when FEAT_RME is implemented

Realm EL1 filtering. Controls counting cycles in Realm EL1. If PMCCFILTR_EL0.RLK is not equal to PMCCFILTR_EL0.P, then the PE does not count cycles in Realm EL1. Otherwise, this mechanism has no effect on filtering of cycles in Realm EL1.

| RLK | Meaning |
| --- | --- |
| 0b0 | When PMCCFILTR_EL0.P == 0, this mechanism has no effect on filtering of cycles.<br>When PMCCFILTR_EL0.P == 1, the PE does not count cycles in Realm EL1. |
| 0b1 | When PMCCFILTR_EL0.P == 0, the PE does not count cycles in Realm EL1.<br>When PMCCFILTR_EL0.P == 1, this mechanism has no effect on filtering of cycles. |

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### RLU, bit [21] when FEAT_RME is implemented

Realm EL0 filtering. Controls counting cycles in Realm EL0. If PMCCFILTR_EL0.RLU is not equal to PMCCFILTR_EL0.U, then the PE does not count cycles in Realm EL0. Otherwise, this mechanism has no effect on filtering of cycles in Realm EL0.

| RLU | Meaning |
| --- | --- |
| 0b0 | When PMCCFILTR_EL0.U == 0, this mechanism has no effect on filtering of cycles.<br>When PMCCFILTR_EL0.U == 1, the PE does not count cycles in Realm EL0. |
| 0b1 | When PMCCFILTR_EL0.U == 0, the PE does not count cycles in Realm EL0.<br>When PMCCFILTR_EL0.U == 1, this mechanism has no effect on filtering of cycles. |

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### RLH, bit [20] when FEAT_RME is implemented

Realm EL2 filtering. Controls counting cycles in Realm EL2. If PMCCFILTR_EL0.RLH is equal to PMCCFILTR_EL0.NSH, then the PE does not count cycles in Realm EL2. Otherwise, this mechanism has no effect on filtering of cycles in Realm EL2.

| RLH | Meaning |
| --- | --- |
| 0b0 | When PMCCFILTR_EL0.NSH == 0, the PE does not count cycles in Realm EL2.<br>When PMCCFILTR_EL0.NSH == 1, this mechanism has no effect on filtering of cycles. |
| 0b1 | When PMCCFILTR_EL0.NSH == 0, this mechanism has no effect on filtering of cycles.<br>When PMCCFILTR_EL0.NSH == 1, the PE does not count cycles in Realm EL2. |

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [19:0]

Reserved, **RES0**.

## Access Instructions

If FEAT_PMUv3_EXT32 is implemented, and any of the following apply, then bits [63:32] of this register are accessible at offset `0xA7C`:

- FEAT_PMUv3_TH is implemented.
- FEAT_PMUv3p8 is implemented.
- FEAT_PMUv3_SME is implemented.

Otherwise accesses at this offset are **IMPLEMENTATION DEFINED**.

Accesses to this register use the following encodings:

#### When FEAT_PMUv3_EXT32 is implemented

[31:0] Accessible at offset `0x47C` from PMU

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == '0') and OSLockStatus(), accesses to this register generate an error response.
- When SoftwareLockStatus(addrdesc), accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.

#### When FEAT_PMUv3_EXT64 is implemented

[63:0] Accessible at offset `0x4F8` from PMU

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == '0') and OSLockStatus(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RW**.

#### When FEAT_PMUv3_EXT32 is implemented and (FEAT_PMUv3_TH is implemented, or FEAT_PMUv3p8 is implemented, or FEAT_PMUv3_SME is implemented)

[63:32] Accessible at offset `0xA7C` from PMU

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == '0') and OSLockStatus(), accesses to this register generate an error response.
- When SoftwareLockStatus(addrdesc), accesses to this register are **RO**.
- Otherwise, accesses to this register are **RW**.
