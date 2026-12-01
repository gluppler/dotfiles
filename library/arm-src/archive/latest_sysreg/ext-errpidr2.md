# ERRPIDR2 — Peripheral Identification Register 2

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-errpidr2.html)

Provides discovery information about the component.

### Configuration

Implementation of this register is **OPTIONAL**.

ERRPIDR2 is implemented only as part of a memory-mapped group of error records.

### Attributes

ERRPIDR2 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7:4]` | REVISION |
| `[3]` | JEDEC |
| `[2:0]` | DES_1 |

#### Bits [31:8]

Reserved, **RES0**.

#### REVISION, bits [7:4]

Indicates either the revision of the component, or a portion of the part number of the component.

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

Previous versions of this specification named this field PART_2 when the component uses a 16-bit part number.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### JEDEC, bit [3]

JEDEC-assigned JEP106 implementer code is used.

Reads as `0b1`.

Access to this field is **RO**.

#### DES_1, bits [2:0]

Designer, JEP106 identification code, bits [6:4].

The JEP106 identification and continuation codes are stored as follows:

- [ERRPIDR1](ext-errpidr1.md).DES_0: JEP106 identification code bits[3:0].
- [ERRPIDR2](ext-errpidr2.md).DES_1: JEP106 identification code bits[6:4].
- [ERRPIDR4](ext-errpidr4.md).DES_2: JEP106 continuation code.

These codes indicate the designer of the component and not the implementer, except where the two are the same. To obtain a number, or to see the assignment of these codes, contact JEDEC http://www.jedec.org.

A JEP106 identification and continuation code takes the following form:

- A sequence of zero or more numbers, all having the value `0x7F`.
- A following 8-bit number, that is not `0x7F`, and where bit[7] is an odd parity bit.

The parity bit in the JEP106 identification code is not included.

> For example, Arm Limited is assigned the code `0x7F` `0x7F` `0x7F` `0x7F` `0x3B`.
>
> - The continuation code is the number of times `0x7F` appears before the final number. For example, a component designed by Arm Limited has the code `0x4`.
> - The identification code is bits[6:0] of the final number. For example, a component designed by Arm Limited has the code `0x3B`.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Accessing ERRPIDR2

This section shows the offset of ERRPIDR2 when FEAT_RASSA_4KB_GRP is implemented. If FEAT_RASSA_16KB_GRP or FEAT_RASSA_64KB_GRP is implemented, see RAS memory-mapped error record groups for the offset of ERRPIDR2.

#### ERRPIDR2 can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| RAS | `0xFE8` | ERRPIDR2 |

Accesses to this register are **RO**.
