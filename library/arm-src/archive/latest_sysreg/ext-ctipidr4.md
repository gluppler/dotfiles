# CTIPIDR4 — CTI Peripheral Identification Register 4

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-ctipidr4.html)

Provides information to identify a CTI component.

For more information, see 'About the Peripheral identification scheme'.

### Configuration

CTIPIDR4 is in the Debug power domain.

This register is present only when FEAT_CTI_PIDR is implemented. Otherwise, direct accesses to CTIPIDR4 are **RES0**.

### Attributes

CTIPIDR4 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7:4]` | SIZE |
| `[3:0]` | DES_2 |

#### Bits [31:8]

Reserved, **RES0**.

#### SIZE, bits [7:4]

Size of the component. Log<sub>2</sub> of the number of 4KB pages from the start of the component to the end of the component ID registers.

Reads as `0b0000`.

Access to this field is **RO**.

#### DES_2, bits [3:0]

Designer, JEP106 continuation code.

The JEP106 identification and continuation codes are stored as follows:

- [CTIPIDR1](ext-ctipidr1.md).DES_0: JEP106 identification code bits[3:0].
- [CTIPIDR2](ext-ctipidr2.md).DES_1: JEP106 identification code bits[6:4].
- [CTIPIDR4](ext-ctipidr4.md).DES_2: JEP106 continuation code.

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

## Accessing CTIPIDR4

#### CTIPIDR4 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| CTI | `0xFD0` | CTIPIDR4 |

Accesses to this register are **RO**.
