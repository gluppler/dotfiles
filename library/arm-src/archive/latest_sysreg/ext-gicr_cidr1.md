# GICR_CIDR1 — Redistributor Component Identification Register 1

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicr_cidr1.html)

Provides information to identify an external Redistributor component.

### Configuration

This register is present only when FEAT_GICR_PIDR is implemented. Otherwise, direct accesses to GICR_CIDR1 are **RES0**.

A copy of this register is provided for each Redistributor.

### Attributes

GICR_CIDR1 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7:4]` | CLASS |
| `[3:0]` | PRMBL_1 |

#### Bits [31:8]

Reserved, **RES0**.

#### CLASS, bits [7:4]

Component class.

| CLASS | Meaning |
| --- | --- |
| 0b1111 | System component. |

Other values are defined by the CoreSight Architecture.

This field reads as `0xF`.

Access to this field is **RO**.

#### PRMBL_1, bits [3:0]

Preamble.

Reads as `0b0000`.

Access to this field is **RO**.

## Accessing GICR_CIDR1

#### GICR_CIDR1 can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Redistributor | RD_base | `0xFFF4` | GICR_CIDR1 |

Accesses to this register are **RO**.
