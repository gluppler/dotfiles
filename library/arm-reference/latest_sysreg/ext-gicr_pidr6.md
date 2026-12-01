# GICR_PIDR6 — Redistributor Peripheral Identification Register 6

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicr_pidr6.html)

Provides information to identify an external Redistributor component.

### Configuration

This register is present only when FEAT_GICR_PIDR is implemented. Otherwise, direct accesses to GICR_PIDR6 are **RES0**.

A copy of this register is provided for each Redistributor.

### Attributes

GICR_PIDR6 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | RES0 |

#### Bits [31:0]

Reserved, **RES0**.

## Accessing GICR_PIDR6

#### GICR_PIDR6 can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Redistributor | RD_base | `0xFFD8` | GICR_PIDR6 |

Accesses to this register are **RO**.
