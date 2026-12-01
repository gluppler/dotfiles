# TRCVMIDCVR<n>, n = 0 - 7 — Trace Virtual Context Identifier Comparator Value Register <n>

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trcvmidcvrn.html)

Contains the Virtual Context Identifier Comparator value.

### Configuration

External register TRCVMIDCVR\<n\> bits [63:0] are architecturally mapped to AArch64 System register [TRCVMIDCVR\<n\>[63:0]](AArch64-trcvmidcvrn.md).

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCVMIDCVR\<n\> are **RES0**.

### Attributes

TRCVMIDCVR\<n\> is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | VALUE |

#### VALUE, bits [63:0]

Virtual context identifier value. The width of this field is indicated by [TRCIDR2](ext-trcidr2.md).VMIDSIZE. Unimplemented bits are **RES0**. After a PE Reset, the trace unit assumes that the Virtual context identifier is zero until the PE updates the Virtual context identifier .

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

## Accessing TRCVMIDCVR<n>

Must be programmed if any of the following are true:

- [TRCRSCTLR\<a\>](ext-trcrsctlrn.md).GROUP == `0b0111` and [TRCRSCTLR\<a\>](ext-trcrsctlrn.md).VMID[n] == 1.
- [TRCACATR\<a\>](ext-trcacatrn.md).CONTEXTTYPE == `0b10` or `0b11` and [TRCACATR\<a\>](ext-trcacatrn.md).CONTEXT == n.

If the trace unit is not in the Idle state it is **CONSTRAINED UNPREDICTABLE** whether writes to this register are ignored.

#### TRCVMIDCVR<n> can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0x640` + (8 * n) | TRCVMIDCVR\<n\> |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- When n >= NUM_TRACE_VIRTUAL_CONTEXT_IDENTIFIER_COMPARATORS, accesses to this register are **RES0**.
- Otherwise, accesses to this register are **RW**.
