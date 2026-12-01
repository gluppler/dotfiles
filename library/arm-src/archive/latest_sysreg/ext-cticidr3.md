# CTICIDR3 — CTI Component Identification Register 3

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-cticidr3.html)

Provides information to identify a CTI component.

For more information, see 'About the Component Identification scheme'.

### Configuration

CTICIDR3 is in the Debug power domain.

### Attributes

CTICIDR3 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7:0]` | PRMBL_3 |

#### Bits [31:8]

Reserved, **RES0**.

#### PRMBL_3, bits [7:0] when FEAT_CTI_PIDR is implemented

Preamble.

Reads as `0xB1`.

Access to this field is **RO**.

#### Otherwise

Reserved, RAZ.

## Accessing CTICIDR3

#### CTICIDR3 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| CTI | `0xFFC` | CTICIDR3 |

Accesses to this register are **RO**.
