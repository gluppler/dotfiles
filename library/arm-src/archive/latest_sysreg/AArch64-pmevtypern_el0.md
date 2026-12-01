# PMEVTYPER<n>_EL0, n = 0 - 30 — Performance Monitors Event Type Registers

[Archive index](../README.md) · [AArch64 system registers](AArch64-regindex.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/AArch64-pmevtypern_el0.html)

Configures event counter n, where n is 0 to 30.

### Configuration

AArch64 System register PMEVTYPER\<n\>_EL0 bits [31:0] are architecturally mapped to AArch32 System register [PMEVTYPER\<n\>[31:0]](AArch32-pmevtypern.md).

AArch64 System register PMEVTYPER\<n\>_EL0 bits [31:0] are architecturally mapped to External register [PMEVTYPER\<n\>_EL0[31:0]](pmu.pmevtypern_el0.md).

AArch64 System register PMEVTYPER\<n\>_EL0 bits [63:32] are architecturally mapped to External register [PMEVTYPER\<n\>_EL0[63:32]](pmu.pmevtypern_el0.md) when FEAT_PMUv3_TH is implemented, or FEAT_PMUv3p8 is implemented, or FEAT_PMUv3_EXT64 is implemented, or FEAT_PMUv3_SME is implemented.

This register is present only when FEAT_PMUv3 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to PMEVTYPER\<n\>_EL0 are **UNDEFINED**.

### Attributes

