# TRBAUTHSTATUS — Authentication Status Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trbauthstatus.html)

Provides information about the state of the **IMPLEMENTATION DEFINED** authentication interface for debug.

For additional information, see the CoreSight Architecture Specification.

### Configuration

TRBAUTHSTATUS is in the Core power domain.

This register is present only when FEAT_TRBE_EXT is implemented. Otherwise, direct accesses to TRBAUTHSTATUS are **RES0**.

### Attributes

TRBAUTHSTATUS is a 32-bit register.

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

| RTNID | Meaning |
| --- | --- |
| 0b00 | Not implemented. |

#### RTID, bits [25:24]

Root invasive debug.

This field has the same value as [DBGAUTHSTATUS_EL1](ext-dbgauthstatus_el1.md).RTID.

#### Bits [23:16]

Reserved, **RES0**.

#### RLNID, bits [15:14]

Realm non-invasive debug.

| RLNID | Meaning |
| --- | --- |
| 0b00 | Not implemented. |

#### RLID, bits [13:12]

Realm invasive debug.

This field has the same value as [DBGAUTHSTATUS_EL1](ext-dbgauthstatus_el1.md).RLID.

#### Bits [11:8]

Reserved, **RES0**.

#### SNID, bits [7:6]

Secure non-invasive debug.

| SNID | Meaning |
| --- | --- |
| 0b00 | Not implemented. |

#### SID, bits [5:4]

Secure invasive debug.

This field has the same value as [DBGAUTHSTATUS_EL1](ext-dbgauthstatus_el1.md).SID.

#### NSNID, bits [3:2]

Non-secure non-invasive debug.

| NSNID | Meaning |
| --- | --- |
| 0b00 | Not implemented. |

#### NSID, bits [1:0]

Non-secure invasive debug.

This field has the same value as [DBGAUTHSTATUS_EL1](ext-dbgauthstatus_el1.md).NSID.

## Accessing TRBAUTHSTATUS

#### TRBAUTHSTATUS can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| TRBE | `0xFB8` | TRBAUTHSTATUS |

Accessible as follows:

- When DoubleLockStatus() or !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
