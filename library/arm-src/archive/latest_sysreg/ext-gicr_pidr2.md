# GICR_PIDR2 — Redistributor Peripheral Identification Register 2

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicr_pidr2.html)

Provides information to identify an external Redistributor component.

### Configuration

This register is present only when FEAT_GICR_PIDR is implemented. Otherwise, direct accesses to GICR_PIDR2 are **RES0**.

A copy of this register is provided for each Redistributor.

### Attributes

GICR_PIDR2 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7:4]` | ArchRev |
| `[3]` | JEDEC |
| `[2:0]` | DES_1 |

#### Bits [31:8]

Reserved, **RES0**.

#### ArchRev, bits [7:4]

Revision field for the GIC architecture. The value of this field depends on the GIC architecture version that applies to the Redistributor.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| ArchRev | Meaning |
| --- | --- |
| 0b0001 | GICv1 |
| 0b0010 | GICv2 |
| 0b0011 | GICv3 |
| 0b0100 | GICv4 |

Access to this field is **RO**.

#### JEDEC, bit [3]

JEDEC-assigned JEP106 implementer code is used.

Reads as `0b1`.

Access to this field is **RO**.

#### DES_1, bits [2:0]

Designer, JEP106 identification code, bits [6:4].

The JEP106 identification and continuation codes are stored as follows:

- [GICR_PIDR1](ext-gicr_pidr1.md).DES_0: JEP106 identification code bits[3:0].
- [GICR_PIDR2](ext-gicr_pidr2.md).DES_1: JEP106 identification code bits[6:4].
- [GICR_PIDR4](ext-gicr_pidr4.md).DES_2: JEP106 continuation code.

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

## Accessing GICR_PIDR2

#### GICR_PIDR2 can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Redistributor | RD_base | `0xFFE8` | GICR_PIDR2 |

Accesses to this register are **RO**.
