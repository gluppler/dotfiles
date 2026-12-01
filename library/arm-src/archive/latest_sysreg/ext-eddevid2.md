# EDDEVID2 — External Debug Device ID register 2

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-eddevid2.html)

Reserved for future descriptions of features of the debug implementation.

### Configuration

When FEAT_DoPD is implemented, EDDEVID2 is in the Core power domain. Otherwise, EDDEVID2 is in the Debug power domain.

### Attributes

EDDEVID2 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | RES0 |

#### Bits [31:0]

Reserved, **RES0**.

## Accessing EDDEVID2

#### EDDEVID2 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| Debug | `0xFC0` | EDDEVID2 |

Accessible as follows:

- When FEAT_DoPD is implemented and !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
