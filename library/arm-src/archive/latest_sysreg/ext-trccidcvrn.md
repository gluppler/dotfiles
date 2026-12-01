# TRCCIDCVR<n>, n = 0 - 7 — Trace Context Identifier Comparator Value Registers <n>

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trccidcvrn.html)

Contains a Context identifier value.

### Configuration

External register TRCCIDCVR\<n\> bits [63:0] are architecturally mapped to AArch64 System register [TRCCIDCVR\<n\>[63:0]](AArch64-trccidcvrn.md).

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCCIDCVR\<n\> are **RES0**.

### Attributes

TRCCIDCVR\<n\> is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | VALUE |

#### VALUE, bits [63:0]

Context identifier value. The width of this field is indicated by [TRCIDR2](ext-trcidr2.md).CIDSIZE. Unimplemented bits are **RES0**. After a PE Reset, the trace unit assumes that the Context identifier is zero until the PE updates the Context identifier.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

## Accessing TRCCIDCVR<n>

Must be programmed if any of the following are true:

- [TRCRSCTLR\<a\>](ext-trcrsctlrn.md).GROUP == `0b0110` and [TRCRSCTLR\<a\>](ext-trcrsctlrn.md).CID[n] == 1.
- [TRCACATR\<a\>](ext-trcacatrn.md).CONTEXTTYPE == `0b01` or `0b11` and [TRCACATR\<a\>](ext-trcacatrn.md).CONTEXT == n.

If the trace unit is not in the Idle state it is **CONSTRAINED UNPREDICTABLE** whether writes to this register are ignored.

#### TRCCIDCVR<n> can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0x600` + (8 * n) | TRCCIDCVR\<n\> |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- When n >= NUM_TRACE_CONTEXT_IDENTIFIER_COMPARATORS, accesses to this register are **RES0**.
- Otherwise, accesses to this register are **RW**.
