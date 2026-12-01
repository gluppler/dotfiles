# EDPIDR7 — External Debug Peripheral Identification Register 7

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-edpidr7.html)

Provides information to identify an external debug component.

For more information, see 'About the Peripheral identification scheme'.

### Configuration

When FEAT_DoPD is implemented, EDPIDR7 is in the Core power domain. Otherwise, EDPIDR7 is in the Debug power domain.

This register is present only when FEAT_ED_PIDR is implemented. Otherwise, direct accesses to EDPIDR7 are **RES0**.

### Attributes

EDPIDR7 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | RES0 |

#### Bits [31:0]

Reserved, **RES0**.

## Accessing EDPIDR7

#### EDPIDR7 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| Debug | `0xFDC` | EDPIDR7 |

Accessible as follows:

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
