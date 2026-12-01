# TRCIDR12 — Trace ID Register 12

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trcidr12.html)

Returns the tracing capabilities of the trace unit.

### Configuration

External register TRCIDR12 bits [31:0] are architecturally mapped to AArch64 System register [TRCIDR12[31:0]](AArch64-trcidr12.md).

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCIDR12 are **RES0**.

### Attributes

TRCIDR12 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | NUMCONDKEY |

#### NUMCONDKEY, bits [31:0] when TRCIDR0.TRCCOND == '1'

Indicates the number of conditional instruction right-hand keys. Conditional instruction tracing is not implemented in ETE and this field is reserved for other trace architectures. Allocated in other trace architectures.

This field has an **IMPLEMENTATION DEFINED** value.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

## Accessing TRCIDR12

#### TRCIDR12 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0x190` | TRCIDR12 |

Accessible as follows:

- When OSLockStatus() or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
