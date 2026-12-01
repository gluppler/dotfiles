# TRCSSCSR<n>, n = 0 - 7 — Trace Single-shot Comparator Control Status Register <n>

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trcsscsrn.html)

Returns the status of the corresponding Single-shot Comparator Control.

### Configuration

External register TRCSSCSR\<n\> bits [31:0] are architecturally mapped to AArch64 System register [TRCSSCSR\<n\>[31:0]](AArch64-trcsscsrn.md).

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCSSCSR\<n\> are **RES0**.

### Attributes

TRCSSCSR\<n\> is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | STATUS |
| `[30]` | PENDING |
| `[29:4]` | RES0 |
| `[3]` | PC |
| `[2]` | DV |
| `[1]` | DA |
| `[0]` | INST |

#### STATUS, bit [31]

Single-shot Comparator Control status. Indicates if any of the comparators selected by this Single-shot Comparator control have matched. The selected comparators are defined by [TRCSSCCR\<n\>](ext-trcssccrn.md).ARC, [TRCSSCCR\<n\>](ext-trcssccrn.md).SAC, and [TRCSSPCICR\<n\>](ext-trcsspcicrn.md).PC.

| STATUS | Meaning |
| --- | --- |
| 0b0 | No match has occurred. When the first match occurs, this field takes a value of 1. It remains at 1 until explicitly modified by a write to this register. |
| 0b1 | One or more matches has occurred. If [TRCSSCCR\<n\>](ext-trcssccrn.md).RST == 0 then:<br>• There is only one match and no more matches are possible.<br>• Software must reset this field to 0 to re-enable the Single-shot Comparator Control. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### PENDING, bit [30]

Single-shot pending status. The Single-shot Comparator Control fired while the resources were in the Paused state.

| PENDING | Meaning |
| --- | --- |
| 0b0 | No match has occurred. |
| 0b1 | One or more matches has occurred. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [29:4]

Reserved, **RES0**.

#### PC, bit [3]

PE Comparator Input support. Indicates if the Single-shot Comparator Control supports PE Comparator Inputs.

| PC | Meaning |
| --- | --- |
| 0b0 | This Single-shot Comparator Control does not support PE Comparator Inputs. Selecting any PE Comparator Inputs using the associated [TRCSSPCICR\<n\>](ext-trcsspcicrn.md) results in **CONSTRAINED UNPREDICTABLE** behavior of the Single-shot Comparator Control resource. The Single-shot Comparator Control might match unexpectedly or might not match. |
| 0b1 | This Single-shot Comparator Control supports PE Comparator Inputs. |

Access to this field is **RO**.

#### DV, bit [2]

Data value comparator support. Data value comparisons are not implemented in ETE and are reserved for other trace architectures. Allocated in other trace architectures.

| DV | Meaning |
| --- | --- |
| 0b0 | This Single-shot Comparator Control does not support data value comparisons. |
| 0b1 | This Single-shot Comparator Control supports data value comparisons. |

When FEAT_ETE is implemented, the only permitted value is 0.

Access to this field is **RO**.

#### DA, bit [1]

Data Address Comparator support. Data address comparisons are not implemented in ETE and are reserved for other trace architectures. Allocated in other trace architectures.

| DA | Meaning |
| --- | --- |
| 0b0 | This Single-shot Comparator Control does not support data address comparisons. |
| 0b1 | This Single-shot Comparator Control supports data address comparisons. |

When FEAT_ETE is implemented, the only permitted value is 0.

Access to this field is **RO**.

#### INST, bit [0]

Instruction Address Comparator support. Indicates if the Single-shot Comparator Control supports instruction address comparisons.

| INST | Meaning |
| --- | --- |
| 0b0 | This Single-shot Comparator Control does not support instruction address comparisons. |
| 0b1 | This Single-shot Comparator Control supports instruction address comparisons. |

When FEAT_ETE is implemented, the only permitted value is 1.

Access to this field is **RO**.

## Accessing TRCSSCSR<n>

Must be programmed if [TRCRSCTLR\<a\>](ext-trcrsctlrn.md).GROUP == `0b0011` and [TRCRSCTLR\<a\>](ext-trcrsctlrn.md).SINGLE_SHOT[n] == 1.

If the trace unit is not in the Idle state it is **CONSTRAINED UNPREDICTABLE** whether writes to this register are ignored.

Reads from this register might return an **UNKNOWN** value if the trace unit is not in either of the Idle or Stable states.

#### TRCSSCSR<n> can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0x2A0` + (4 * n) | TRCSSCSR\<n\> |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- When n >= NUM_TRACE_SINGLE_SHOT_COMPARATOR_CONTROLS, accesses to this register are **RES0**.
- Otherwise, accesses to this register are **RW**.
