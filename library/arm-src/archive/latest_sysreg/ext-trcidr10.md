# TRCIDR10 — Trace ID Register 10

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trcidr10.html)

Returns the tracing capabilities of the trace unit.

### Configuration

External register TRCIDR10 bits [31:0] are architecturally mapped to AArch64 System register [TRCIDR10[31:0]](AArch64-trcidr10.md).

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCIDR10 are **RES0**.

### Attributes

TRCIDR10 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | NUMP1KEY |

#### NUMP1KEY, bits [31:0] when TRCIDR0.TRCDATA != '00'

Indicates the number of P1 right-hand keys. Data tracing is not implemented in ETE and this field is reserved for other trace architectures. Allocated in other trace architectures.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

## Accessing TRCIDR10

#### TRCIDR10 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0x188` | TRCIDR10 |

Accessible as follows:

- When OSLockStatus() or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
