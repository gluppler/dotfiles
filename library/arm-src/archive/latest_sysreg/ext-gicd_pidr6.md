# GICD_PIDR6 — Distributor Peripheral Identification Register 6

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gicd_pidr6.html)

Provides information to identify an external Distributor component.

### Configuration

This register is present only when FEAT_GICD_PIDR is implemented. Otherwise, direct accesses to GICD_PIDR6 are **RES0**.

A copy of this register is provided for each Distributor.

### Attributes

GICD_PIDR6 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | RES0 |

#### Bits [31:0]

Reserved, **RES0**.

## Accessing GICD_PIDR6

#### GICD_PIDR6 can be accessed through the memory-mapped interfaces

| Component | Frame | Offset | Instance |
| --- | --- | --- | --- |
| GIC Distributor | Dist_base | `0xFFD8` | GICD_PIDR6 |

Accesses to this register are **RO**.
