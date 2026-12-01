# TRBMPAM_EL1 — Trace Buffer MPAM Configuration Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trbmpam_el1.html)

Defines the PARTID, PMG, and MPAM_SP values used by the trace buffer unit in external mode.

### Configuration

External register TRBMPAM_EL1 bits [63:0] are architecturally mapped to AArch64 System register [TRBMPAM_EL1[63:0]](AArch64-trbmpam_el1.md).

TRBMPAM_EL1 is in the Core power domain.

This register is present only when FEAT_TRBE_EXT is implemented and FEAT_TRBE_MPAM is implemented. Otherwise, direct accesses to TRBMPAM_EL1 are **RES0**.

### Attributes

TRBMPAM_EL1 is a 64-bit register.

## Field descriptions

### MPAMv2 variant when FEAT_MPAMv2 is implemented:

| Bits | Field |
| --- | --- |
| `[63:48]` | RES0 |
| `[47:32]` | PMG |
| `[31:27]` | RES0 |
| `[26]` | EN |
| `[25:16]` | RES0 |
| `[15:0]` | PARTID |

#### Bits [63:48]

Reserved, **RES0**.

#### PMG, bits [47:32] (MPAMv2 variant)

Performance Monitoring Group. Selects the PMG.

Only sufficient low-order bits are required to represent the [TRBDEVID1](ext-trbdevid1.md).PMG_MAX. Higher-order bits are **RES0**.

This field is ignored by the PE when `SelfHostedTraceEnabled()` == TRUE.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [31:27]

Reserved, **RES0**.

#### EN, bit [26]

Enable. Enables use of non-Default MPAM values.

| EN | Meaning |
| --- | --- |
| 0b0 | Use Default physical PARTID and Default physical PMG values. |
| 0b1 | Use TRBMPAM_EL1.{PARTID, PMG}. |

This field is ignored by the PE when `SelfHostedTraceEnabled()` == TRUE.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

#### Bits [25:16]

Reserved, **RES0**.

#### PARTID, bits [15:0]

Partition Identifier. Selects the PARTID.

Only sufficient low-order bits are required to represent the [TRBDEVID1](ext-trbdevid1.md).PARTID_MAX. Higher-order bits are **RES0**.

This field is ignored by the PE when `SelfHostedTraceEnabled()` == TRUE.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

### MPAM variant otherwise:

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:27]` | RES0 |
| `[26]` | EN |
| `[25:24]` | MPAM_SP |
| `[23:16]` | PMG |
| `[15:0]` | PARTID |

#### Bits [63:27]

Reserved, **RES0**.

#### EN, bit [26]

Enable. Enables use of non-Default MPAM values.

| EN | Meaning |
| --- | --- |
| 0b0 | Use Default physical PARTID and Default physical PMG values, and the PARTID space corresponding to the trace physical address space defined by [TRBMAR_EL1](ext-trbmar_el1.md).PAS. |
| 0b1 | Use TRBMPAM_EL1.{PARTID, PMG, MPAM_SP}. |

This field is ignored by the PE when `SelfHostedTraceEnabled()` == TRUE.

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

#### MPAM_SP, bits [25:24]

Partition Identifier space. Selects the PARTID space.

| MPAM_SP | Meaning | Applies when |
| --- | --- | --- |
| 0b00 | PARTID is in the Secure PARTID space. | When FEAT_Secure is implemented |
| 0b01 | PARTID is in the Non-secure PARTID space. |  |
| 0b10 | PARTID is in the Root PARTID space. | When FEAT_RME is implemented |
| 0b11 | PARTID is in the Realm PARTID space. | When FEAT_RME is implemented |

If the Trace Buffer Unit is using external mode and either TRBMPAM_EL1.MPAM_SP is set to reserved value, or the **IMPLEMENTATION DEFINED** authentication interface prohibits invasive debug of the Security state corresponding to the Partition Identifier space selected by TRBMPAM_EL1.MPAM_SP, then when the Trace Buffer Unit receives trace data from the trace unit, it does not write the trace data to memory and generates a trace buffer management event.

The interface prohibits invasive debug of the Security state if any of the following apply:

- `ExternalInvasiveDebugEnabled()` == FALSE.
- Secure state is implemented, `ExternalSecureInvasiveDebugEnabled()` == FALSE and TRBMPAM_EL1.MPAM_SP is `0b00`.
- FEAT_RME is implemented, `ExternalRootInvasiveDebugEnabled()` == FALSE, and TRBMPAM_EL1.MPAM_SP is `0b10`.
- FEAT_RME is implemented, `ExternalRealmInvasiveDebugEnabled()` == FALSE, and TRBMPAM_EL1.MPAM_SP is `0b11`.

This field is ignored by the PE when `SelfHostedTraceEnabled()` == TRUE.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### PMG, bits [23:16] (MPAM variant)

Performance Monitoring Group. Selects the PMG.

Only sufficient low-order bits are required to represent the [TRBDEVID1](ext-trbdevid1.md).PMG_MAX. Higher-order bits are **RES0**.

This field is ignored by the PE when `SelfHostedTraceEnabled()` == TRUE.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### PARTID, bits [15:0]

Partition Identifier. Selects the PARTID.

Only sufficient low-order bits are required to represent the [TRBDEVID1](ext-trbdevid1.md).PARTID_MAX. Higher-order bits are **RES0**.

This field is ignored by the PE when `SelfHostedTraceEnabled()` == TRUE.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

## Accessing TRBMPAM_EL1

The PE might ignore a write to TRBMPAM_EL1 if any of the following apply:

- [TRBLIMITR_EL1](ext-trblimitr_el1.md).E is 1 and the Trace Buffer Unit is using Self-hosted mode.
- [TRBLIMITR_EL1](ext-trblimitr_el1.md).XE is 1 and the Trace Buffer Unit is using External mode.

#### TRBMPAM_EL1 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| TRBE | `0x040` | TRBMPAM_EL1 |

Accessible as follows:

- When DoubleLockStatus(), or !IsCorePowered(), or OSLockStatus(), or !AllowExternalTraceBufferAccess(addrdesc), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RW**.
