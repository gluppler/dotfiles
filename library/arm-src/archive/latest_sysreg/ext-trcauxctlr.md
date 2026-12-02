# TRCAUXCTLR — Trace Auxiliary Control Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trcauxctlr.html)

The function of this register is **IMPLEMENTATION DEFINED**.

### Configuration

External register TRCAUXCTLR bits [31:0] are architecturally mapped to AArch64 System register [TRCAUXCTLR[31:0]](AArch64-trcauxctlr.md).

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCAUXCTLR are **RES0**.

### Attributes

TRCAUXCTLR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:0]` | IMPLEMENTATION DEFINED |

#### IMPLEMENTATION DEFINED, bits [31:0]

**IMPLEMENTATION DEFINED**.

This field reads as an **IMPLEMENTATION DEFINED** value and writes to this field have **IMPLEMENTATION DEFINED** behavior.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to the expression `0x00000000`.

## Accessing TRCAUXCTLR

If this register is nonzero then it might cause the behavior of a trace unit to contradict this architecture specification. See the documentation of the specific implementation for information about the **IMPLEMENTATION DEFINED** support for this register.

#### TRCAUXCTLR can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0x018` | TRCAUXCTLR |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RW**.
