# TRCSEQRSTEVR — Trace Sequencer Reset Control Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trcseqrstevr.html)

Moves the Sequencer to state 0 when a programmed resource event occurs.

### Configuration

External register TRCSEQRSTEVR bits [31:0] are architecturally mapped to AArch64 System register [TRCSEQRSTEVR[31:0]](AArch64-trcseqrstevr.md).

This register is present only when FEAT_ETE is implemented, FEAT_TRC_EXT is implemented, and TRCIDR5.NUMSEQSTATE != '000'. Otherwise, direct accesses to TRCSEQRSTEVR are **RES0**.

### Attributes

TRCSEQRSTEVR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7]` | RST_TYPE |
| `[6:5]` | RES0 |
| `[4:0]` | RST_SEL |

#### Bits [31:8]

Reserved, **RES0**.

#### RST_TYPE, bit [7]

Reset field. Selects an event that causes the Sequencer to move to state 0.

Chooses the type of Resource Selector.

| RST_TYPE | Meaning |
| --- | --- |
| 0b0 | A single Resource Selector.<br>TRCSEQRSTEVR.RST.SEL[4:0] selects the single Resource Selector, from 0-31, used to activate the resource event. |
| 0b1 | A Boolean-combined pair of Resource Selectors.<br>TRCSEQRSTEVR.RST.SEL[3:0] selects the Resource Selector pair, from 0-15, that has a Boolean function that is applied to it whose output is used to activate the resource event. TRCSEQRSTEVR.RST.SEL[4] is **RES0**. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [6:5]

Reserved, **RES0**.

#### RST_SEL, bits [4:0]

Reset field. Selects an event that causes the Sequencer to move to state 0.

Defines the selected Resource Selector or pair of Resource Selectors. TRCSEQRSTEVR.RST.TYPE controls whether TRCSEQRSTEVR.RST.SEL is the index of a single Resource Selector, or the index of a pair of Resource Selectors.

If an unimplemented Resource Selector is selected using this field, the behavior of the resource event is **UNPREDICTABLE**, and the resource event might fire or might not fire when the resources are not in the Paused state.

If an unimplemented Resource Selector is selected using this field, the value returned on a direct read of this field is **UNKNOWN**.

Selecting Resource Selector pair 0 using this field is **UNPREDICTABLE**, and the resource event might fire or might not fire when the resources are not in the Paused state.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

## Accessing TRCSEQRSTEVR

Must be programmed if [TRCRSCTLR\<a\>](ext-trcrsctlrn.md).GROUP == `0b0010` and [TRCRSCTLR\<a\>](ext-trcrsctlrn.md).SEQUENCER != `0b0000`.

If the trace unit is not in the Idle state it is **CONSTRAINED UNPREDICTABLE** whether writes to this register are ignored.

#### TRCSEQRSTEVR can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0x118` | TRCSEQRSTEVR |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RW**.
