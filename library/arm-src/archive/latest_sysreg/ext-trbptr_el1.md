# TRBPTR_EL1 — Trace Buffer Write Pointer Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trbptr_el1.html)

Defines the current write pointer for the trace buffer.

### Configuration

External register TRBPTR_EL1 bits [63:0] are architecturally mapped to AArch64 System register [TRBPTR_EL1[63:0]](AArch64-trbptr_el1.md) when FEAT_TRBE_EXT is implemented.

TRBPTR_EL1 is in the Core power domain.

This register is present only when FEAT_TRBE_EXT is implemented. Otherwise, direct accesses to TRBPTR_EL1 are **RES0**.

### Attributes

TRBPTR_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | PTR |

#### PTR, bits [63:0]

Trace Buffer current write pointer address.

Defines the virtual address of the next entry to be written to the trace buffer.

If [TRBIDR_EL1](AArch64-trbidr_el1.md).Align is not zero, then it is **IMPLEMENTATION DEFINED** whether bits [M-1:0] are **RES0** or read/write, where M is an integer between 1 and [TRBIDR_EL1](AArch64-trbidr_el1.md).Align inclusive.

The architecture places restrictions on the values that software can write to the pointer. For more information see 'Restrictions on Programming the Trace Buffer Unit'.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

## Accessing TRBPTR_EL1

The PE might ignore a write to TRBPTR_EL1 if any of the following apply:

- [TRBLIMITR_EL1](ext-trblimitr_el1.md).E is 1 and the Trace Buffer Unit is using Self-hosted mode.
- [TRBLIMITR_EL1](ext-trblimitr_el1.md).XE is 1 and the Trace Buffer Unit is using External mode.

#### TRBPTR_EL1 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| TRBE | `0x008` | TRBPTR_EL1 |

Accessible as follows:

- When DoubleLockStatus(), or !IsCorePowered(), or OSLockStatus(), or !AllowExternalTraceBufferAccess(addrdesc), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RW**.
