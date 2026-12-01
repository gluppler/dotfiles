# GICM_IIDR — Distributor Implementer Identification Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicm_iidr.html)

Provides information about the implementer and revision of the Distributor.

### Configuration

This register is available in all configurations of the GIC. If the GIC implementation supports two Security states, this register is Common.

### Attributes

GICM_IIDR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:24]` | ProductID |
| `[23:20]` | RES0 |
| `[19:16]` | Variant |
| `[15:12]` | Revision |
| `[11:0]` | Implementer |

#### ProductID, bits [31:24]

Product Identifier.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Bits [23:20]

Reserved, **RES0**.

#### Variant, bits [19:16]

Variant number. Typically, this field is used to distinguish product variants, or major revisions of a product.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Revision, bits [15:12]

Revision number. Typically, this field is used to distinguish minor revisions of a product.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Implementer, bits [11:0]

Contains the JEP106 code of the company that implemented the Distributor:

- Bits [11:8] are the JEP106 continuation code of the implementer. For an Arm implementation, this field is `0x4`.
- Bit [7] is always 0.
- Bits [6:0] are the JEP106 identity code of the implementer. For an Arm implementation, bits [7:0] are therefore `0x3B`.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Accessing GICM_IIDR

#### GICM_IIDR can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Distributor | MSI_base | `0x0FCC` | GICM_IIDR |

Accesses to this register are **RO**.
