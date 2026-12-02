# ERRPIDR4 — Peripheral Identification Register 4

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-errpidr4.html)

Provides discovery information about the component.

### Configuration

Implementation of this register is **OPTIONAL**.

ERRPIDR4 is implemented only as part of a memory-mapped group of error records.

### Attributes

ERRPIDR4 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7:4]` | SIZE |
| `[3:0]` | DES_2 |

#### Bits [31:8]

Reserved, **RES0**.

#### SIZE, bits [7:4] when RAS System Architecture v2 is implemented

Size of the component.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SIZE | Meaning |
| --- | --- |
| 0b0000 | FEAT_RASSA_4KB_GRP is implemented. |
| 0b0010 | FEAT_RASSA_16KB_GRP is implemented. |
| 0b0100 | FEAT_RASSA_64KB_GRP is implemented. |

All other values are reserved.

Access to this field is **RO**.

#### Otherwise

Size of the component.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SIZE | Meaning |
| --- | --- |
| 0b0000 | One of the following is true:<br>• The component uses a single 4KB block.<br>• The component uses an **IMPLEMENTATION DEFINED** number of 4KB blocks. |
| 0b0001..0b1111 | The component occupies 2<sup>ERRPIDR4.SIZE</sup> 4KB blocks. |

Access to this field is **RO**.

#### DES_2, bits [3:0]

Designer, JEP106 continuation code.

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

## Accessing ERRPIDR4

This section shows the offset of ERRPIDR4 when FEAT_RASSA_4KB_GRP is implemented. If FEAT_RASSA_16KB_GRP or FEAT_RASSA_64KB_GRP is implemented, see RAS memory-mapped error record groups for the offset of ERRPIDR4.

#### ERRPIDR4 can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| RAS | `0xFD0` | ERRPIDR4 |

Accesses to this register are **RO**.
