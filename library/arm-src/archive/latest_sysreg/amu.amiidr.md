# AMIIDR — Activity Monitors Implementation Identification Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/amu.amiidr.html)

Defines the implementer and revisions of the AMU.

### Configuration

It is **IMPLEMENTATION DEFINED** whether AMIIDR is implemented in the Core power domain or in the Debug power domain.

This register is present only when FEAT_AMUv1 is implemented and FEAT_AMU_EXT is implemented. Otherwise, direct accesses to AMIIDR are **RES0**.

### Attributes

AMIIDR is a:

- 64-bit register when FEAT_AMU_EXT64 is implemented
- 32-bit register otherwise

This register is part of the [AMU](amu.md) block.

## Field descriptions

### When FEAT_AMU_EXT64 is implemented:

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:20]` | ProductID |
| `[19:16]` | Variant |
| `[15:12]` | Revision |
| `[11:0]` | Implementer |

#### Bits [63:32]

Reserved, **RES0**.

#### ProductID, bits [31:20]

Part number of the AMU, bits [11:0]. The part number is selected by the designer of the component.

Matches the part number represented in the Peripheral ID registers AMPIDRn, if those registers are present.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Variant, bits [19:16]

Component major revision.

Defines either a variant of the component defined by AMIIDR.ProductID, or the major revision of the component. When defining a major revision, AMIIDR.Variant and AMIIDR.Revision together form the revision number of the component, with this field being the most significant part. When a component is changed, AMIIDR.Variant or AMIIDR.Revision is increased to ensure that software can differentiate between different revisions of the component. If this field is increased, AMIIDR.Revision should be set to `0b0000`.

Arm recommends this field matches the [AMPIDR2](amu.ampidr2.md).REVISION field, if present.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Revision, bits [15:12]

Component minor revision.

AMIIDR.Variant and AMIIDR.Revision together form the revision number of the component, with this field being the least significant part. When a component is changed, AMIIDR.Variant or AMIIDR.Revision is increased to ensure that software can differentiate between different revisions of the component. If AMIIDR.Variant field is increased, this field should be set to `0b0000`, otherwise the value in this field should be increased.

Arm recommends this field matches the [AMPIDR3](amu.ampidr3.md).REVAND field, if present.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Implementer, bits [11:0]

Contains the JEP106 manufacturer's identification code of the designer of the AMU.

The code identifies the designer of the component, which might not be the same as the implementer of the device containing the component.

Zero is not a valid JEP106 identification code, meaning a value of zero for AMIIDR indicates this register is not implemented.

For an implementation designed by Arm, this field reads as `0x43B`.

Bits [11:8] contain the JEP106 bank identifier of the designer minus 1.

Bit 7 is **RES0**.

Bits [6:0] contain bits [6:0] of the JEP106 manufacturer's identification code of the designer.

If [AMPIDR4](amu.ampidr4.md) is implemented, [AMPIDR4](amu.ampidr4.md).DES_2 matches bits [11:8] of this field.

If [AMPIDR2](amu.ampidr2.md) is implemented, [AMPIDR2](amu.ampidr2.md).DES_1 matches bits [6:4] of this field.

If [AMPIDR1](amu.ampidr1.md) is implemented, [AMPIDR1](amu.ampidr1.md).DES_0 matches bits [3:0] of this field.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

### Otherwise:

| Bits | Field |
| --- | --- |
| `[31:20]` | ProductID |
| `[19:16]` | Variant |
| `[15:12]` | Revision |
| `[11:0]` | Implementer |

#### ProductID, bits [31:20]

Part number of the AMU, bits [11:0]. The part number is selected by the designer of the component.

Matches the part number represented in the Peripheral ID registers AMPIDRn, if those registers are present.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Variant, bits [19:16]

Component major revision.

Defines either a variant of the component defined by AMIIDR.ProductID, or the major revision of the component. When defining a major revision, AMIIDR.Variant and AMIIDR.Revision together form the revision number of the component, with this field being the most significant part. When a component is changed, AMIIDR.Variant or AMIIDR.Revision is increased to ensure that software can differentiate between different revisions of the component. If this field is increased, AMIIDR.Revision should be set to `0b0000`.

Arm recommends this field matches the [AMPIDR2](amu.ampidr2.md).REVISION field, if present.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Revision, bits [15:12]

Component minor revision.

AMIIDR.Variant and AMIIDR.Revision together form the revision number of the component, with this field being the least significant part. When a component is changed, AMIIDR.Variant or AMIIDR.Revision is increased to ensure that software can differentiate between different revisions of the component. If AMIIDR.Variant field is increased, this field should be set to `0b0000`, otherwise the value in this field should be increased.

Arm recommends this field matches the [AMPIDR3](amu.ampidr3.md).REVAND field, if present.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Implementer, bits [11:0]

Contains the JEP106 manufacturer's identification code of the designer of the AMU.

The code identifies the designer of the component, which might not be the same as the implementer of the device containing the component.

Zero is not a valid JEP106 identification code, meaning a value of zero for AMIIDR indicates this register is not implemented.

For an implementation designed by Arm, this field reads as `0x43B`.

Bits [11:8] contain the JEP106 bank identifier of the designer minus 1.

Bit 7 is **RES0**.

Bits [6:0] contain bits [6:0] of the JEP106 manufacturer's identification code of the designer.

If [AMPIDR4](amu.ampidr4.md) is implemented, [AMPIDR4](amu.ampidr4.md).DES_2 matches bits [11:8] of this field.

If [AMPIDR2](amu.ampidr2.md) is implemented, [AMPIDR2](amu.ampidr2.md).DES_1 matches bits [6:4] of this field.

If [AMPIDR1](amu.ampidr1.md) is implemented, [AMPIDR1](amu.ampidr1.md).DES_0 matches bits [3:0] of this field.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings:

#### When FEAT_AMU_EXT64 is implemented

Accessible at offset `0xE08` from AMU

- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Secure, and AMROOTCR().RA IN {'001', '000'}, accesses to this register are **RAZ/WI**.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Realm, and AMROOTCR().RA IN {'010', '000'}, accesses to this register are **RAZ/WI**.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMROOTCR().RA != '011', accesses to this register are **RAZ/WI**.
- When FEAT_RME is not implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMSCR().NSRA == '0', accesses to this register are **RAZ/WI**.
- Otherwise, accesses to this register are **RO**.

#### When FEAT_AMU_EXT32 is implemented

Accessible at offset `0xE08` from AMU

- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Secure, and AMROOTCR().RA IN {'001', '000'}, accesses to this register are **RAZ/WI**.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Realm, and AMROOTCR().RA IN {'010', '000'}, accesses to this register are **RAZ/WI**.
- When FEAT_RME is implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMROOTCR().RA != '011', accesses to this register are **RAZ/WI**.
- When FEAT_RME is not implemented, FEAT_AMU_EXTACR is implemented, an access is Non-secure, and AMSCR().NSRA == '0', accesses to this register are **RAZ/WI**.
- Otherwise, accesses to this register are **RO**.
