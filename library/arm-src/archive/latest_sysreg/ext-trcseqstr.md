# TRCSEQSTR — Trace Sequencer State Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trcseqstr.html)

Use this to set, or read, the Sequencer state.

### Configuration

External register TRCSEQSTR bits [31:0] are architecturally mapped to AArch64 System register [TRCSEQSTR[31:0]](AArch64-trcseqstr.md).

This register is present only when FEAT_ETE is implemented, FEAT_TRC_EXT is implemented, and TRCIDR5.NUMSEQSTATE != '000'. Otherwise, direct accesses to TRCSEQSTR are **RES0**.

### Attributes

TRCSEQSTR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:2]` | RES0 |
| `[1:0]` | STATE |

#### Bits [31:2]

Reserved, **RES0**.

#### STATE, bits [1:0]

Set or returns the state of the Sequencer.

| STATE | Meaning |
| --- | --- |
| 0b00 | State 0. |
| 0b01 | State 1. |
| 0b10 | State 2. |
| 0b11 | State 3. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

## Accessing TRCSEQSTR

Must be programmed if [TRCRSCTLR\<a\>](ext-trcrsctlrn.md).GROUP == `0b0010` and [TRCRSCTLR\<a\>](ext-trcrsctlrn.md).SEQUENCER != `0b0000`.

If the trace unit is not in the Idle state it is **CONSTRAINED UNPREDICTABLE** whether writes to this register are ignored.

Reads from this register might return an **UNKNOWN** value if the trace unit is not in either of the Idle or Stable states.

#### TRCSEQSTR can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0x11C` | TRCSEQSTR |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RW**.
