# TRCSSCCR<n>, n = 0 - 7 — Trace Single-shot Comparator Control Register <n>

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trcssccrn.html)

Controls the corresponding Single-shot Comparator Control resource.

### Configuration

External register TRCSSCCR\<n\> bits [31:0] are architecturally mapped to AArch64 System register [TRCSSCCR\<n\>[31:0]](AArch64-trcssccrn.md).

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCSSCCR\<n\> are **RES0**.

### Attributes

TRCSSCCR\<n\> is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:25]` | RES0 |
| `[24]` | RST |
| `[23]` | ARC[7] |
| `[22]` | ARC[6] |
| `[21]` | ARC[5] |
| `[20]` | ARC[4] |
| `[19]` | ARC[3] |
| `[18]` | ARC[2] |
| `[17]` | ARC[1] |
| `[16]` | ARC[0] |
| `[15]` | SAC[15] |
| `[14]` | SAC[14] |
| `[13]` | SAC[13] |
| `[12]` | SAC[12] |
| `[11]` | SAC[11] |
| `[10]` | SAC[10] |
| `[9]` | SAC[9] |
| `[8]` | SAC[8] |
| `[7]` | SAC[7] |
| `[6]` | SAC[6] |
| `[5]` | SAC[5] |
| `[4]` | SAC[4] |
| `[3]` | SAC[3] |
| `[2]` | SAC[2] |
| `[1]` | SAC[1] |
| `[0]` | SAC[0] |

#### Bits [31:25]

Reserved, **RES0**.

#### RST, bit [24]

Selects the Single-shot Comparator Control mode.

| RST | Meaning |
| --- | --- |
| 0b0 | The Single-shot Comparator Control is in single-shot mode. |
| 0b1 | The Single-shot Comparator Control is in multi-shot mode. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### ARC[<m>], bit [m+16], for m = 7 to 0

Selects one or more Address Range Comparators for Single-shot control.

| ARC[\<m\>] | Meaning |
| --- | --- |
| 0b0 | The Address Range Comparator \<m\>, is not selected for Single-shot control. |
| 0b1 | The Address Range Comparator \<m\>, is selected for Single-shot control. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- When m >= UInt(TRCIDR4.NUMACPAIRS), access to this field is ****RES0****.
- Otherwise, access to this field is **RW**.

#### SAC[<m>], bit [m], for m = 15 to 0

Selects one or more Single Address Comparators for Single-shot control.

| SAC[\<m\>] | Meaning |
| --- | --- |
| 0b0 | The Single Address Comparator \<m\>, is not selected for Single-shot control. |
| 0b1 | The Single Address Comparator \<m\>, is selected for Single-shot control. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- When m >= UInt(TRCIDR4.NUMACPAIRS) * 2, access to this field is ****RES0****.
- Otherwise, access to this field is **RW**.

## Accessing TRCSSCCR<n>

Must be programmed if any [TRCRSCTLR\<a\>](ext-trcrsctlrn.md).GROUP == `0b0011` and [TRCRSCTLR\<a\>](ext-trcrsctlrn.md).SINGLE_SHOT[n] == 1.

If the trace unit is not in the Idle state it is **CONSTRAINED UNPREDICTABLE** whether writes to this register are ignored.

#### TRCSSCCR<n> can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0x280` + (4 * n) | TRCSSCCR\<n\> |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- When n >= NUM_TRACE_SINGLE_SHOT_COMPARATOR_CONTROLS, accesses to this register are **RES0**.
- Otherwise, accesses to this register are **RW**.
