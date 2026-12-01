# TRCIDR7 — Trace ID Register 7

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trcidr7.html)

Returns the tracing capabilities of the trace unit.

### Configuration

External register TRCIDR7 bits [31:0] are architecturally mapped to AArch64 System register [TRCIDR7[31:0]](AArch64-trcidr7.md).

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCIDR7 are **RES0**.

### Attributes

TRCIDR7 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | RES0 |

#### Bits [31:0]

Reserved, **RES0**.

## Accessing TRCIDR7

#### TRCIDR7 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0x1FC` | TRCIDR7 |

Accessible as follows:

- When OSLockStatus() or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
