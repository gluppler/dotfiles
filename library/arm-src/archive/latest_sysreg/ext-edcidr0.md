# EDCIDR0 — External Debug Component Identification Register 0

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-edcidr0.html)

Provides information to identify an external debug component.

For more information, see 'About the Component Identification scheme'.

### Configuration

When FEAT_DoPD is implemented, EDCIDR0 is in the Core power domain. Otherwise, EDCIDR0 is in the Debug power domain.

### Attributes

EDCIDR0 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7:0]` | PRMBL_0 |

#### Bits [31:8]

Reserved, **RES0**.

#### PRMBL_0, bits [7:0] when FEAT_ED_PIDR is implemented

Preamble.

Reads as `0x0D`.

Access to this field is **RO**.

#### Otherwise

Reserved, RAZ.

## Accessing EDCIDR0

#### EDCIDR0 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| Debug | `0xFF0` | EDCIDR0 |

Accessible as follows:

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
