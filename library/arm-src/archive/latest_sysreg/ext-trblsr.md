# TRBLSR — Lock Status Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trblsr.html)

Indicates the Software Lock is not implemented.

For additional information, see the CoreSight Architecture Specification.

### Configuration

TRBLSR is in the Core power domain.

This register is present only when FEAT_TRBE_EXT is implemented. Otherwise, direct accesses to TRBLSR are **RES0**.

### Attributes

TRBLSR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:3]` | RES0 |
| `[2]` | RAZ |
| `[1]` | RAZ |
| `[0]` | SLI |

#### Bits [31:3]

Reserved, **RES0**.

#### Bit [2]

Reserved, RAZ.

Not thirty-two bit. Describes the size of the [TRBLAR](ext-trblar.md) register.

This field reads-as-zero.

#### Bit [1]

Reserved, RAZ.

#### SLI, bit [0]

Indicates the Software Lock is not implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SLI | Meaning |
| --- | --- |
| 0b0 | Software Lock is not implemented. Writes to the [TRBLAR](ext-trblar.md) are ignored. |
| 0b1 | Software Lock is implemented. |

Access to this field is **RAZ/WI**.

## Accessing TRBLSR

#### TRBLSR can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| TRBE | `0xFB4` | TRBLSR |

Accessible as follows:

- When DoubleLockStatus() or !IsCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
