# EDCIDR1 — External Debug Component Identification Register 1

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-edcidr1.html)

Provides information to identify an external debug component.

For more information, see 'About the Component Identification scheme'.

### Configuration

When FEAT_DoPD is implemented, EDCIDR1 is in the Core power domain. Otherwise, EDCIDR1 is in the Debug power domain.

### Attributes

EDCIDR1 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7:4]` | CLASS |
| `[3:0]` | PRMBL_1 |

#### Bits [31:8]

Reserved, **RES0**.

#### CLASS, bits [7:4] when FEAT_ED_PIDR is implemented

Component class.

| CLASS | Meaning |
| --- | --- |
| 0b1001 | CoreSight component. |

Other values are defined by the CoreSight Architecture.

This field reads as `0x9`.

Access to this field is **RO**.

#### Otherwise

Reserved, RAZ.

#### PRMBL_1, bits [3:0] when FEAT_ED_PIDR is implemented

Preamble.

Reads as `0b0000`.

Access to this field is **RO**.

#### Otherwise

Reserved, RAZ.

## Accessing EDCIDR1

#### EDCIDR1 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| Debug | `0xFF4` | EDCIDR1 |

Accessible as follows:

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