PMEVTYPER\<n\>_EL0 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:61]` | TC |
| `[60]` | TE |
| `[59:58]` | RES0 |
| `[57:56]` | VS |
| `[55:54]` | TLC |
| `[53:44]` | RES0 |
| `[43:32]` | TH |
| `[31]` | P |
| `[30]` | U |
| `[29]` | NSK |
| `[28]` | NSU |
| `[27]` | NSH |
| `[26]` | M |
| `[25]` | MT |
| `[24]` | SH |
| `[23]` | RES0 |
| `[22]` | RLK |
| `[21]` | RLU |
| `[20]` | RLH |
| `[19:16]` | RES0 |
| `[15:10]` | evtCount[15:10] |
| `[9:0]` | evtCount[9:0] |

#### TC, bits [63:61] when FEAT_PMUv3_TH is implemented, (FEAT_PMUv3_EDGE is not implemented or PMEVTYPER<n>_EL0.TE == '0'), and (FEAT_PMUv3_TH2 is not implemented, or n is even, or PMEVTYPER<n>_EL0.TLC IN {'0x'})

Threshold Control. Defines the threshold function. In the description of this field:

- V<sub>B</sub>[n] is the value the event specified by PMEVTYPER\<n\>_EL0 would increment event counter n by on a processor cycle if the threshold function is disabled.
- For odd values of n, V[n-1] is the value that event counter n-1 increments by on the same processor cycle. V[n-1] is the result of applying the threshold and edge functions on event counter n-1. If event counter n-1 is disabled, then V[n-1] is zero. V[n-1] is not defined for even values of n.
- TH[n] is the value of PMEVTYPER\<n\>_EL0.TH.

| TC | Meaning |
| --- | --- |
| 0b000 | Not-equal. The counter increments by V<sub>B</sub>[n] on each processor cycle when V<sub>B</sub>[n] is not equal to TH[n]. |
| 0b001 | Not-equal, count. The counter increments by 1 on each processor cycle when V<sub>B</sub>[n] is not equal to TH[n]. |
| 0b010 | Equals. The counter increments by V<sub>B</sub>[n] on each processor cycle when V<sub>B</sub>[n] is equal to TH[n]. |
| 0b011 | Equals, count. The counter increments by 1 on each processor cycle when V<sub>B</sub>[n] is equal to TH[n]. |
| 0b100 | Greater-than-or-equal. The counter increments by V<sub>B</sub>[n] on each processor cycle when V<sub>B</sub>[n] is greater than or equal to TH[n]. |
| 0b101 | Greater-than-or-equal, count. The counter increments by 1 on each processor cycle when V<sub>B</sub>[n] is greater than or equal to TH[n]. |
| 0b110 | Less-than. The counter increments by V<sub>B</sub>[n] on each processor cycle when V<sub>B</sub>[n] is less than TH[n]. |
| 0b111 | Less-than, count. The counter increments by 1 on each processor cycle when V<sub>B</sub>[n] is less than TH[n]. |

Comparisons treat V<sub>B</sub>[n] and TH[n] as unsigned integer values.

On each processor cycle when the condition specified by PMEVTYPER\<n\>_EL0.TC[2:1] is true:

- If PMEVTYPER\<n\>_EL0.TC[0] is 0, then the counter increments by V<sub>B</sub>[n].
- If PMEVTYPER\<n\>_EL0.TC[0] is 1, then the counter increments by 1.

On each processor cycle when the condition specified by PMEVTYPER\<n\>_EL0.TC[2:1] is false:

- If FEAT_PMUv3_TH2 is implemented, n is odd, and PMEVTYPER\<n\>_EL0.TLC is `0b01`, then the counter increments by V[n-1].
- Otherwise, the counter does not increment.

If PMEVTYPER\<n\>_EL0.{TC, TLC, TH} are zero, then the threshold function is disabled.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset:
  - When FEAT_AA32EL1 is implemented, this field resets to `'000'`.
  - When FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### when FEAT_PMUv3_TH2 is implemented, PMEVTYPER<n>_EL0.TE == '0', n is odd, and PMEVTYPER<n>_EL0.TLC == '10'

Threshold Control. Defines the threshold function. In the description of this field:

- V<sub>B</sub>[n] is the value the event specified by PMEVTYPER\<n\>_EL0 would increment event counter n by on a processor cycle if the threshold function is disabled.
- V[n-1] is the value that event counter n-1 increments by on the same processor cycle. V[n-1] is the result of applying the threshold and edge functions on event counter n-1. If event counter n-1 is disabled, then V[n-1] is zero.
- TH[n] is the value of PMEVTYPER\<n\>_EL0.TH.

| TC | Meaning |
| --- | --- |
| 0b000 | Not-equal. The counter increments by V[n-1] on each processor cycle when V<sub>B</sub>[n] is not equal to TH[n]. |
| 0b010 | Equals. The counter increments by V[n-1] on each processor cycle when V<sub>B</sub>[n] is equal to TH[n]. |
| 0b100 | Greater-than-or-equal. The counter increments by V[n-1] on each processor cycle when V<sub>B</sub>[n] is greater than or equal to TH[n]. |
| 0b110 | Less-than. The counter increments by V[n-1] on each processor cycle when V<sub>B</sub>[n] is less than TH[n]. |

All other values are reserved.

Comparisons treat V<sub>B</sub>[n] and TH[n] as unsigned integer values.

On each processor cycle when the condition specified by PMEVTYPER\<n\>_EL0.TC is true, the counter increments by V[n-1].

On each processor cycle when the condition specified by PMEVTYPER\<n\>_EL0.TC is false, the counter does not increment.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset:
  - When FEAT_AA32EL1 is implemented, this field resets to `'000'`.
  - When FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### when FEAT_PMUv3_EDGE is implemented and PMEVTYPER<n>_EL0.TE == '1'

Threshold Control. Defines the threshold function. In the description of this field:

- V<sub>B</sub>[n] is the value the event specified by PMEVTYPER\<n\>_EL0 would increment event counter n by on a processor cycle if the threshold function is disabled.
- For odd values of n, V[n-1] is the value that event counter n-1 increments by on the same processor cycle. V[n-1] is the result of applying the threshold and edge functions on event counter n-1. If event counter n-1 is disabled, then V[n-1] is zero. V[n-1] is not defined for even values of n.
- TH[n] is the value of PMEVTYPER\<n\>_EL0.TH.

| TC | Meaning |
| --- | --- |
| 0b001 | Equal to not-equal. The counter increments on each processor cycle when V<sub>B</sub>[n] is not equal to TH[n] and V<sub>B</sub>[n] was equal to TH[n] on the previous processor cycle. |
| 0b010 | Equal to/from not-equal. The counter increments on each processor cycle when either:<br>• V<sub>B</sub>[n] is not equal to TH[n] and V<sub>B</sub>[n] was equal to TH[n] on the previous processor cycle.<br>• V<sub>B</sub>[n] is equal to TH[n] and V<sub>B</sub>[n] was not equal to TH[n] on the previous processor cycle. |
| 0b011 | Not-equal to equal. The counter increments on each processor cycle when V<sub>B</sub>[n] is equal to TH[n] and V<sub>B</sub>[n] was not equal to TH[n] on the previous processor cycle. |
| 0b101 | Less-than to greater-than-or-equal. The counter increments on each processor cycle when V<sub>B</sub>[n] is greater than or equal to TH[n] and V<sub>B</sub>[n] was less than TH[n] on the previous processor cycle. |
| 0b110 | Less-than to/from greater-than-or-equal. The counter increments on each processor cycle when either:<br>• V<sub>B</sub>[n] is greater than or equal to TH[n] and V<sub>B</sub>[n] was less than TH[n] on the previous processor cycle.<br>• V<sub>B</sub>[n] is less than TH[n] and V<sub>B</sub>[n] was greater than or equal to TH[n] on the previous processor cycle. |
| 0b111 | Greater-than-or-equal to less-than. The counter increments on each processor cycle when V<sub>B</sub>[n] is less than TH[n] and V<sub>B</sub>[n] was greater than or equal to TH[n] on the previous processor cycle. |

All other values are reserved.

Comparisons treat V<sub>B</sub>[n] and TH[n] as unsigned integer values.

On each processor cycle when the condition specified by PMEVTYPER\<n\>_EL0.TC is true:

- If FEAT_PMUv3_TH2 is implemented, n is odd, and PMEVTYPER\<n\>_EL0.TLC is `0b10`, then the counter increments by V[n-1].
- Otherwise, the counter increments by 1.

On each processor cycle when the condition specified by PMEVTYPER\<n\>_EL0.TC is false, the counter does not increment.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset:
  - When FEAT_AA32EL1 is implemented, this field resets to `'000'`.
  - When FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TE, bit [60] when FEAT_PMUv3_EDGE is implemented

Threshold Edge. Enables the edge condition. When PMEVTYPER\<n\>_EL0.TE is 1, the event counter increments on cycles when the result of the threshold condition changes. See PMEVTYPER\<n\>_EL0.TC for more information.

| TE | Meaning |
| --- | --- |
| 0b0 | Threshold edge condition disabled. |
| 0b1 | Threshold edge condition enabled. |

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset:
  - When FEAT_AA32EL1 is implemented, this field resets to `'0'`.
  - When FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [59:58]

Reserved, **RES0**.

#### VS, bits [57:56] when FEAT_PMUv3_SME is implemented

SVE mode filtering. Controls counting events in Streaming and Non-streaming SVE modes.

| VS | Meaning |
| --- | --- |
| 0b00 | This mechanism has no effect on the filtering of events. |
| 0b01 | The PE does not count events in Streaming SVE mode. |
| 0b10 | The PE does not count events in Non-streaming SVE mode. |

All other values are reserved.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TLC, bits [55:54] when FEAT_PMUv3_TH2 is implemented and n is odd

Threshold Linking Control. Extends PMEVTYPER\<n\>_EL0.TC with additional controls for event linking. See PMEVTYPER\<n\>_EL0.TC.

| TLC | Meaning |
| --- | --- |
| 0b00 | Threshold linking disabled. |
| 0b01 | Threshold linking enabled. If the threshold condition described by PMEVTYPER\<n\>_EL0.TC is false, the counter increments by V[n-1]. Otherwise, the counter increments as described by PMEVTYPER\<n\>_EL0.TC. |
| 0b10 | Threshold linking enabled. If the threshold condition described by PMEVTYPER\<n\>_EL0.TC is true, the counter increments by V[n-1]. Otherwise, the counter does not increment. |

All other values are reserved.

See PMEVTYPER\<n\>_EL0.TC for more information

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [53:44]

Reserved, **RES0**.

#### TH, bits [43:32] when FEAT_PMUv3_TH is implemented

Threshold value. Provides the unsigned value for the threshold function defined by PMEVTYPER\<n\>_EL0.TC.

If PMEVTYPER\<n\>_EL0.{TC, TH} are both zero and either FEAT_PMUv3_TH2 is not implemented or PMEVTYPER\<n\>_EL0.TLC is also zero, then the threshold function is disabled.

If [PMMIR_EL1](AArch64-pmmir_el1.md).THWIDTH is less than 12, then bits PMEVTYPER\<n\>_EL0.TH[11:UInt([PMMIR_EL1](AArch64-pmmir_el1.md).THWIDTH)] are **RES0**. This accounts for the behavior when writing a value greater-than-or-equal-to 2<sup>UInt([PMMIR_EL1](AArch64-pmmir_el1.md).THWIDTH)</sup>.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset:
  - When FEAT_AA32EL1 is implemented, this field resets to the expression `0x000`.
  - When FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### P, bit [31]

EL1 filtering. Controls counting events in EL1.

| P | Meaning |
| --- | --- |
| 0b0 | This mechanism has no effect on filtering of events. |
| 0b1 | The PE does not count events in EL1. |

If Secure and Non-secure states are implemented, then counting events in Non-secure EL1 is further controlled by PMEVTYPER\<n\>_EL0.NSK.

If FEAT_RME is implemented, then counting events in Realm EL1 is further controlled by PMEVTYPER\<n\>_EL0.RLK.

If EL3 is implemented, then counting events at EL3 is further controlled by PMEVTYPER\<n\>_EL0.M.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### U, bit [30]

EL0 filtering. Controls counting events in EL0.

| U | Meaning |
| --- | --- |
| 0b0 | This mechanism has no effect on filtering of events. |
| 0b1 | The PE does not count events in EL0. |

If Secure and Non-secure states are implemented, then counting events in Non-secure EL0 is further controlled by PMEVTYPER\<n\>_EL0.NSU.

If FEAT_RME is implemented, then counting events in Realm EL0 is further controlled by PMEVTYPER\<n\>_EL0.RLU.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### NSK, bit [29] when EL3 is implemented

Non-secure EL1 filtering. Controls counting events in Non-secure EL1. If PMEVTYPER\<n\>_EL0.NSK is not equal to PMEVTYPER\<n\>_EL0.P, then the PE does not count events in Non-secure EL1. Otherwise, this mechanism has no effect on filtering of events in Non-secure EL1.

| NSK | Meaning |
| --- | --- |
| 0b0 | When PMEVTYPER\<n\>_EL0.P == 0, this mechanism has no effect on filtering of events.<br>When PMEVTYPER\<n\>_EL0.P == 1, the PE does not count events in Non-secure EL1. |
| 0b1 | When PMEVTYPER\<n\>_EL0.P == 0, the PE does not count events in Non-secure EL1.<br>When PMEVTYPER\<n\>_EL0.P == 1, this mechanism has no effect on filtering of events. |

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### NSU, bit [28] when EL3 is implemented

Non-secure EL0 filtering. Controls counting events in Non-secure EL0. If PMEVTYPER\<n\>_EL0.NSU is not equal to PMEVTYPER\<n\>_EL0.U, then the PE does not count events in Non-secure EL0. Otherwise, this mechanism has no effect on filtering of events in Non-secure EL0.

| NSU | Meaning |
| --- | --- |
| 0b0 | When PMEVTYPER\<n\>_EL0.U == 0, this mechanism has no effect on filtering of events.<br>When PMEVTYPER\<n\>_EL0.U == 1, the PE does not count events in Non-secure EL0. |
| 0b1 | When PMEVTYPER\<n\>_EL0.U == 0, the PE does not count events in Non-secure EL0.<br>When PMEVTYPER\<n\>_EL0.U == 1, this mechanism has no effect on filtering of events. |

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### NSH, bit [27] when EL2 is implemented

EL2 filtering. Controls counting events in EL2.

| NSH | Meaning |
| --- | --- |
| 0b0 | The PE does not count events in EL2. |
| 0b1 | This mechanism has no effect on filtering of events. |

If EL3 is implemented and FEAT_SEL2 is implemented, then counting events in Secure EL2 is further controlled by PMEVTYPER\<n\>_EL0.SH.

If FEAT_RME is implemented, then counting events in Realm EL2 is further controlled by PMEVTYPER\<n\>_EL0.RLH.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### M, bit [26] when EL3 is implemented

EL3 filtering. Controls counting events in EL3. If PMEVTYPER\<n\>_EL0.M is not equal to PMEVTYPER\<n\>_EL0.P, then the PE does not count events in EL3. Otherwise, this mechanism has no effect on filtering of events in EL3.

| M | Meaning |
| --- | --- |
| 0b0 | When PMEVTYPER\<n\>_EL0.P == 0, this mechanism has no effect on filtering of events.<br>When PMEVTYPER\<n\>_EL0.P == 1, the PE does not count events in EL3. |
| 0b1 | When PMEVTYPER\<n\>_EL0.P == 0, the PE does not count events in EL3.<br>When PMEVTYPER\<n\>_EL0.P == 1, this mechanism has no effect on filtering of events. |

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### MT, bit [25] when FEAT_MTPMU is implemented or an IMPLEMENTATION DEFINED multi-threaded PMU extension is implemented

Multithreading.

| MT | Meaning |
| --- | --- |
| 0b0 | Count events only on controlling PE. |
| 0b1 | Count events from any PE with the same affinity at level 1 and above as this PE. |

Unless otherwise stated:

- If the event counts PE cycles when a stall condition is true and a second condition is true, then the counter counts Processor cycles when the stall condition is true for all of these PEs, and the second condition is true for any of these PEs.
- If the event counts PE cycles when any other condition is true, then the counter counts Processor cycles when the condition is true for any of these PEs.
- Otherwise, the event counts by the sum of the count across all of these PEs.

For the stall events, the stall condition means the applicable condition described by the STALL, STALL_FRONTEND, or STALL_BACKEND event.

The second condition is any condition in addition to this.

For example, for the STALL_FRONTEND_L1I event, the stall condition is STALL_FRONTEND, and the second condition is when there is a demand instruction miss in the first level of instruction cache.

For the STALL, STALL_FRONTEND, and STALL_BACKEND events themselves, the second condition is the null TRUE condition.

See 'Multithreaded implementations' and 'Cycle event counting in multithreaded implementations'.

From Armv8.6, the **IMPLEMENTATION DEFINED** multi-threaded PMU extension is not permitted, meaning if FEAT_MTPMU is not implemented, this field is **RES0**. See [ID_AA64DFR0_EL1](AArch64-id_aa64dfr0_el1.md).MTPMU.

This field is ignored by the PE and treated as zero when FEAT_MTPMU is implemented and disabled.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### SH, bit [24] when EL3 is implemented and FEAT_SEL2 is implemented

Secure EL2 filtering. Controls counting events in Secure EL2. If PMEVTYPER\<n\>_EL0.SH is equal to PMEVTYPER\<n\>_EL0.NSH, then the PE does not count events in Secure EL2. Otherwise, this mechanism has no effect on filtering of events in Secure EL2.

| SH | Meaning |
| --- | --- |
| 0b0 | When PMEVTYPER\<n\>_EL0.NSH == 0, the PE does not count events in Secure EL2.<br>When PMEVTYPER\<n\>_EL0.NSH == 1, this mechanism has no effect on filtering of events. |
| 0b1 | When PMEVTYPER\<n\>_EL0.NSH == 0, this mechanism has no effect on filtering of events.<br>When PMEVTYPER\<n\>_EL0.NSH == 1, the PE does not count events in Secure EL2. |

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

When Secure EL2 is not implemented, access to this field is ****RES0****.

#### Otherwise

Reserved, **RES0**.

#### Bit [23]

Reserved, **RES0**.

#### RLK, bit [22] when FEAT_RME is implemented

Realm EL1 filtering. Controls counting events in Realm EL1. If PMEVTYPER\<n\>_EL0.RLK is not equal to PMEVTYPER\<n\>_EL0.P, then the PE does not count events in Realm EL1. Otherwise, this mechanism has no effect on filtering of events in Realm EL1.

| RLK | Meaning |
| --- | --- |
| 0b0 | When PMEVTYPER\<n\>_EL0.P == 0, this mechanism has no effect on filtering of events.<br>When PMEVTYPER\<n\>_EL0.P == 1, the PE does not count events in Realm EL1. |
| 0b1 | When PMEVTYPER\<n\>_EL0.P == 0, the PE does not count events in Realm EL1.<br>When PMEVTYPER\<n\>_EL0.P == 1, this mechanism has no effect on filtering of events. |

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### RLU, bit [21] when FEAT_RME is implemented

Realm EL0 filtering. Controls counting events in Realm EL0. If PMEVTYPER\<n\>_EL0.RLU is not equal to PMEVTYPER\<n\>_EL0.U, then the PE does not count events in Realm EL0. Otherwise, this mechanism has no effect on filtering of events in Realm EL0.

| RLU | Meaning |
| --- | --- |
| 0b0 | When PMEVTYPER\<n\>_EL0.U == 0, this mechanism has no effect on filtering of events.<br>When PMEVTYPER\<n\>_EL0.U == 1, the PE does not count events in Realm EL0. |
| 0b1 | When PMEVTYPER\<n\>_EL0.U == 0, the PE does not count events in Realm EL0.<br>When PMEVTYPER\<n\>_EL0.U == 1, this mechanism has no effect on filtering of events. |

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### RLH, bit [20] when FEAT_RME is implemented

Realm EL2 filtering. Controls counting events in Realm EL2. If PMEVTYPER\<n\>_EL0.RLH is equal to PMEVTYPER\<n\>_EL0.NSH, then the PE does not count events in Realm EL2. Otherwise, this mechanism has no effect on filtering of events in Realm EL2.

| RLH | Meaning |
| --- | --- |
| 0b0 | When PMEVTYPER\<n\>_EL0.NSH == 0, the PE does not count events in Realm EL2.<br>When PMEVTYPER\<n\>_EL0.NSH == 1, this mechanism has no effect on filtering of events. |
| 0b1 | When PMEVTYPER\<n\>_EL0.NSH == 0, this mechanism has no effect on filtering of events.<br>When PMEVTYPER\<n\>_EL0.NSH == 1, the PE does not count events in Realm EL2. |

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [19:16]

Reserved, **RES0**.

#### evtCount[15:10], bits [15:10] when FEAT_PMUv3p1 is implemented

Extension to evtCount[9:0]. For more information, see evtCount[9:0].

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### evtCount[9:0], bits [9:0]

Event to count.

The event number of the event that is counted by event counter [PMEVCNTR\<n\>_EL0](AArch64-pmevcntrn_el0.md).

The ranges of event numbers allocated to each type of event are shown in 'Allocation of the PMU event number space'.

If FEAT_PMUv3p8 is implemented and PMEVTYPER\<n\>_EL0.evtCount is programmed to an event that is reserved or not supported by the PE, no events are counted and the value returned by a direct or external read of the PMEVTYPER\<n\>_EL0.evtCount field is the value written to the field.

> Arm recommends this behavior for all implementations of FEAT_PMUv3.

Otherwise, if PMEVTYPER\<n\>_EL0.evtCount is programmed to an event that is reserved or not supported by the PE, the behavior depends on the value written:

- For the range `0x0000` to `0x003F`, no events are counted and the value returned by a direct or external read of the PMEVTYPER\<n\>_EL0.evtCount field is the value written to the field.
- If FEAT_PMUv3p1 is implemented, for the range `0x4000` to `0x403F`, no events are counted and the value returned by a direct or external read of the PMEVTYPER\<n\>_EL0.evtCount field is the value written to the field.
- For other values, it is **UNPREDICTABLE** what event, if any, is counted and the value returned by a direct or external read of the PMEVTYPER\<n\>_EL0.evtCount field is **UNKNOWN**.

> **UNPREDICTABLE** means the event must not expose privileged information.

The reset behavior of this field is:

- On a Cold reset, when FEAT_PMUv3_EXTPMN is implemented, this field resets to an architecturally **UNKNOWN** value.
- On a Warm reset, when FEAT_PMUv3_EXTPMN is not implemented, this field resets to an architecturally **UNKNOWN** value.

## Access Instructions

PMEVTYPER\<n\>_EL0 can also be accessed by using [PMXEVTYPER_EL0](AArch64-pmxevtyper_el0.md) with [PMSELR_EL0](AArch64-pmselr_el0.md).SEL set to n.

If FEAT_FGT is implemented and \<n\> is greater than or equal to the number of accessible event counters, then the behavior of permitted reads and writes of PMEVTYPER\<n\>_EL0 is as follows:

- If \<n\> is greater than or equal to the Effective value of [PMCCR](pmu.pmccr.md).EPMN, the access is **UNDEFINED**.
- Otherwise, the access is trapped to EL2.

If FEAT_FGT is not implemented and \<n\> is greater than or equal to the number of accessible event counters, then reads and writes of PMEVTYPER\<n\>_EL0 are **CONSTRAINED UNPREDICTABLE**, and the following behaviors are permitted:

- Accesses to the register are **UNDEFINED**.
- Accesses to the register behave as RAZ/WI.
- Accesses to the register execute as a `NOP`.
- Accesses to the register behave as if \<n\> is an **UNKNOWN** value less-than-or-equal-to the index of the highest accessible event counter.
- If EL2 is implemented and enabled in the current Security state, and \<n\> is less than the number of implemented event counters, accesses from EL1 or permitted accesses from EL0 are trapped to EL2.

Permitted reads and writes of PMEVTYPER\<n\>_EL0 are RAZ/WI if all of the following are true:

- FEAT_PMUv3p9 is implemented.
- EL0 is the current Exception level.
- [PMUSERENR_EL0](AArch64-pmuserenr_el0.md).UEN is 1.
- [PMUACR_EL1](AArch64-pmuacr_el1.md).P\<n\> is 0.

Permitted writes of PMEVTYPER\<n\>_EL0 are ignored if all of the following are true:

- FEAT_PMUv3p9 is implemented.
- EL0 is the current Exception level.
- [PMUSERENR_EL0](AArch64-pmuserenr_el0.md).{UEN,ER} is {1,1}.

> In EL0, an access is permitted if it is enabled by [PMUSERENR_EL0](AArch64-pmuserenr_el0.md).{UEN,EN}.
>
> If EL2 is implemented and enabled in the current Security state, at EL1 and EL0, [MDCR_EL2](AArch64-mdcr_el2.md).HPMN identifies the number of accessible event counters. Otherwise, the number of accessible event counters is the number of implemented event counters. For more information, see [MDCR_EL2](AArch64-mdcr_el2.md).HPMN.

Accesses to this register use the following encodings in the System register encoding space:

```asm
MRS <Xt>, PMEVTYPER<m>_EL0 ; Where m = 0-30
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b1110, CRm = 0b11:m[4:3], op2 = m[2:0])`

```asl
let m:integer = UInt(CRm[1:0] :: op2[2:0]);

