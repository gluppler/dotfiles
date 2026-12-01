# ERRIIDR — Implementation Identification Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-erriidr.html)

Defines the implementer of the component.

### Configuration

This register is present only when RAS System Architecture v1p1 is implemented. Otherwise, direct accesses to ERRIIDR are **RES0**.

### Attributes

ERRIIDR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:20]` | ProductID |
| `[19:16]` | Variant |
| `[15:12]` | Revision |
| `[11:0]` | Implementer |

#### ProductID, bits [31:20]

Part number, bits [11:0]. The part number is selected by the designer of the component.

If [ERRPIDR0](ext-errpidr0.md) and [ERRPIDR1](ext-errpidr1.md) are implemented, [ERRPIDR0](ext-errpidr0.md).PART_0 matches bits [7:0] of ERRIIDR.ProductID and [ERRPIDR1](ext-errpidr1.md).PART_1 matches bits [11:8] of ERRIIDR.ProductID.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Variant, bits [19:16]

Component major revision.

This field distinguishes product variants or major revisions of the product.

If [ERRPIDR2](ext-errpidr2.md) is implemented, [ERRPIDR2](ext-errpidr2.md).REVISION matches ERRIIDR.Variant.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Revision, bits [15:12]

Component minor revision.

This field distinguishes minor revisions of the product.

If [ERRPIDR3](ext-errpidr3.md) is implemented, [ERRPIDR3](ext-errpidr3.md).REVAND matches ERRIIDR.Revision.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Implementer, bits [11:0]

Contains the JEP106 manufacturer's identification code of the designer of the RAS component.

The code identifies the designer of the component, which might not be the same as the implementer of the device containing the component.

Zero is not a valid JEP106 identification code, meaning a value of zero for ERRIIDR indicates this register is not implemented.

For an implementation designed by Arm, this field reads as `0x43B`.

Bits [11:8] contain the JEP106 bank identifier of the designer minus 1.

Bit 7 is **RES0**.

Bits [6:0] contain bits [6:0] of the JEP106 manufacturer's identification code of the designer.

If ERRPIDR4 is implemented, ERRPIDR4.DES_2 matches bits [11:8] of this field.

If ERRPIDR2 is implemented, ERRPIDR2.DES_1 matches bits [6:4] of this field.

If ERRPIDR1 is implemented, ERRPIDR1.DES_0 matches bits [3:0] of this field.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Accessing ERRIIDR

This section shows the offset of ERRIIDR when FEAT_RASSA_4KB_GRP is implemented. If FEAT_RASSA_16KB_GRP or FEAT_RASSA_64KB_GRP is implemented, see RAS memory-mapped error record groups for the offset of ERRIIDR.

#### ERRIIDR can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| RAS | `0xE10` | ERRIIDR |

Accesses to this register are **RO**.
