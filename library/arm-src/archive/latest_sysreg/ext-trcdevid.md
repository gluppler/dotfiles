# TRCDEVID — Trace Device Configuration Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trcdevid.html)

Provides discovery information for the component.

For additional information, see the CoreSight Architecture Specification.

### Configuration

External register TRCDEVID bits [31:0] are architecturally mapped to AArch64 System register [TRCDEVID[31:0]](AArch64-trcdevid.md).

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCDEVID are **RES0**.

### Attributes

TRCDEVID is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | RES0 |

#### Bits [31:0]

Reserved, **RES0**.

## Accessing TRCDEVID

External debugger accesses to this register are unaffected by the OS Lock.

#### TRCDEVID can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0xFC8` | TRCDEVID |

Accessible as follows:

- When !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
