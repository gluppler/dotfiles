# CTIAUTHSTATUS — CTI Authentication Status register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-ctiauthstatus.html)

Provides information about the state of the **IMPLEMENTATION DEFINED** authentication interface for CTI.

### Configuration

CTIAUTHSTATUS is in the Debug power domain.

This register is **OPTIONAL**, and is required for CoreSight compliance.

### Attributes

CTIAUTHSTATUS is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:28]` | RES0 |
| `[27:24]` | RAZ |
| `[23:16]` | RES0 |
| `[15:12]` | RAZ |
| `[11:8]` | RES0 |
| `[7:4]` | RAZ |
| `[3:2]` | NSNID |
| `[1:0]` | NSID |

#### Bits [31:28]

Reserved, **RES0**.

#### Bits [27:24]

Reserved, RAZ.

#### Bits [23:16]

Reserved, **RES0**.

#### Bits [15:12]

Reserved, RAZ.

#### Bits [11:8]

Reserved, **RES0**.

#### Bits [7:4]

Reserved, RAZ.

#### NSNID, bits [3:2]

If EL3 is implemented, this field holds the same value as [DBGAUTHSTATUS_EL1](ext-dbgauthstatus_el1.md).NSNID.

If EL3 is not implemented and the implemented Security state is Secure state, this field holds the same value as [DBGAUTHSTATUS_EL1](ext-dbgauthstatus_el1.md).SNID.

#### NSID, bits [1:0]

If EL3 is implemented, this field holds the same value as [DBGAUTHSTATUS_EL1](ext-dbgauthstatus_el1.md).NSID.

If EL3 is not implemented and the implemented Security state is Secure state, this field holds the same value as [DBGAUTHSTATUS_EL1](ext-dbgauthstatus_el1.md).SID.

## Accessing CTIAUTHSTATUS

#### CTIAUTHSTATUS can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| CTI | `0xFB8` | CTIAUTHSTATUS |

Accesses to this register are **RO**.
