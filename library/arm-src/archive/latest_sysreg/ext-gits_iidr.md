# GITS_IIDR — ITS Identification Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gits_iidr.html)

Provides information about the implementer and revision of the ITS.

### Configuration

This register is available in all configurations of the GIC. If the GIC implementation supports two Security states, this register is Common.

### Attributes

GITS_IIDR is a 32-bit register.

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

Contains the JEP106 manufacturer's identification code of the designer of the ITS.

The code identifies the designer of the component, which might not be the same as the implementer of the device containing the component.

Zero is not a valid JEP106 identification code, meaning a value of zero for GITS_IIDR indicates this register is not implemented.

For an implementation designed by Arm, this field reads as `0x43B`.

Bits [11:8] contain the JEP106 bank identifier of the designer minus 1.

Bit 7 is **RES0**.

Bits [6:0] contain bits [6:0] of the JEP106 manufacturer's identification code of the designer.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Accessing GITS_IIDR

#### GITS_IIDR can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| GIC ITS control | `0x0004` | GITS_IIDR |

Accesses to this register are **RO**.
