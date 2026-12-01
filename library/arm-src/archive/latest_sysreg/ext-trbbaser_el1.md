# TRBBASER_EL1 — Trace Buffer Base Address Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trbbaser_el1.html)

Defines the base address for the trace buffer.

### Configuration

External register TRBBASER_EL1 bits [63:0] are architecturally mapped to AArch64 System register [TRBBASER_EL1[63:0]](AArch64-trbbaser_el1.md) when FEAT_TRBE_EXT is implemented.

TRBBASER_EL1 is in the Core power domain.

This register is present only when FEAT_TRBE_EXT is implemented. Otherwise, direct accesses to TRBBASER_EL1 are **RES0**.

### Attributes

TRBBASER_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:12]` | BASE |
| `[11:0]` | RES0 |

#### BASE, bits [63:12]

Trace Buffer Base pointer address. (TRBBASER_EL1.BASE << 12) is the address of the first byte in the trace buffer. Bits [11:0] of the Base pointer address are always zero. If the smallest implemented translation granule is not 4KB, then TRBBASER_EL1[N-1:12] are **RES0**, where N is the **IMPLEMENTATION DEFINED** value Log<sub>2</sub>(smallest implemented translation granule).

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [11:0]

Reserved, **RES0**.

## Accessing TRBBASER_EL1

The PE might ignore a write to TRBBASER_EL1 if any of the following apply:

- [TRBLIMITR_EL1](ext-trblimitr_el1.md).E is 1 and the Trace Buffer Unit is using Self-hosted mode.
- [TRBLIMITR_EL1](ext-trblimitr_el1.md).XE is 1 and the Trace Buffer Unit is using External mode.

#### TRBBASER_EL1 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| TRBE | `0x000` | TRBBASER_EL1 |

Accessible as follows:

- When DoubleLockStatus(), or !IsCorePowered(), or OSLockStatus(), or !AllowExternalTraceBufferAccess(addrdesc), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RW**.
