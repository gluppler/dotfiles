# PMAUTHSTATUS — Performance Monitors Authentication Status register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/pmu.pmauthstatus.html)

Provides information about the state of the **IMPLEMENTATION DEFINED** authentication interface for Performance Monitors.

### Configuration

This register is present only when FEAT_PMUv3_EXT is implemented and FEAT_PMUv3 is implemented. Otherwise, direct accesses to PMAUTHSTATUS are **RES0**.

If FEAT_DoPD is implemented, this register is in the Core power domain. If FEAT_DoPD is not implemented, this register is in the Debug power domain.

This register is **OPTIONAL**, and is required for CoreSight compliance. Arm recommends that this register is implemented.

### Attributes

PMAUTHSTATUS is a 32-bit register.

This register is part of the [PMU](pmu.md) block.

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

This field has the same value as [DBGAUTHSTATUS_EL1](AArch64-dbgauthstatus_el1.md).RTNID.

#### RTID, bits [25:24]

Root invasive debug.

| RTID | Meaning |
| --- | --- |
| 0b00 | Not implemented. |

#### Bits [23:16]

Reserved, **RES0**.

#### RLNID, bits [15:14]

Realm non-invasive debug.

This field has the same value as [DBGAUTHSTATUS_EL1](AArch64-dbgauthstatus_el1.md).RLNID.

#### RLID, bits [13:12]

Realm invasive debug.

| RLID | Meaning |
| --- | --- |
| 0b00 | Not implemented. |

#### Bits [11:8]

Reserved, **RES0**.

#### SNID, bits [7:6]

Holds the same value as [DBGAUTHSTATUS_EL1](ext-dbgauthstatus_el1.md).SNID.

#### SID, bits [5:4]

Secure invasive debug.

| SID | Meaning |
| --- | --- |
| 0b00 | Not implemented. |

All other values are reserved.

Access to this field is **RO**.

#### NSNID, bits [3:2]

Holds the same value as [DBGAUTHSTATUS_EL1](ext-dbgauthstatus_el1.md).NSNID.

#### NSID, bits [1:0]

Non-secure invasive debug.

| NSID | Meaning |
| --- | --- |
| 0b00 | Not implemented. |

All other values are reserved.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0xFB8` from PMU

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
