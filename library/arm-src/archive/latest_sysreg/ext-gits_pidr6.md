# GITS_PIDR6 — ITS Peripheral Identification Register 6

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-gits_pidr6.html)

Provides information to identify an external ITS component.

### Configuration

This register is present only when FEAT_GITS_PIDR is implemented. Otherwise, direct accesses to GITS_PIDR6 are **RES0**.

A copy of this register is provided for each ITS.

### Attributes

GITS_PIDR6 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | RES0 |

#### Bits [31:0]

Reserved, **RES0**.

## Accessing GITS_PIDR6

#### GITS_PIDR6 can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| GIC ITS | `0xFFD8` | GITS_PIDR6 |

Accesses to this register are **RO**.
