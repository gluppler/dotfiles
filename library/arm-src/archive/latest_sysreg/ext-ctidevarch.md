# CTIDEVARCH — CTI Device Architecture register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-ctidevarch.html)

Identifies the programmers' model architecture of the CTI component.

### Configuration

CTIDEVARCH is in the Debug power domain.

If the CTI is CTIv1, this register is **OPTIONAL**. If the CTI is CTIv2, this register is mandatory.

Arm recommends that the CTI is CTIv2.

In an Armv8.5 compliant implementation, the CTI must be CTIv2.

If this register is not implemented, [CTIDEVAFF0](ext-ctidevaff0.md) and [CTIDEVAFF1](ext-ctidevaff1.md) are also not implemented.

### Attributes

CTIDEVARCH is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:21]` | ARCHITECT |
| `[20]` | PRESENT |
| `[19:16]` | REVISION |
| `[15:0]` | ARCHID |

#### ARCHITECT, bits [31:21]

Defines the architect of the component. For CTI, this is Arm Limited.

Bits [31:28] are the JEP106 continuation code, `0b0100`.

Bits [27:21] are the JEP106 identification code, `0b0111011`.

Reads as `0b01000111011`.

Access to this field is **RO**.

#### PRESENT, bit [20]

DEVARCH presence. Indicates that the CTIDEVARCH register provides architecture information.

Reads as `0b1`.

Access to this field is **RO**.

#### REVISION, bits [19:16]

Revision. Defines the architecture revision of the component.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| REVISION | Meaning |
| --- | --- |
| 0b0000 | First revision. |
| 0b0001 | As `0b0000`, and also adds support for [CTIDEVCTL](ext-ctidevctl.md). |

All other values are reserved.

When FEAT_DoPD is implemented, the value `0b0000` is not permitted.

Access to this field is **RO**.

#### ARCHID, bits [15:0]

Defines this part to be an Armv8 debug component. For architectures defined by Arm this is further subdivided.

For CTI:

- Bits [15:12] are the architecture version, `0x1`.
- Bits [11:0] are the architecture part number, `0xA14`.

This corresponds to CTI architecture version CTIv2.

Reads as `0x1A14`.

Access to this field is **RO**.

## Accessing CTIDEVARCH

#### CTIDEVARCH can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| CTI | `0xFBC` | CTIDEVARCH |

Accesses to this register are **RO**.
