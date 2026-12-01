# TRBTRG_EL1 — Trace Buffer Trigger Counter Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trbtrg_el1.html)

Specifies the number of bytes of trace to capture following a Detected Trigger before a Trigger Event.

### Configuration

External register TRBTRG_EL1 bits [63:0] are architecturally mapped to AArch64 System register [TRBTRG_EL1[63:0]](AArch64-trbtrg_el1.md) when FEAT_TRBE_EXT is implemented.

TRBTRG_EL1 is in the Core power domain.

This register is present only when FEAT_TRBE_EXT is implemented. Otherwise, direct accesses to TRBTRG_EL1 are **RES0**.

### Attributes

TRBTRG_EL1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:0]` | TRG |

#### Bits [63:32]

Reserved, **RES0**.

#### TRG, bits [31:0]

Trigger count.

Specifies the number of bytes of trace to capture following a Detected Trigger before a Trigger Event.

TRBTRG_EL1 decrements by 1 for every byte of trace written to the trace buffer when all of the following are true:

- TRBTRG_EL1 is nonzero.
- [TRBSR_EL1](ext-trbsr_el1.md).TRG is 1.

The architecture places restrictions on the values that software can write to the counter.

> As a result of the restrictions an implementation might treat some of TRG[M:0] as **RES0**, where M is defined by [TRBIDR_EL1](ext-trbidr_el1.md).Align.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

## Accessing TRBTRG_EL1

The PE might ignore a write to TRBTRG_EL1 if any of the following apply:

- [TRBLIMITR_EL1](ext-trblimitr_el1.md).E is 1 and the Trace Buffer Unit is using Self-hosted mode.
- [TRBLIMITR_EL1](ext-trblimitr_el1.md).XE is 1 and the Trace Buffer Unit is using External mode.

#### TRBTRG_EL1 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| TRBE | `0x020` | TRBTRG_EL1 |

Accessible as follows:

- When DoubleLockStatus(), or !IsCorePowered(), or OSLockStatus(), or !AllowExternalTraceBufferAccess(addrdesc), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RW**.
