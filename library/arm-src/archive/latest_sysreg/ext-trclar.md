# TRCLAR — Trace Lock Access Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trclar.html)

Used to lock and unlock the Software Lock.

> ETE does not implement the Software Lock.

For additional information, see the CoreSight Architecture Specification.

### Configuration

This register is present only when FEAT_ETE is implemented, FEAT_TRC_EXT is implemented, and ETE Software Lock is implemented. Otherwise, direct accesses to TRCLAR are **RES0**.

### Attributes

TRCLAR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | KEY |

#### KEY, bits [31:0] when ETE Software Lock is implemented

Software Lock Key.

A value of `0xC5ACCE55` unlocks the Software Lock.

Any other value locks the Software Lock.

#### Otherwise

Reserved, **RES0**.

## Accessing TRCLAR

External debugger accesses to this register are unaffected by the OS Lock.

#### TRCLAR can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0xFB0` | TRCLAR |

Accessible as follows:

- When !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **WO**.
