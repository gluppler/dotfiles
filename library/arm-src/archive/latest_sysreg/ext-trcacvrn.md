# TRCACVR<n>, n = 0 - 15 — Trace Address Comparator Value Register <n>

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trcacvrn.html)

Contains the address value.

### Configuration

External register TRCACVR\<n\> bits [63:0] are architecturally mapped to AArch64 System register [TRCACVR\<n\>[63:0]](AArch64-trcacvrn.md).

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCACVR\<n\> are **RES0**.

### Attributes

TRCACVR\<n\> is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | ADDRESS |

#### ADDRESS, bits [63:0]

Address Value.

The Address Comparators can support implementations that use multiple address widths. When the trace unit compares the ADDRESS field with an address that has a width less than this field, then the address must be zero-extended to the ADDRESS field width. The trace unit then compares all implemented bits. For example, in a system that supports both 32-bit and 64-bit addresses, when the PE is in AArch32 state the comparator must zero-extend the 32-bit address and compare against the full 64 bits that are stored in TRCACVR\<n\>.ADDRESS. This requires that the trace analyzer always programs all implemented bits of TRCACVR\<n\>.ADDRESS.

The result of writing a value other than all zeros or all ones to ADDRESS at bits[63:P] is an **UNKNOWN** value, where P is defined as:

- 56, when FEAT_LVA3 is implemented.
- 52, when FEAT_LVA is implemented.
- 48, otherwise.

The result of writing a value of all zeros or all ones to ADDRESS at bits[63:P] is the written value, and a read of the register returns the written value.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

## Accessing TRCACVR<n>

Must be programmed if any of the following are true:

- [TRCBBCTLR](ext-trcbbctlr.md).RANGE[n/2] == 1.
- [TRCRSCTLR\<a\>](ext-trcrsctlrn.md).GROUP == `0b0100` and [TRCRSCTLR\<a\>](ext-trcrsctlrn.md).SAC[n] == 1.
- [TRCRSCTLR\<a\>](ext-trcrsctlrn.md).GROUP == `0b0101` and [TRCRSCTLR\<a\>](ext-trcrsctlrn.md).ARC[n/2] == 1.
- [TRCVIIECTLR](ext-trcviiectlr.md).EXCLUDE[n/2] == 1.
- [TRCVIIECTLR](ext-trcviiectlr.md).INCLUDE[n/2] == 1.
- [TRCVISSCTLR](ext-trcvissctlr.md).START[n] == 1.
- [TRCVISSCTLR](ext-trcvissctlr.md).STOP[n] == 1.
- [TRCSSCCR\<a\>](ext-trcssccrn.md).ARC[n/2] == 1.
- [TRCSSCCR\<a\>](ext-trcssccrn.md).SAC[n] == 1.
- [TRCQCTLR](ext-trcqctlr.md).RANGE[n/2] == 1.

If the trace unit is not in the Idle state it is **CONSTRAINED UNPREDICTABLE** whether writes to this register are ignored.

#### TRCACVR<n> can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0x400` + (8 * n) | TRCACVR\<n\> |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- When n >= NUM_TRACE_ADDRESS_COMPARATOR_PAIRS * 2, accesses to this register are **RES0**.
- Otherwise, accesses to this register are **RW**.
