# GICV_IIDR — Virtual Machine CPU Interface Identification Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicv_iidr.html)

Provides information about the implementer and revision of the virtual CPU interface.

### Configuration

This register is present only when FEAT_GICv3_LEGACY is implemented and EL2 is implemented. Otherwise, direct accesses to GICV_IIDR are **RES0**.

This register is available in all configurations of the GIC. If the GIC implementation supports two Security states this register is Common.

### Attributes

GICV_IIDR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:20]` | ProductID |
| `[19:16]` | Architecture_version |
| `[15:12]` | Revision |
| `[11:0]` | Implementer |

#### ProductID, bits [31:20]

Product Identifier.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Architecture_version, bits [19:16]

The version of the GIC architecture that is implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| Architecture_version | Meaning |
| --- | --- |
| 0b0001 | GICv1. |
| 0b0010 | GICv2. |
| 0b0011 | GICv3 memory-mapped interface supported. Support for the System register interface is discoverable from PE registers ID_PFR1 and ID_AA64PFR0_EL1. |
| 0b0100 | GICv4 memory-mapped interface supported. Support for the System register interface is discoverable from PE registers ID_PFR1 and ID_AA64PFR0_EL1. |

Other values are reserved.

Access to this field is **RO**.

#### Revision, bits [15:12]

Revision number for the CPU interface.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Implementer, bits [11:0]

Contains the JEP106 manufacturer's identification code of the designer of the CPU interface.

The code identifies the designer of the component, which might not be the same as the implementer of the device containing the component.

Zero is not a valid JEP106 identification code, meaning a value of zero for GICV_IIDR indicates this register is not implemented.

For an implementation designed by Arm, this field reads as `0x43B`.

Bits [11:8] contain the JEP106 bank identifier of the designer minus 1.

Bit 7 is **RES0**.

Bits [6:0] contain bits [6:0] of the JEP106 manufacturer's identification code of the designer.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Accessing GICV_IIDR

#### GICV_IIDR can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| GIC Virtual CPU interface | `0x00FC` | GICV_IIDR |

Accessible as follows:

- When GICD_CTLR.DS == '0', accesses to this register are **RO**.
- When an access is Secure, accesses to this register are **RO**.
- When an access is Non-secure, accesses to this register are **RO**.
