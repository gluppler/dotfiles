# EDPIDR5 — External Debug Peripheral Identification Register 5

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-edpidr5.html)

Provides information to identify an external debug component.

For more information, see 'About the Peripheral identification scheme'.

### Configuration

When FEAT_DoPD is implemented, EDPIDR5 is in the Core power domain. Otherwise, EDPIDR5 is in the Debug power domain.

This register is present only when FEAT_ED_PIDR is implemented. Otherwise, direct accesses to EDPIDR5 are **RES0**.

### Attributes

EDPIDR5 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | RES0 |

#### Bits [31:0]

Reserved, **RES0**.

## Accessing EDPIDR5

#### EDPIDR5 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| Debug | `0xFD4` | EDPIDR5 |

Accessible as follows:

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
