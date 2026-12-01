# IRS_IIDR — IRS Implementer Identification Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/irs_config_frame.irs_iidr.html)

IRS Implementer Identification Register. Provides information about the implementation and implementer of the GIC, and architecture version supported.

### Configuration

This register is present only when FEAT_GICv5_EXT is implemented. Otherwise, direct accesses to IRS_IIDR are **RES0**.

### Attributes

IRS_IIDR is a 32-bit register.

This register is part of the [IRS_CONFIG_FRAME](irs_config_frame.md) block.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:20]` | ProductID |
| `[19:16]` | Variant |
| `[15:12]` | Revision |
| `[11:0]` | Implementer |

#### ProductID, bits [31:20]

**IMPLEMENTATION DEFINED** value identifying the GIC part

When the IRS_PIDR0-IRS_PIDR1 registers are present, Arm expects that the IRS_PIDR0.PART_0 and IRS_PIDR1.PART_1 fields match the value of IRS_IIDR.ProductID.

If required, however, an implementation is permitted to provide values for the IRS_PIDR0.PART_0 and IRS_PIDR1.PART_1 fields that do not match the value of IRS_IIDR.ProductID

#### Variant, bits [19:16]

**IMPLEMENTATION DEFINED** value used to distinguish product variants, or major revisions of the product

#### Revision, bits [15:12]

**IMPLEMENTATION DEFINED** value used to distinguish minor revisions of the product

#### Implementer, bits [11:0]

Contains the JEP106 code of the company that implemented the GIC

For an Arm implementation, the JEP106 code is `0x43B`

When the CoreSight ID registers are implemented, Arm expects that the JEP106 identification code in the IRS_PIDR1-IRS_PIDR4 registers matches that reported in IRS_IIDR.

## Access Instructions

Accesses to this register use the following encodings:

Accessible at offset `0x0040` from IRS_CONFIG_FRAME

Accesses to this register are **RO**.
