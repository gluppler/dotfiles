# EDPIDR1 — External Debug Peripheral Identification Register 1

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-edpidr1.html)

Provides information to identify an external debug component.

For more information, see 'About the Peripheral identification scheme'.

### Configuration

When FEAT_DoPD is implemented, EDPIDR1 is in the Core power domain. Otherwise, EDPIDR1 is in the Debug power domain.

This register is present only when FEAT_ED_PIDR is implemented. Otherwise, direct accesses to EDPIDR1 are **RES0**.

### Attributes

EDPIDR1 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7:4]` | DES_0 |
| `[3:0]` | PART_1 |

#### Bits [31:8]

Reserved, **RES0**.

#### DES_0, bits [7:4]

Designer, JEP106 identification code, bits [3:0].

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

#### PART_1, bits [3:0]

Part number, which is selected by the designer of the component and stored as follows:

- For a component with a 12-bit part number:
  - [EDPIDR1](ext-edpidr1.md).PART_1 contains part number bits [11:8].
  - [EDPIDR0](ext-edpidr0.md).PART_0 contains part number bits [7:0].
- For a component with a 16-bit part number:
  - [EDPIDR1](ext-edpidr1.md).PART_1 contains part number bits [15:12].
  - [EDPIDR0](ext-edpidr0.md).PART_0 contains part number bits [11:4].
  - [EDPIDR2](ext-edpidr2.md).REVISION contains part number bits [3:0].

When a 12-bit part number is used, [EDPIDR2](ext-edpidr2.md).REVISION indicates revision information.

The choice of using a 12-bit part number or 16-bit part number is specific to the designer of the component.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

## Accessing EDPIDR1

#### EDPIDR1 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| Debug | `0xFE4` | EDPIDR1 |

Accessible as follows:

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
