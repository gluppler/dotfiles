# TRCIDR13 — Trace ID Register 13

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trcidr13.html)

Returns the tracing capabilities of the trace unit.

### Configuration

External register TRCIDR13 bits [31:0] are architecturally mapped to AArch64 System register [TRCIDR13[31:0]](AArch64-trcidr13.md).

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCIDR13 are **RES0**.

### Attributes

TRCIDR13 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | NUMCONDSPC |

#### NUMCONDSPC, bits [31:0] when TRCIDR0.TRCCOND == '1'

Indicates the number of special conditional instruction right-hand keys. Conditional instruction tracing is not implemented in ETE and this field is reserved for other trace architectures. Allocated in other trace architectures.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

## Accessing TRCIDR13

#### TRCIDR13 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0x194` | TRCIDR13 |

Accessible as follows:

- When OSLockStatus() or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
