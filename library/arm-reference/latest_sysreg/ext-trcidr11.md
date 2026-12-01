# TRCIDR11 — Trace ID Register 11

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trcidr11.html)

Returns the tracing capabilities of the trace unit.

### Configuration

External register TRCIDR11 bits [31:0] are architecturally mapped to AArch64 System register [TRCIDR11[31:0]](AArch64-trcidr11.md).

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCIDR11 are **RES0**.

### Attributes

TRCIDR11 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | NUMP1SPC |

#### NUMP1SPC, bits [31:0] when TRCIDR0.TRCDATA != '00'

Indicates the number of special P1 right-hand keys. Data tracing is not implemented in ETE and this field is reserved for other trace architectures. Allocated in other trace architectures.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

## Accessing TRCIDR11

#### TRCIDR11 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0x18C` | TRCIDR11 |

Accessible as follows:

- When OSLockStatus() or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
