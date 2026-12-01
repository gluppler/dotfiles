# GICR_PIDR7 — Redistributor Peripheral Identification Register 7

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicr_pidr7.html)

Provides information to identify an external Redistributor component.

### Configuration

This register is present only when FEAT_GICR_PIDR is implemented. Otherwise, direct accesses to GICR_PIDR7 are **RES0**.

A copy of this register is provided for each Redistributor.

### Attributes

GICR_PIDR7 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | RES0 |

#### Bits [31:0]

Reserved, **RES0**.

## Accessing GICR_PIDR7

#### GICR_PIDR7 can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Redistributor | RD_base | `0xFFDC` | GICR_PIDR7 |

Accesses to this register are **RO**.