if !(IsFeatureImplemented(FEAT_PMUv3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif m >= GetNumEventCountersSelfHosted() then
    if IsFeatureImplemented(FEAT_FGT) then
        Undefined();
    else
        ConstrainUnpredictableProcedure(Unpredictable_PMUEVENTCOUNTER);
    end;
elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && MDCR_EL3().TPM == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    if PMUSERENR_EL0().EN == '0' && (!IsFeatureImplemented(FEAT_PMUv3p9) || PMUSERENR_EL0().UEN == '0') then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    elsif EL2Enabled() && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().PMEVTYPERn_EL0 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().TPM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && m >= GetNumEventCountersAccessible() then
        if !IsFeatureImplemented(FEAT_FGT) then
            ConstrainUnpredictableProcedure(Unpredictable_PMUEVENTCOUNTER);
        else
            AArch64_SystemAccessTrap(EL2, 0x18);
        end;
    elsif HaveEL(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif IsFeatureImplemented(FEAT_PMUv3p9) && PMUSERENR_EL0().UEN == '1' && PMUACR_EL1()[m] == '0' then
        X{64}(t) = Zeros{64};
    else
        X{64}(t) = PMEVTYPER_EL0(m);
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGRTR_EL2().PMEVTYPERn_EL0 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().TPM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && m >= GetNumEventCountersAccessible() then
        if !IsFeatureImplemented(FEAT_FGT) then
            ConstrainUnpredictableProcedure(Unpredictable_PMUEVENTCOUNTER);
        else
            AArch64_SystemAccessTrap(EL2, 0x18);
        end;
    elsif HaveEL(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = PMEVTYPER_EL0(m);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        X{64}(t) = PMEVTYPER_EL0(m);
    end;
elsif PSTATE.EL == EL3 then
    X{64}(t) = PMEVTYPER_EL0(m);
end;
```

```asm
MSR PMEVTYPER<m>_EL0, <Xt> ; Where m = 0-30
```

Encoding: `(op0 = 0b11, op1 = 0b011, CRn = 0b1110, CRm = 0b11:m[4:3], op2 = m[2:0])`

```asl
let m:integer = UInt(CRm[1:0] :: op2[2:0]);

if !(IsFeatureImplemented(FEAT_PMUv3) && IsFeatureImplemented(FEAT_AA64)) then
    Undefined();
elsif m >= GetNumEventCountersSelfHosted() then
    if IsFeatureImplemented(FEAT_FGT) then
        Undefined();
    else
        ConstrainUnpredictableProcedure(Unpredictable_PMUEVENTCOUNTER);
    end;
elsif HaveEL(EL3) && PSTATE.EL != EL3 && EL3SDDUndefPriority() && MDCR_EL3().TPM == '1' then
    Undefined();
elsif PSTATE.EL == EL0 then
    if PMUSERENR_EL0().EN == '0' && (!IsFeatureImplemented(FEAT_PMUv3p9) || PMUSERENR_EL0().UEN == '0') then
        AArch64_SystemAccessTraptoEL1orEL2(0x18);
    elsif EL2Enabled() && EffectivelyAtEL0NotInHost() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().PMEVTYPERn_EL0 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().TPM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && m >= GetNumEventCountersAccessible() then
        if !IsFeatureImplemented(FEAT_FGT) then
            ConstrainUnpredictableProcedure(Unpredictable_PMUEVENTCOUNTER);
        else
            AArch64_SystemAccessTrap(EL2, 0x18);
        end;
    elsif HaveEL(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    elsif IsFeatureImplemented(FEAT_PMUv3p9) && PMUSERENR_EL0().UEN == '1' && (PMUACR_EL1()[m] == '0' || PMUSERENR_EL0().ER == '1') then
        return;
    else
        PMEVTYPER_EL0(m) = X{64}(t);
    end;
elsif PSTATE.EL == EL1 then
    if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HDFGWTR_EL2().PMEVTYPERn_EL0 == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && MDCR_EL2().TPM == '1' then
        AArch64_SystemAccessTrap(EL2, 0x18);
    elsif EL2Enabled() && m >= GetNumEventCountersAccessible() then
        if !IsFeatureImplemented(FEAT_FGT) then
            ConstrainUnpredictableProcedure(Unpredictable_PMUEVENTCOUNTER);
        else
            AArch64_SystemAccessTrap(EL2, 0x18);
        end;
    elsif HaveEL(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        PMEVTYPER_EL0(m) = X{64}(t);
    end;
elsif PSTATE.EL == EL2 then
    if HaveEL(EL3) && MDCR_EL3().TPM == '1' then
        if EL3SDDUndef() then
            Undefined();
        else
            AArch64_SystemAccessTrap(EL3, 0x18);
        end;
    else
        PMEVTYPER_EL0(m) = X{64}(t);
    end;
elsif PSTATE.EL == EL3 then
    PMEVTYPER_EL0(m) = X{64}(t);
end;
```
