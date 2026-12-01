# PMIIDR — Performance Monitors Implementation Identification Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/pmu.pmiidr.html)

Provides discovery information about the Performance Monitor component.

### Configuration

This register is present only when (FEAT_PMUv3_EXT32 is implemented and an implementation implements PMIIDR) or FEAT_PMUv3_EXT64 is implemented. Otherwise, direct accesses to PMIIDR are **RES0**.

### Attributes

PMIIDR is a:

- 64-bit register when FEAT_PMUv3_EXT64 is implemented
- 32-bit register otherwise

This register is part of the [PMU](pmu.md) block.

## Field descriptions

### When FEAT_PMUv3_EXT64 is implemented:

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

Part number, bits [11:0]. The part number is selected by the designer of the component.

Matches the part number represented in the Peripheral ID registers PMPIDRn, if those registers are present.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Variant, bits [19:16]

Component major revision.

Defines either a variant of the component defined by PMIIDR.ProductID, or the major revision of the component.

When defining a major revision, PMIIDR.Variant and PMIIDR.Revision together form the revision number of the component, with this field being the most significant part.

When a component is changed, PMIIDR.Variant or PMIIDR.Revision is increased to ensure that software can differentiate between different revisions of the component. If this field is increased, PMIIDR.Revision should be set to `0b0000`.

Arm recommends this field matches the [PMPIDR2](pmu.pmpidr2.md).REVISION field, if present.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Revision, bits [15:12]

Component minor revision.

PMIIDR.Variant and PMIIDR.Revision together form the revision number of the component, with this field being the least significant part.

When a component is changed, PMIIDR.Variant or PMIIDR.Revision is increased to ensure that software can differentiate between different revisions of the component. If PMIIDR.Variant field is increased, this field should be set to `0b0000`, otherwise the value in this field should be increased.

Arm recommends this field matches the [PMPIDR3](pmu.pmpidr3.md).REVAND field, if present.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Implementer, bits [11:0]

Contains the JEP106 manufacturer's identification code of the designer of the PMU.

The code identifies the designer of the component, which might not be the same as the implementer of the device containing the component.

Zero is not a valid JEP106 identification code, meaning a value of zero for PMIIDR indicates this register is not implemented.

For an implementation designed by Arm, this field reads as `0x43B`.

Bits [11:8] contain the JEP106 bank identifier of the designer minus 1.

Bit 7 is **RES0**.

Bits [6:0] contain bits [6:0] of the JEP106 manufacturer's identification code of the designer.

If [PMPIDR4](pmu.pmpidr4.md) is implemented, [PMPIDR4](pmu.pmpidr4.md).DES_2 matches bits [11:8] of this field.

If [PMPIDR2](pmu.pmpidr2.md) is implemented, [PMPIDR2](pmu.pmpidr2.md).DES_1 matches bits [6:4] of this field.

If [PMPIDR1](pmu.pmpidr1.md) is implemented, [PMPIDR1](pmu.pmpidr1.md).DES_0 matches bits [3:0] of this field.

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

Part number, bits [11:0]. The part number is selected by the designer of the component.

Matches the part number represented in the Peripheral ID registers PMPIDRn, if those registers are present.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Variant, bits [19:16]

Component major revision.

Defines either a variant of the component defined by PMIIDR.ProductID, or the major revision of the component.

When defining a major revision, PMIIDR.Variant and PMIIDR.Revision together form the revision number of the component, with this field being the most significant part.

When a component is changed, PMIIDR.Variant or PMIIDR.Revision is increased to ensure that software can differentiate between different revisions of the component. If this field is increased, PMIIDR.Revision should be set to `0b0000`.

Arm recommends this field matches the [PMPIDR2](pmu.pmpidr2.md).REVISION field, if present.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Revision, bits [15:12]

Component minor revision.

PMIIDR.Variant and PMIIDR.Revision together form the revision number of the component, with this field being the least significant part.

When a component is changed, PMIIDR.Variant or PMIIDR.Revision is increased to ensure that software can differentiate between different revisions of the component. If PMIIDR.Variant field is increased, this field should be set to `0b0000`, otherwise the value in this field should be increased.

Arm recommends this field matches the [PMPIDR3](pmu.pmpidr3.md).REVAND field, if present.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Implementer, bits [11:0]

Contains the JEP106 manufacturer's identification code of the designer of the PMU.

The code identifies the designer of the component, which might not be the same as the implementer of the device containing the component.

Zero is not a valid JEP106 identification code, meaning a value of zero for PMIIDR indicates this register is not implemented.

For an implementation designed by Arm, this field reads as `0x43B`.

Bits [11:8] contain the JEP106 bank identifier of the designer minus 1.

Bit 7 is **RES0**.

Bits [6:0] contain bits [6:0] of the JEP106 manufacturer's identification code of the designer.

If [PMPIDR4](pmu.pmpidr4.md) is implemented, [PMPIDR4](pmu.pmpidr4.md).DES_2 matches bits [11:8] of this field.

If [PMPIDR2](pmu.pmpidr2.md) is implemented, [PMPIDR2](pmu.pmpidr2.md).DES_1 matches bits [6:4] of this field.

If [PMPIDR1](pmu.pmpidr1.md) is implemented, [PMPIDR1](pmu.pmpidr1.md).DES_0 matches bits [3:0] of this field.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Access Instructions

Accesses to this register use the following encodings:

#### When FEAT_PMUv3_EXT is implemented

Accessible at offset `0xE08` from PMU

- When DoubleLockStatus(), or !IsCorePowered(), or !AllowExternalPMUAccess(addrdesc), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == '0') and OSLockStatus(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
