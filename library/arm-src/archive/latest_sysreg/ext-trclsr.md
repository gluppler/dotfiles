# TRCLSR — Trace Lock Status Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trclsr.html)

Indicates whether the Software Lock is implemented, and the current status of the Software Lock.

For additional information, see the CoreSight Architecture Specification.

### Configuration

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCLSR are **RES0**.

### Attributes

TRCLSR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:3]` | RES0 |
| `[2]` | nTT |
| `[1]` | SLK |
| `[0]` | SLI |

#### Bits [31:3]

Reserved, **RES0**.

#### nTT, bit [2]

Software lock size.

Reads as `0b0`.

Access to this field is **RO**.

#### SLK, bit [1]

The current Software Lock status.

| SLK | Meaning |
| --- | --- |
| 0b0 | Software Lock is unlocked. |
| 0b1 | Software Lock is locked. Writes to the other registers in this component, except for the [TRCLAR](ext-trclar.md), are ignored. |

When FEAT_ETE is implemented, the only permitted value is 0.

#### SLI, bit [0]

Indicates whether the Software Lock is implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SLI | Meaning |
| --- | --- |
| 0b0 | Software Lock is not implemented. Writes to the [TRCLAR](ext-trclar.md) are ignored. |
| 0b1 | Software Lock is implemented. |

When FEAT_ETE is implemented, the only permitted value is 0.

Access to this field is **RO**.

## Accessing TRCLSR

External debugger accesses to this register are unaffected by the OS Lock.

#### TRCLSR can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0xFB4` | TRCLSR |

Accessible as follows:

- When !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
