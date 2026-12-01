# TRCSSPCICR<n>, n = 0 - 7 — Trace Single-shot Processing Element Comparator Input Control Register <n>

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trcsspcicrn.html)

Returns the status of the corresponding Single-shot Comparator Control.

### Configuration

External register TRCSSPCICR\<n\> bits [31:0] are architecturally mapped to AArch64 System register [TRCSSPCICR\<n\>[31:0]](AArch64-trcsspcicrn.md).

This register is present only when FEAT_ETE is implemented, FEAT_TRC_EXT is implemented, and UInt(TRCIDR4.NUMPC) > 0. Otherwise, direct accesses to TRCSSPCICR\<n\> are **RES0**.

### Attributes

TRCSSPCICR\<n\> is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:8]` | RES0 |
| `[7]` | PC[7] |
| `[6]` | PC[6] |
| `[5]` | PC[5] |
| `[4]` | PC[4] |
| `[3]` | PC[3] |
| `[2]` | PC[2] |
| `[1]` | PC[1] |
| `[0]` | PC[0] |

#### Bits [31:8]

Reserved, **RES0**.

#### PC[<m>], bit [m], for m = 7 to 0

Selects one or more PE Comparator Inputs for Single-shot control.

| PC[\<m\>] | Meaning |
| --- | --- |
| 0b0 | The single PE Comparator Input \<m\>, is not selected as for Single-shot control. |
| 0b1 | The single PE Comparator Input \<m\>, is selected as for Single-shot control. |

This bit is **RES0** if m >= [TRCIDR4](ext-trcidr4.md).NUMPC.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- When m >= UInt(TRCIDR4.NUMPC), access to this field is ****RES0****.
- When TRCSSCSR[m].PC != '1', access to this field is ****RES0****.

## Accessing TRCSSPCICR<n>

Must be programmed if implemented and any [TRCRSCTLR\<a\>](ext-trcrsctlrn.md).GROUP == `0b0011` and [TRCRSCTLR\<a\>](ext-trcrsctlrn.md).SINGLE_SHOT[n] == 1.

If the trace unit is not in the Idle state it is **CONSTRAINED UNPREDICTABLE** whether writes to this register are ignored.

Reads from this register might return an **UNKNOWN** value if the trace unit is not in either of the Idle or Stable states.

#### TRCSSPCICR<n> can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0x2C0` + (4 * n) | TRCSSPCICR\<n\> |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- When n >= NUM_TRACE_SINGLE_SHOT_COMPARATOR_CONTROLS, accesses to this register are **RES0**.
- Otherwise, accesses to this register are **RW**.
