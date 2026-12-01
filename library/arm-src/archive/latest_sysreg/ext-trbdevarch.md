# TRBDEVARCH — Trace Buffer Device Architecture Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trbdevarch.html)

Provides discovery information for the component.

### Configuration

TRBDEVARCH is in the Core power domain.

This register is present only when FEAT_TRBE_EXT is implemented. Otherwise, direct accesses to TRBDEVARCH are **RES0**.

### Attributes

TRBDEVARCH is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:21]` | ARCHITECT |
| `[20]` | PRESENT |
| `[19:16]` | REVISION |
| `[15:12]` | ARCHVER |
| `[11:0]` | ARCHPART |

#### ARCHITECT, bits [31:21]

Defines the architect of the component. For Trace Buffer, this is Arm Limited.

Bits [31:28] are the JEP106 continuation code, `0b0100`.

Bits [27:21] are the JEP106 identification code, `0b0111011`.

Reads as `0b01000111011`.

Access to this field is **RO**.

#### PRESENT, bit [20]

DEVARCH presence. Indicates that the TRBDEVARCH register provides architecture information.

Reads as `0b1`.

Access to this field is **RO**.

#### REVISION, bits [19:16]

Revision. Defines the architecture revision of the component.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| REVISION | Meaning |
| --- | --- |
| 0b0000 | First revision. |
| 0b0001 | As `0b0000`, and adds:<br>• If EL2 and FEAT_FGT are implemented, a fine-grained trap on the `TSB CSYNC` instruction.<br>• If EL2 is implemented, an EL2 control to override [TRBLIMITR_EL1](AArch64-trblimitr_el1.md).nVM.<br>• The TRBE Profiling exception extension, FEAT_TRBE_EXC. |

All other values are reserved.

FEAT_TRBE implements the functionality identified by the value `0b0000`.

FEAT_TRBEv1p1 implements the functionality identified by the value `0b0001`.

From Armv9.6, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### ARCHVER, bits [15:12]

Architecture Version. Defines the architecture version of the component.

| ARCHVER | Meaning |
| --- | --- |
| 0b0000 | Trace Buffer Extension version 1. |

All other values are reserved.

TRBDEVARCH.ARCHVER and TRBDEVARCH.ARCHPART are also defined as a single field, TRBDEVARCH.ARCHID, so that TRBDEVARCH.ARCHVER is TRBDEVARCH.ARCHID[15:12].

Access to this field is **RO**.

#### ARCHPART, bits [11:0]

Architecture Part. Defines the architecture of the component.

| ARCHPART | Meaning |
| --- | --- |
| 0xA18 | Armv9-A Trace Buffer Extension. |

TRBDEVARCH.ARCHVER and TRBDEVARCH.ARCHPART are also defined as a single field, TRBDEVARCH.ARCHID, so that TRBDEVARCH.ARCHPART is TRBDEVARCH.ARCHID[11:0].

Access to this field is **RO**.

## Accessing TRBDEVARCH

#### TRBDEVARCH can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| TRBE | `0xFBC` | TRBDEVARCH |

Accessible as follows:

- When DoubleLockStatus() or !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
