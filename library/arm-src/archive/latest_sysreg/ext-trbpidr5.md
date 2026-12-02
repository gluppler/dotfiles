# TRBPIDR5 — Peripheral Identification Register 5

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trbpidr5.html)

Provides discovery information about the component.

For additional information, see the CoreSight Architecture Specification.

### Configuration

TRBPIDR5 is in the Core power domain.

This register is present only when FEAT_TRBE_EXT is implemented. Otherwise, direct accesses to TRBPIDR5 are **RES0**.

### Attributes

TRBPIDR5 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | RES0 |

#### Bits [31:0]

Reserved, **RES0**.

## Accessing TRBPIDR5

#### TRBPIDR5 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| TRBE | `0xFD4` | TRBPIDR5 |

Accessible as follows:

- When DoubleLockStatus() or !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
