# EDPIDR2 — External Debug Peripheral Identification Register 2

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-edpidr2.html)

Provides information to identify an external debug component.

For more information, see 'About the Peripheral identification scheme'.

### Configuration

When FEAT_DoPD is implemented, EDPIDR2 is in the Core power domain. Otherwise, EDPIDR2 is in the Debug power domain.

This register is present only when FEAT_ED_PIDR is implemented. Otherwise, direct accesses to EDPIDR2 are **RES0**.

### Attributes

EDPIDR2 is a 32-bit register.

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

- [EDPIDR2](ext-edpidr2.md).REVISION indicates the 4-bit revision number.
- [EDPIDR3](ext-edpidr3.md).REVAND indicates component modifications.

For a component with a 12-bit part number with separate major and minor revision numbers:

- [EDPIDR2](ext-edpidr2.md).REVISION indicates the 4-bit major revision number.
- [EDPIDR3](ext-edpidr3.md).REVAND indicates the 4-bit minor revision number.

For a component with a 16-bit part number:

- [EDPIDR2](ext-edpidr2.md).REVISION contains part number bits [3:0].
- [EDPIDR3](ext-edpidr3.md).REVAND indicates the 4-bit revision number.

The choice of which style of revision information is used is specific to the designer of the component, and might also be specific to each individual component with a different part number.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### JEDEC, bit [3]

JEDEC-assigned JEP106 implementer code is used.

Reads as `0b1`.

Access to this field is **RO**.

#### DES_1, bits [2:0]

Designer, JEP106 identification code, bits [6:4].

The JEP106 identification and continuation codes are stored as follows:

- [EDPIDR1](ext-edpidr1.md).DES_0: JEP106 identification code bits[3:0].
- [EDPIDR2](ext-edpidr2.md).DES_1: JEP106 identification code bits[6:4].
- [EDPIDR4](ext-edpidr4.md).DES_2: JEP106 continuation code.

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

## Accessing EDPIDR2

#### EDPIDR2 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| Debug | `0xFE8` | EDPIDR2 |

Accessible as follows:

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
