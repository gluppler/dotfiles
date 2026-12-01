# CTICIDR0 — CTI Component Identification Register 0

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-cticidr0.html)

Provides information to identify a CTI component.

For more information, see 'About the Component Identification scheme'.

### Configuration

CTICIDR0 is in the Debug power domain.

### Attributes

CTICIDR0 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7:0]` | PRMBL_0 |

#### Bits [31:8]

Reserved, **RES0**.

#### PRMBL_0, bits [7:0] when FEAT_CTI_PIDR is implemented

Preamble.

Reads as `0x0D`.

Access to this field is **RO**.

#### Otherwise

Reserved, RAZ.

## Accessing CTICIDR0

#### CTICIDR0 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| CTI | `0xFF0` | CTICIDR0 |

Accesses to this register are **RO**.
