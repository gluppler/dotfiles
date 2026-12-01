# TRCITCTRL — Trace Integration Mode Control Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trcitctrl.html)

A component can use TRCITCTRL to dynamically switch between functional mode and integration mode. In integration mode, topology detection is enabled. After switching to integration mode and performing integration tests or topology detection, reset the system to ensure correct behavior of CoreSight and other connected system components.

For additional information, see the CoreSight Architecture Specification.

### Configuration

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCITCTRL are **RES0**.

### Attributes

TRCITCTRL is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:1]` | RES0 |
| `[0]` | IME |

#### Bits [31:1]

Reserved, **RES0**.

#### IME, bit [0] when topology detection or integration functionality is implemented

Integration Mode Enable.

| IME | Meaning |
| --- | --- |
| 0b0 | Component functional mode. |
| 0b1 | Component integration mode. Support for topology detection and integration testing is enabled. |

#### Otherwise

Reserved, **RES0**.

## Accessing TRCITCTRL

External debugger accesses to this register are **IMPLEMENTATION DEFINED** when the trace unit is not in the Idle state.

#### TRCITCTRL can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0xF00` | TRCITCTRL |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RW**.
