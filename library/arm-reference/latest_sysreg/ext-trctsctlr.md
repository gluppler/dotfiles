# TRCTSCTLR — Trace Timestamp Control Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trctsctlr.html)

Controls the insertion of global timestamps in the trace stream.

### Configuration

External register TRCTSCTLR bits [31:0] are architecturally mapped to AArch64 System register [TRCTSCTLR[31:0]](AArch64-trctsctlr.md).

This register is present only when FEAT_ETE is implemented, FEAT_TRC_EXT is implemented, and TRCIDR0.TSSIZE != '00000'. Otherwise, direct accesses to TRCTSCTLR are **RES0**.

### Attributes

TRCTSCTLR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7]` | EVENT_TYPE |
| `[6:5]` | RES0 |
| `[4:0]` | EVENT_SEL |

#### Bits [31:8]

Reserved, **RES0**.

#### EVENT_TYPE, bit [7] when TRCIDR4.NUMRSPAIR != '0000'

Chooses the type of Resource Selector.

| EVENT_TYPE | Meaning |
| --- | --- |
| 0b0 | A single Resource Selector.<br>TRCTSCTLR.EVENT.SEL[4:0] selects the single Resource Selector, from 0-31, used to activate the resource event. |
| 0b1 | A Boolean-combined pair of Resource Selectors.<br>TRCTSCTLR.EVENT.SEL[3:0] selects the Resource Selector pair, from 0-15, that has a Boolean function that is applied to it whose output is used to activate the resource event. TRCTSCTLR.EVENT.SEL[4] is **RES0**. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [6:5]

Reserved, **RES0**.

#### EVENT_SEL, bits [4:0] when TRCIDR4.NUMRSPAIR != '0000'

Defines the selected Resource Selector or pair of Resource Selectors. TRCTSCTLR.EVENT.TYPE controls whether TRCTSCTLR.EVENT.SEL is the index of a single Resource Selector, or the index of a pair of Resource Selectors.

If an unimplemented Resource Selector is selected using this field, the behavior of the resource event is **UNPREDICTABLE**, and the resource event might fire or might not fire when the resources are not in the Paused state.

If an unimplemented Resource Selector is selected using this field, the value returned on a direct read of this field is **UNKNOWN**.

Selecting Resource Selector pair 0 using this field is **UNPREDICTABLE**, and the resource event might fire or might not fire when the resources are not in the Paused state.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

## Accessing TRCTSCTLR

Must be programmed if [TRCCONFIGR](ext-trcconfigr.md).TS == 1.

If the trace unit is not in the Idle state it is **CONSTRAINED UNPREDICTABLE** whether writes to this register are ignored.

#### TRCTSCTLR can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0x030` | TRCTSCTLR |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RW**.
