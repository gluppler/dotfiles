# TRCEXTINSELR<n>, n = 0 - 3 — Trace External Input Select Register <n>

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trcextinselrn.html)

Use this to set, or read, which External Inputs are resources to the trace unit.

The name TRCEXTINSELR is an alias of TRCEXTINSELR0.

### Configuration

External register TRCEXTINSELR\<n\> bits [31:0] are architecturally mapped to AArch64 System register [TRCEXTINSELR\<n\>[31:0]](AArch64-trcextinselrn.md).

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCEXTINSELR\<n\> are **RES0**.

### Attributes

TRCEXTINSELR\<n\> is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:16]` | RES0 |
| `[15:0]` | evtCount |

#### Bits [31:16]

Reserved, **RES0**.

#### evtCount, bits [15:0]

PMU event to select.

Software must program this field with a PMU event that is supported by the PE being programmed.

If FEAT_PMUv3p8 is implemented and this field is programmed to an event that is reserved or not supported by the PE, Arm recommends that the External Input Selector is not active and the value returned by a direct or external read of this field is the value written to the field.

Otherwise, if evtCount is programmed to a PMU event that is reserved or not supported by the PE, the behavior depends on the value written:

- For the range `0x0000` to `0x003F`, the External Input Selector is not active, and the value returned by a direct or external read of this field is the value written to the field.
- If FEAT_PMUv3p1 is implemented, for the range `0x4000` to `0x403F`, Arm recommends that the External Input Selector is not active and the value returned by a direct or external read of this field is the value written to the field.
- For other values, it is **UNPREDICTABLE** whether the External Input Selector is active and the value returned by a direct or external read of this field is **UNKNOWN**.

**UNPREDICTABLE** means the PMU event must not expose privileged information.

Arm recommends that the behavior across a family of implementations is defined such that if a given implementation does not include a PMU event from a set of common **IMPLEMENTATION DEFINED** PMU events, then the External Input Selector is not active and the value read back on evtCount is the value written.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

## Accessing TRCEXTINSELR<n>

Must be programmed if any of the following is true: [TRCRSCTLR\<a\>](ext-trcrsctlrn.md).GROUP == `0b0000` and [TRCRSCTLR\<a\>](ext-trcrsctlrn.md).EXTIN[n] == 1.

If the trace unit is not in the Idle state it is **CONSTRAINED UNPREDICTABLE** whether writes to this register are ignored.

#### TRCEXTINSELR<n> can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0x120` + (4 * n) | TRCEXTINSELR\<n\> |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- When n >= NUM_TRACE_EXTERNAL_INPUT_SELECTOR_RESOURCES, accesses to this register are **RES0**.
- Otherwise, accesses to this register are **RW**.
