# TRCPRGCTLR — Trace Programming Control Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trcprgctlr.html)

Enables the trace unit.

### Configuration

External register TRCPRGCTLR bits [31:0] are architecturally mapped to AArch64 System register [TRCPRGCTLR[31:0]](AArch64-trcprgctlr.md).

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCPRGCTLR are **RES0**.

### Attributes

TRCPRGCTLR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:1]` | RES0 |
| `[0]` | EN |

#### Bits [31:1]

Reserved, **RES0**.

#### EN, bit [0]

Trace unit enable.

| EN | Meaning |
| --- | --- |
| 0b0 | The trace unit is disabled. |
| 0b1 | The trace unit is enabled. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to `'0'`.

## Accessing TRCPRGCTLR

Must be programmed.

#### TRCPRGCTLR can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0x004` | TRCPRGCTLR |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RW**.
