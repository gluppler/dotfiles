# GICR_CIDR2 — Redistributor Component Identification Register 2

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicr_cidr2.html)

Provides information to identify an external Redistributor component.

### Configuration

This register is present only when FEAT_GICR_PIDR is implemented. Otherwise, direct accesses to GICR_CIDR2 are **RES0**.

A copy of this register is provided for each Redistributor.

### Attributes

GICR_CIDR2 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7:0]` | PRMBL_2 |

#### Bits [31:8]

Reserved, **RES0**.

#### PRMBL_2, bits [7:0]

Preamble.

Reads as `0x05`.

Access to this field is **RO**.

## Accessing GICR_CIDR2

#### GICR_CIDR2 can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Redistributor | RD_base | `0xFFF8` | GICR_CIDR2 |

Accesses to this register are **RO**.
