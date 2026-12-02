# CTICIDR1 — CTI Component Identification Register 1

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-cticidr1.html)

Provides information to identify a CTI component.

For more information, see 'About the Component Identification scheme'.

### Configuration

CTICIDR1 is in the Debug power domain.

### Attributes

CTICIDR1 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7:4]` | CLASS |
| `[3:0]` | PRMBL_1 |

#### Bits [31:8]

Reserved, **RES0**.

#### CLASS, bits [7:4] when FEAT_CTI_PIDR is implemented

Component class.

| CLASS | Meaning |
| --- | --- |
| 0b1001 | CoreSight component. |

Other values are defined by the CoreSight Architecture.

This field reads as `0x9`.

Access to this field is **RO**.

#### Otherwise

Reserved, RAZ.

#### PRMBL_1, bits [3:0] when FEAT_CTI_PIDR is implemented

Preamble.

Reads as `0b0000`.

Access to this field is **RO**.

#### Otherwise

Reserved, RAZ.

## Accessing CTICIDR1

#### CTICIDR1 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| CTI | `0xFF4` | CTICIDR1 |

Accesses to this register are **RO**.
