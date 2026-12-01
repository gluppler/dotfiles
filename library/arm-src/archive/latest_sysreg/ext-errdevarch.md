# ERRDEVARCH — Device Architecture Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-errdevarch.html)

Provides discovery information for the component.

### Configuration

ERRDEVARCH is implemented only as part of a memory-mapped group of error records.

### Attributes

ERRDEVARCH is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:21]` | ARCHITECT |
| `[20]` | PRESENT |
| `[19:16]` | REVISION |
| `[15:12]` | ARCHVER |
| `[11:0]` | ARCHPART |

#### ARCHITECT, bits [31:21]

Defines the architect of the component. For RAS, this is Arm Limited.

Bits [31:28] are the JEP106 continuation code, `0b0100`.

Bits [27:21] are the JEP106 identification code, `0b0111011`.

Reads as `0b01000111011`.

Access to this field is **RO**.

#### PRESENT, bit [20]

DEVARCH presence. Indicates that the ERRDEVARCH register provides architecture information.

Reads as `0b1`.

Access to this field is **RO**.

#### REVISION, bits [19:16] when UInt(ERRDEVARCH.ARCHPART) == 0xA00 and ERRDEVARCH.ARCHVER == '0000'

Revision. Defines the architecture revision of the component.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| REVISION | Meaning |
| --- | --- |
| 0b0000 | RAS System Architecture, error record group v1.0. |
| 0b0001 | RAS System Architecture, error record group v1.1. As `0b0000` and also:<br>• Simplifies [ERR\<n\>STATUS](ext-errnstatus.md).<br>• Adds support for additional ERR\<n\>MISC\<m\> registers.<br>• Adds support for the optional FEAT_RASSA_TS feature.<br>• Adds support for the optional FEAT_RASSA_PFG feature. |

FEAT_RASSAv1 implements the functionality identified by the value `0b0000`.

FEAT_RASSAv1p1 implements the functionality identified by the value `0b0001`.

All other values are reserved.

Access to this field is **RO**.

#### when UInt(ERRDEVARCH.ARCHPART) == 0xA00 and ERRDEVARCH.ARCHVER == '0001'

Revision. Defines the architecture revision of the component.

| REVISION | Meaning |
| --- | --- |
| 0b0000 | RAS System Architecture, error record group v2.0. |

FEAT_RASSAv2 implements the functionality identified by the value `0b0000`.

All other values are reserved.

Access to this field is **RO**.

#### when UInt(ERRDEVARCH.ARCHPART) == 0xA08 and ERRDEVARCH.ARCHVER == '0000'

Revision. Defines the architecture revision of the component.

| REVISION | Meaning |
| --- | --- |
| 0b0000 | RAS System Architecture, fault injection group v1.0. |

FEAT_RASSA_PFG_GRP implements the functionality identified by the value `0b0000`.

All other values are reserved.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### ARCHVER, bits [15:12] when UInt(ERRDEVARCH.ARCHPART) == 0xA00

Architecture Version. Defines the architecture version of the component.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| ARCHVER | Meaning |
| --- | --- |
| 0b0000 | RAS System Architecture, error record group v1. |
| 0b0001 | RAS System Architecture, error record group v2. As `0b0000` and also:<br>• Adds an optional access control register, FEAT_RASSA_ACR.<br>• Adds an optional control for disabling error counters, FEAT_RASSA_CED.<br>• Adds optional fault handling interrupt controls for Deferred errors, FEAT_RASSA_DUI.<br>• Adds support for continuation error records.<br>• Adds support for proxy error records, FEAT_RASSA_PARENT_GRP.<br>• Adds support for implementing FEAT_RASSA_PFG registers in a separate page from the error record registers, FEAT_RASSA_PFG_GRP.<br>• Adds support for simple interrupt configuration registers, FEAT_RASSA_IRQCR_SIMPLE.<br>• Defines fields in [ERRDEVID](ext-errdevid.md) that describe these properties. |

FEAT_RASSAv1 implements the functionality identified by the value `0b0000`.

FEAT_RASSAv2 implements the functionality identified by the value `0b0001`

All other values are reserved.

ERRDEVARCH.ARCHVER and ERRDEVARCH.ARCHPART are also defined as a single field, ERRDEVARCH.ARCHID, so that ERRDEVARCH.ARCHVER is ERRDEVARCH.ARCHID[15:12].

Access to this field is **RO**.

#### when UInt(ERRDEVARCH.ARCHPART) == 0xA08

Architecture Version. Defines the architecture version of the component.

| ARCHVER | Meaning |
| --- | --- |
| 0b0000 | RAS System Architecture, fault injection group v1. |

FEAT_RASSA_PFG_GRP implements the functionality identified by the value `0b0000`.

All other values are reserved.

ERRDEVARCH.ARCHVER and ERRDEVARCH.ARCHPART are also defined as a single field, ERRDEVARCH.ARCHID, so that ERRDEVARCH.ARCHVER is ERRDEVARCH.ARCHID[15:12].

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### ARCHPART, bits [11:0]

Architecture Part. Defines the architecture of the component.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| ARCHPART | Meaning |
| --- | --- |
| 0xA00 | RAS System Architecture, error record group. |
| 0xA08 | RAS System Architecture, fault injection group. |

ERRDEVARCH.ARCHVER and ERRDEVARCH.ARCHPART are also defined as a single field, ERRDEVARCH.ARCHID, so that ERRDEVARCH.ARCHPART is ERRDEVARCH.ARCHID[11:0].

Access to this field is **RO**.

## Accessing ERRDEVARCH

This section shows the offset of ERRDEVARCH when FEAT_RASSA_4KB_GRP is implemented. If FEAT_RASSA_16KB_GRP or FEAT_RASSA_64KB_GRP is implemented, see RAS memory-mapped error record groups for the offset of ERRDEVARCH.

#### ERRDEVARCH can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| RAS | `0xFBC` | ERRDEVARCH |

Accesses to this register are **RO**.
