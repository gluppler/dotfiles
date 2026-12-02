# ERRPIDR3 — Peripheral Identification Register 3

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-errpidr3.html)

Provides discovery information about the component.

### Configuration

Implementation of this register is **OPTIONAL**.

ERRPIDR3 is implemented only as part of a memory-mapped group of error records.

### Attributes

ERRPIDR3 is a 32-bit register.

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

- [ERRPIDR2](ext-errpidr2.md).REVISION indicates the 4-bit revision number.
- [ERRPIDR3](ext-errpidr3.md).REVAND indicates component modifications.

For a component with a 12-bit part number with separate major and minor revision numbers:

- [ERRPIDR2](ext-errpidr2.md).REVISION indicates the 4-bit major revision number.
- [ERRPIDR3](ext-errpidr3.md).REVAND indicates the 4-bit minor revision number.

For a component with a 16-bit part number:

- [ERRPIDR2](ext-errpidr2.md).REVISION contains part number bits [3:0].
- [ERRPIDR3](ext-errpidr3.md).REVAND indicates the 4-bit revision number.

The choice of which style of revision information is used is specific to the designer of the component, and might also be specific to each individual component with a different part number.

Where REVAND indicates component modifications, this indicates modifications such as errata fixes or metal fixes after implementation. Usually this value would be zero unless a modification has been performed. If the field is required for indicating component modifications, Arm recommends that component designers ensure that it can be changed by a metal fix, for example by driving it from registers that reset to zero.

[ERRPIDR3](ext-errpidr3.md).CMOD might also indicate component modifications.

Previous versions of this specification named this field REVISION when the component uses a 16-bit part number.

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

[ERRPIDR3](ext-errpidr3.md).REVAND might also indicate component modifications.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Accessing ERRPIDR3

This section shows the offset of ERRPIDR3 when FEAT_RASSA_4KB_GRP is implemented. If FEAT_RASSA_16KB_GRP or FEAT_RASSA_64KB_GRP is implemented, see RAS memory-mapped error record groups for the offset of ERRPIDR3.

#### ERRPIDR3 can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| RAS | `0xFEC` | ERRPIDR3 |

Accesses to this register are **RO**.
