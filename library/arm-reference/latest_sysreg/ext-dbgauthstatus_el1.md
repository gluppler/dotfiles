# DBGAUTHSTATUS_EL1 — Debug Authentication Status Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-dbgauthstatus_el1.html)

Provides information about the state of the **IMPLEMENTATION DEFINED** authentication interface for debug.

### Configuration

External register DBGAUTHSTATUS_EL1 bits [31:0] are architecturally mapped to AArch64 System register [DBGAUTHSTATUS_EL1[31:0]](AArch64-dbgauthstatus_el1.md).

External register DBGAUTHSTATUS_EL1 bits [31:0] are architecturally mapped to AArch32 System register [DBGAUTHSTATUS[31:0]](AArch32-dbgauthstatus.md).

When FEAT_DoPD is implemented, DBGAUTHSTATUS_EL1 is in the Core power domain. Otherwise, DBGAUTHSTATUS_EL1 is in the Debug power domain.

### Attributes

DBGAUTHSTATUS_EL1 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:28]` | RES0 |
| `[27:26]` | RTNID |
| `[25:24]` | RTID |
| `[23:16]` | RES0 |
| `[15:14]` | RLNID |
| `[13:12]` | RLID |
| `[11:8]` | RES0 |
| `[7:6]` | SNID |
| `[5:4]` | SID |
| `[3:2]` | NSNID |
| `[1:0]` | NSID |

#### Bits [31:28]

Reserved, **RES0**.

#### RTNID, bits [27:26]

Root non-invasive debug.

This field has the same value as [DBGAUTHSTATUS_EL1](AArch64-dbgauthstatus_el1.md).RTID.

#### RTID, bits [25:24]

Root invasive debug.

| RTID | Meaning |
| --- | --- |
| 0b00 | Not implemented. |
| 0b10 | Implemented and disabled.<br>`ExternalRootInvasiveDebugEnabled()` == FALSE. |
| 0b11 | Implemented and enabled.<br>`ExternalRootInvasiveDebugEnabled()` == TRUE. |

All other values are reserved.

If FEAT_RME is not implemented, the only permitted value is `0b00`.

#### Bits [23:16]

Reserved, **RES0**.

#### RLNID, bits [15:14]

Realm non-invasive debug.

This field has the same value as [DBGAUTHSTATUS_EL1](AArch64-dbgauthstatus_el1.md).RLID.

#### RLID, bits [13:12]

Realm invasive debug.

| RLID | Meaning |
| --- | --- |
| 0b00 | Not implemented. |
| 0b10 | Implemented and disabled.<br>`ExternalRealmInvasiveDebugEnabled()` == FALSE. |
| 0b11 | Implemented and enabled.<br>`ExternalRealmInvasiveDebugEnabled()` == TRUE. |

All other values are reserved.

If FEAT_RME is not implemented, the only permitted value is `0b00`.

#### Bits [11:8]

Reserved, **RES0**.

#### SNID, bits [7:6] when FEAT_Debugv8p4 is implemented

Secure non-invasive debug.

This field has the same value as DBGAUTHSTATUS_EL1.SID.

#### Otherwise

Secure non-invasive debug.

| SNID | Meaning |
| --- | --- |
| 0b00 | Secure state is not implemented. |
| 0b10 | Implemented and disabled. `ExternalSecureNoninvasiveDebugEnabled()` == FALSE. |
| 0b11 | Implemented and enabled. `ExternalSecureNoninvasiveDebugEnabled()` == TRUE. |

All other values are reserved.

#### SID, bits [5:4]

Secure invasive debug.

| SID | Meaning |
| --- | --- |
| 0b00 | Secure state is not implemented. |
| 0b10 | Implemented and disabled. `ExternalSecureInvasiveDebugEnabled()` == FALSE. |
| 0b11 | Implemented and enabled. `ExternalSecureInvasiveDebugEnabled()` == TRUE. |

All other values are reserved.

#### NSNID, bits [3:2] when FEAT_Debugv8p4 is implemented

Non-secure non-invasive debug.

| NSNID | Meaning |
| --- | --- |
| 0b00 | Non-secure state is not implemented. |
| 0b11 | Implemented and enabled. `ExternalNoninvasiveDebugEnabled()` == TRUE. |

All other values are reserved.

#### Otherwise

Non-secure non-invasive debug.

| NSNID | Meaning |
| --- | --- |
| 0b00 | Non-secure state is not implemented. |
| 0b10 | Implemented and disabled. `ExternalNoninvasiveDebugEnabled()` == FALSE. |
| 0b11 | Implemented and enabled. `ExternalNoninvasiveDebugEnabled()` == TRUE. |

All other values are reserved.

#### NSID, bits [1:0]

Non-secure invasive debug.

| NSID | Meaning |
| --- | --- |
| 0b00 | Non-secure state is not implemented. |
| 0b10 | Implemented and disabled. `ExternalInvasiveDebugEnabled()` == FALSE. |
| 0b11 | Implemented and enabled. `ExternalInvasiveDebugEnabled()` == TRUE. |

All other values are reserved.

## Accessing DBGAUTHSTATUS_EL1

#### DBGAUTHSTATUS_EL1 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| Debug | `0xFB8` | DBGAUTHSTATUS_EL1 |

Accessible as follows:

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
