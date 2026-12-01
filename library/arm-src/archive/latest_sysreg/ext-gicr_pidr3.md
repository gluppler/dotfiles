# GICR_PIDR3 — Redistributor Peripheral Identification Register 3

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicr_pidr3.html)

Provides information to identify an external Redistributor component.

### Configuration

This register is present only when FEAT_GICR_PIDR is implemented. Otherwise, direct accesses to GICR_PIDR3 are **RES0**.

A copy of this register is provided for each Redistributor.

### Attributes

GICR_PIDR3 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7:4]` | REVAND |
| `[3:0]` | CMOD |

#### Bits [31:8]

Reserved, **RES0**.

#### REVAND, bits [7:4]

Indicates either the revision of the component, or whether the component has been modified.

Where the component has a single 4-bit revision number, the revision number is an incremental value starting at zero for the first revision of the component.

Where the component has separate major and minor revision numbers, the major and minor revision numbers are each incremental values starting at zero for the first revision of the component. For each minor revision of the component, the minor revision number increments monotonically. For each major revision of the component, the major revision number increments monotonically and the minor revision begins again at zero.

For a component with a 12-bit part number with a single 4-bit revision number:

- [GICR_PIDR2](ext-gicr_pidr2.md).REVISION indicates the 4-bit revision number.
- [GICR_PIDR3](ext-gicr_pidr3.md).REVAND indicates component modifications.

For a component with a 12-bit part number with separate major and minor revision numbers:

- [GICR_PIDR2](ext-gicr_pidr2.md).REVISION indicates the 4-bit major revision number.
- [GICR_PIDR3](ext-gicr_pidr3.md).REVAND indicates the 4-bit minor revision number.

For a component with a 16-bit part number:

- [GICR_PIDR2](ext-gicr_pidr2.md).REVISION contains part number bits [3:0].
- [GICR_PIDR3](ext-gicr_pidr3.md).REVAND indicates the 4-bit revision number.

The choice of which style of revision information is used is specific to the designer of the component, and might also be specific to each individual component with a different part number.

Where REVAND indicates component modifications, this indicates modifications such as errata fixes or metal fixes after implementation. Usually this value would be zero unless a modification has been performed. If the field is required for indicating component modifications, Arm recommends that component designers ensure that it can be changed by a metal fix, for example by driving it from registers that reset to zero.

[GICR_PIDR3](ext-gicr_pidr3.md).CMOD might also indicate component modifications.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### CMOD, bits [3:0]

Indicates whether the component has been modified from its original behavior. Examples of modifications include errata fixes or metal fixes after implementation. Usually this value would be zero unless a modification has been performed. If the field is required for indicating component modifications, Arm recommends that component designers ensure that it can be changed by a metal fix, for example by driving it from registers that reset to zero.

A value of `0b0000` means the component is not modified from the original design.

Any other value means the component has been modified in an **IMPLEMENTATION DEFINED** way.

For any two components with the same Unique Component Identifier:

- If the value of the CMOD fields of both components equals zero, the components are identical.
- If the CMOD fields of both components have the same nonzero value, it does not necessarily mean that they have the same modifications.
- If the value of the CMOD field of either of the two components is nonzero, they might not be identical, even though they have the same Unique Component Identifier.

[GICR_PIDR3](ext-gicr_pidr3.md).REVAND might also indicate component modifications.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Accessing GICR_PIDR3

#### GICR_PIDR3 can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Redistributor | RD_base | `0xFFEC` | GICR_PIDR3 |

Accesses to this register are **RO**.
