# ERR<n>CTLR, n = 0 - 65534 — Error Record <n> Control Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-errnctlr.html)

The error control register contains enable bits for the node that writes to this record:

- Enabling error detection and correction.
- Enabling the critical error, error recovery, and fault handling interrupts.
- Enabling in-band error response for uncorrected errors.

For each bit, if the node does not support the feature, then the bit is **RES0**. The definition of each record is **IMPLEMENTATION DEFINED**.

### Configuration

This register is present only when error record n is implemented and error record n is the first error record in the node. Otherwise, direct accesses to ERR\<n\>CTLR are **RES0**.

[ERR\<n\>FR](ext-errnfr.md) contains additional information about the node.

### Attributes

ERR\<n\>CTLR is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | IMPLEMENTATION DEFINED |
| `[31:16]` | RES0 |
| `[15]` | WDFI |
| `[14]` | Bit[14] |
| `[13]` | CI |
| `[12]` | CED |
| `[11]` | WDUI |
| `[10]` | Bit[10] |
| `[9]` | WCFI |
| `[8]` | Bit[8] |
| `[7]` | WUE |
| `[6]` | WFI |
| `[5]` | WUI |
| `[4]` | Bit[4] |
| `[3]` | Bit[3] |
| `[2]` | Bit[2] |
| `[1]` | IMPLEMENTATION DEFINED |
| `[0]` | ED |

#### IMPLEMENTATION DEFINED, bits [63:32]

Reserved for **IMPLEMENTATION DEFINED** controls. Must permit SBZP write policy for software.

#### Bits [31:16]

Reserved, **RES0**.

#### WDFI, bit [15] when FEAT_RASSA_DFI is implemented and ERR<n>FR.DFI == '11'

Fault handling interrupt for Deferred errors on writes enable, with ERR\<n\>CTLR.WFI.

When enabled by ERR\<n\>CTLR.{WDFI, `WFI`}:

- The fault handling interrupt is generated for errors recorded as Deferred error on writes.
- If the corresponding fault handling interrupt control for corrected error events, ERR\<n\>CTLR.WCFI, is not implemented, then the fault handling interrupt is generated for corrected error events on writes.

| WDFI | Meaning |
| --- | --- |
| 0b0 | When ERR\<n\>CTLR.WFI == 0, Fault handling interrupt not generated for Deferred errors on writes.<br>When ERR\<n\>CTLR.WFI == 1, Fault handling interrupt generated for Deferred errors on writes. |
| 0b1 | When ERR\<n\>CTLR.WFI == 0, Fault handling interrupt generated for Deferred errors on writes.<br>When ERR\<n\>CTLR.WFI == 1, Fault handling interrupt not generated for Deferred errors on writes. |

See ERR\<n\>CTLR.CFI for more information on corrected error events.

The interrupt is generated even if the error syndrome is discarded because the error record already records a higher priority error.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit[14] when FEAT_RASSA_DFI is implemented and ERR<n>FR.DFI == '10'

##### DFI, bit [14]

Fault handling interrupt for Deferred errors enable, with ERR\<n\>CTLR.FI.

When [ERR\<n\>FR](ext-errnfr.md).DFI == `0b10`, this control applies to errors on both reads and writes.

When enabled by ERR\<n\>CTLR.{DFI, FI}:

- The fault handling interrupt is generated for all errors recorded as Deferred error.
- If the fault handling interrupt control for corrected error events, ERR\<n\>CTLR.CFI, is not implemented, then the fault handling interrupt is generated for all corrected error events.

| DFI | Meaning |
| --- | --- |
| 0b0 | When ERR\<n\>CTLR.FI == 0, Fault handling interrupt not generated for Deferred errors.<br>When ERR\<n\>CTLR.FI == 1, Fault handling interrupt generated for Deferred errors. |
| 0b1 | When ERR\<n\>CTLR.FI == 0, Fault handling interrupt generated for Deferred errors.<br>When ERR\<n\>CTLR.FI == 1, Fault handling interrupt not generated for Deferred errors. |

See ERR\<n\>CTLR.CFI for more information on corrected error events.

The interrupt is generated even if the error syndrome is discarded because the error record already records a higher priority error.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### when FEAT_RASSA_DFI is implemented and ERR<n>FR.DFI == '11'

##### RDFI, bit [14]

Fault handling interrupt for Deferred errors on reads enable, with ERR\<n\>CTLR.RFI.

When enabled by ERR\<n\>CTLR.{RDFI, RFI}:

- The fault handling interrupt is generated for errors recorded as Deferred error on reads.
- If the corresponding fault handling interrupt control for corrected error events, ERR\<n\>CTLR.RCFI, is not implemented, then the fault handling interrupt is generated for corrected error events on reads.

| RDFI | Meaning |
| --- | --- |
| 0b0 | When ERR\<n\>CTLR.RFI == 0, Fault handling interrupt not generated for Deferred errors on reads.<br>When ERR\<n\>CTLR.RFI == 1, Fault handling interrupt generated for Deferred errors on reads. |
| 0b1 | When ERR\<n\>CTLR.RFI == 0, Fault handling interrupt generated for Deferred errors on reads.<br>When ERR\<n\>CTLR.RFI == 1, Fault handling interrupt not generated for Deferred errors on reads. |

See ERR\<n\>CTLR.CFI for more information on corrected error events.

The interrupt is generated even if the error syndrome is discarded because the error record already records a higher priority error.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### CI, bit [13] when FEAT_RASSA_CI is implemented

Critical error interrupt enable. When enabled, the critical error interrupt is generated for a critical error condition.

| CI | Meaning |
| --- | --- |
| 0b0 | Critical error interrupt not generated for critical errors. Critical errors are treated as Uncontained errors. |
| 0b1 | Critical error interrupt generated for critical errors. |

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### CED, bit [12] when FEAT_RASSA_CED is implemented

Disable generation of corrected error events from error counters.

| CED | Meaning |
| --- | --- |
| 0b0 | Corrected error events are generated by the error counter or counters. |
| 0b1 | Corrected error events are generated when a Corrected error is recorded. |

See ERR\<n\>CTLR.CFI for more information on corrected error events.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### WDUI, bit [11] when FEAT_RASSA_DUI is implemented and ERR<n>FR.DUI == '11'

Error recovery interrupt for Deferred errors on writes enable.

When enabled, the error recovery interrupt is generated for errors recorded as Deferred error on writes.

| WDUI | Meaning |
| --- | --- |
| 0b0 | Error recovery interrupt not generated for Deferred errors on writes. |
| 0b1 | Error recovery interrupt generated for Deferred errors on writes. |

The interrupt is generated even if the error syndrome is discarded because the error record already records a higher priority error.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit[10] when FEAT_RASSA_DUI is implemented and ERR<n>FR.DUI == '10'

##### DUI, bit [10]

Error recovery interrupt for Deferred errors enable.

When [ERR\<n\>FR](ext-errnfr.md).DUI == `0b10`, this control applies to errors arising from both reads and writes.

When enabled, the error recovery interrupt is generated for all errors recorded as Deferred error.

| DUI | Meaning |
| --- | --- |
| 0b0 | Error recovery interrupt not generated for Deferred errors. |
| 0b1 | Error recovery interrupt generated for Deferred errors. |

The interrupt is generated even if the error syndrome is discarded because the error record already records a higher priority error.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### when FEAT_RASSA_DUI is implemented and ERR<n>FR.DUI == '11'

##### RDUI, bit [10]

Error recovery interrupt for Deferred errors on reads enable.

When enabled, the error recovery interrupt is generated for errors recorded as Deferred error on reads.

| RDUI | Meaning |
| --- | --- |
| 0b0 | Error recovery interrupt not generated for Deferred errors on reads. |
| 0b1 | Error recovery interrupt generated for Deferred errors on reads. |

The interrupt is generated even if the error syndrome is discarded because the error record already records a higher priority error.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### WCFI, bit [9] when FEAT_RASSA_CFI is implemented and ERR<n>FR.CFI == '11'

Fault handling interrupt for corrected error events on writes enable.

When enabled, the fault handling interrupt is generated for corrected error events on writes.

| WCFI | Meaning |
| --- | --- |
| 0b0 | Fault handling interrupt not generated for corrected error events on writes. |
| 0b1 | Fault handling interrupt generated for corrected error events on writes. |

See ERR\<n\>CTLR.CFI for more information on corrected error events.

The interrupt is generated even if the error syndrome is discarded because the error record already records a higher priority error.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit[8] when FEAT_RASSA_CFI is implemented and ERR<n>FR.CFI == '10'

##### CFI, bit [8]

Fault handling interrupt for corrected error events enable.

When [ERR\<n\>FR](ext-errnfr.md).CFI == `0b10`, this control applies to errors on both reads and writes.

When enabled, the fault handling interrupt is generated for all corrected error events.

| CFI | Meaning |
| --- | --- |
| 0b0 | Fault handling interrupt not generated for corrected error events. |
| 0b1 | Fault handling interrupt generated for corrected error events. |

If the node implements a corrected error counter or counters, and either FEAT_RASSA_CED is not implemented or ERR\<n\>CTLR.CED is 0, then a corrected error event is defined as follows:

- A corrected error event occurs when a counter overflows and sets a counter overflow flag to 1.
- It is **UNPREDICTABLE** whether a corrected error event occurs when a software write sets a counter overflow flag to 1.
- It is **UNPREDICTABLE** whether a corrected error event occurs when a counter overflows and the overflow flag was previously set to 1.

Otherwise, a corrected error event occurs when the error record records an error as a Corrected error.

The interrupt is generated even if the error syndrome is discarded because the error record already records a higher priority error.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### when FEAT_RASSA_CFI is implemented and ERR<n>FR.CFI == '11'

##### RCFI, bit [8]

Fault handling interrupt for corrected error events on reads enable.

When enabled, the fault handling interrupt is generated for corrected error events on reads.

| RCFI | Meaning |
| --- | --- |
| 0b0 | Fault handling interrupt not generated for corrected error events on reads. |
| 0b1 | Fault handling interrupt generated for corrected error events on reads. |

If the node implements a corrected error counter or counters, and either FEAT_RASSA_CED is not implemented or ERR\<n\>CTLR.CED is 0, then a corrected error event is defined as follows:

- A corrected error event occurs when a counter overflows and sets a counter overflow flag to 1.
- It is **UNPREDICTABLE** whether a corrected error event occurs when a software write sets a counter overflow flag to 1.
- It is **UNPREDICTABLE** whether a corrected error event occurs when a counter overflows and the overflow flag was previously set to 1.

Otherwise, a corrected error event occurs when the error record records an error as a Corrected error.

The interrupt is generated even if the error syndrome is discarded because the error record already records a higher priority error.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### WUE, bit [7] when FEAT_RASSA_UE_CTRL is implemented and ERR<n>FR.UE == '11'

In-band error response on writes enable.

When enabled, responses to writes that detect an error that is not corrected and is not deferred are signaled with an in-band error response (External abort).

It is **IMPLEMENTATION DEFINED** whether an uncorrected error that is deferred and recorded as Deferred error, but is not deferred to the Requester, will signal an in-band error response to the Requester.

| WUE | Meaning |
| --- | --- |
| 0b0 | In-band error response for uncorrected errors on writes disabled. |
| 0b1 | In-band error response for uncorrected errors on writes enabled. |

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### WFI, bit [6] when FEAT_RASSA_FI is implemented and ERR<n>FR.FI == '11'

Fault handling interrupt on writes enable.

When enabled:

- The fault handling interrupt is generated for errors recorded as Uncorrected error on writes.
- If the corresponding fault handling interrupt control for Deferred errors, ERR\<n\>CTLR.WDFI, is not implemented, then the fault handling interrupt is generated for errors recorded as Deferred error on writes.
- If the corresponding fault handling interrupt controls for Deferred errors and corrected error events, ERR\<n\>CTLR.{WDFI, WCFI}, are not implemented, then the fault handling interrupt is generated for corrected error events on writes.

| WFI | Meaning |
| --- | --- |
| 0b0 | Fault handling interrupt on writes disabled. |
| 0b1 | Fault handling interrupt on writes enabled. |

See ERR\<n\>CTLR.CFI for more information on corrected error events.

The interrupt is generated even if the error syndrome is discarded because the error record already records a higher priority error.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### WUI, bit [5] when FEAT_RASSA_UI is implemented and ERR<n>FR.UI == '11'

Uncorrected error recovery interrupt on writes enable.

When enabled, the error recovery interrupt is generated for errors recorded as Uncorrected error on writes.

| WUI | Meaning |
| --- | --- |
| 0b0 | Error recovery interrupt on writes disabled. |
| 0b1 | Error recovery interrupt on writes enabled. |

The interrupt is generated even if the error syndrome is discarded because the error record already records a higher priority error.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit[4] when FEAT_RASSA_UE_CTRL is implemented and ERR<n>FR.UE == '10'

##### UE, bit [4]

In-band error response enable.

When [ERR\<n\>FR](ext-errnfr.md).UE == `0b10`, this control applies to errors arising from both reads and writes.

When enabled, responses to transactions that detect an error that is not corrected and is not deferred are signaled with an in-band error response (External abort).

It is **IMPLEMENTATION DEFINED** whether an uncorrected error that is deferred and recorded as Deferred error, but is not deferred to the Requester, will signal an in-band error response to the Requester.

| UE | Meaning |
| --- | --- |
| 0b0 | In-band error response for uncorrected errors disabled. |
| 0b1 | In-band error response for uncorrected errors enabled. |

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### when FEAT_RASSA_UE_CTRL is implemented and ERR<n>FR.UE == '11'

##### RUE, bit [4]

In-band error response on reads enable.

When enabled, responses to reads that detect an error that is not corrected and is not deferred are signaled with an in-band error response (External abort).

It is **IMPLEMENTATION DEFINED** whether an uncorrected error that is deferred and recorded as Deferred error, but is not deferred to the Requester, will signal an in-band error response to the Requester.

| RUE | Meaning |
| --- | --- |
| 0b0 | In-band error response for uncorrected errors on reads disabled. |
| 0b1 | In-band error response for uncorrected errors on reads enabled. |

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit[3] when FEAT_RASSA_FI is implemented and ERR<n>FR.FI == '10'

##### FI, bit [3]

Fault handling interrupt enable.

When [ERR\<n\>FR](ext-errnfr.md).FI == `0b10`, this control applies to errors on both reads and writes.

When enabled:

- The fault handling interrupt is generated for all errors recorded as Uncorrected error.
- If the fault handling interrupt control for Deferred errors, ERR\<n\>CTLR.DFI, is not implemented, then the fault handling interrupt is generated for all errors recorded as Deferred error.
- If the fault handling interrupt controls for Deferred errors and corrected error events, ERR\<n\>CTLR.{DFI, CFI}, are not implemented, then the fault handling interrupt is generated for all corrected error events.

| FI | Meaning |
| --- | --- |
| 0b0 | Fault handling interrupt disabled. |
| 0b1 | Fault handling interrupt enabled. |

See ERR\<n\>CTLR.CFI for more information on corrected error events.

The interrupt is generated even if the error syndrome is discarded because the error record already records a higher priority error.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### when FEAT_RASSA_FI is implemented and ERR<n>FR.FI == '11'

##### RFI, bit [3]

Fault handling interrupt on reads enable.

When enabled:

- The fault handling interrupt is generated for errors recorded as Uncorrected error on reads.
- If the corresponding fault handling interrupt control for Deferred errors, ERR\<n\>CTLR.RDFI, is not implemented, then the fault handling interrupt is generated for errors recorded as Deferred error on reads.
- If the corresponding fault handling interrupt controls for Deferred errors and corrected error events, ERR\<n\>CTLR.{RDFI, RCFI}, are not implemented, then the fault handling interrupt is generated for corrected error events on reads.

| RFI | Meaning |
| --- | --- |
| 0b0 | Fault handling interrupt on reads disabled. |
| 0b1 | Fault handling interrupt on reads enabled. |

See ERR\<n\>CTLR.CFI for more information on corrected error events.

The interrupt is generated even if the error syndrome is discarded because the error record already records a higher priority error.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit[2] when FEAT_RASSA_UI is implemented and ERR<n>FR.UI == '10'

##### UI, bit [2]

Uncorrected error recovery interrupt enable.

When [ERR\<n\>FR](ext-errnfr.md).UI == `0b10`, this control applies to errors arising from both reads and writes.

When enabled, the error recovery interrupt is generated for all errors recorded as Uncorrected error.

| UI | Meaning |
| --- | --- |
| 0b0 | Error recovery interrupt disabled. |
| 0b1 | Error recovery interrupt enabled. |

The interrupt is generated even if the error syndrome is discarded because the error record already records a higher priority error.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### when FEAT_RASSA_UI is implemented and ERR<n>FR.UI == '11'

##### RUI, bit [2]

Uncorrected error recovery interrupt on reads enable.

When enabled, the error recovery interrupt is generated for errors recorded as Uncorrected error on reads.

| RUI | Meaning |
| --- | --- |
| 0b0 | Error recovery interrupt on reads disabled. |
| 0b1 | Error recovery interrupt on reads enabled. |

The interrupt is generated even if the error syndrome is discarded because the error record already records a higher priority error.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### IMPLEMENTATION DEFINED, bit [1]

Reserved for **IMPLEMENTATION DEFINED** controls. Must permit SBZP write policy for software.

#### ED, bit [0] when FEAT_RASSA_ED is implemented and ERR<n>FR.ED == '10'

Error reporting and logging enable. When disabled, the node behaves as if error detection and correction are disabled, and no errors are recorded or signaled by the node. Arm recommends that, when disabled, correct error detection and correction codes are written for writes, unless disabled by an **IMPLEMENTATION DEFINED** control for error injection.

| ED | Meaning |
| --- | --- |
| 0b0 | Error reporting disabled. |
| 0b1 | Error reporting enabled. |

It is **IMPLEMENTATION DEFINED** whether the node fully disables error detection and correction when reporting is disabled. That is, even with error reporting disabled, the node might continue to silently correct errors. Uncorrected errors might result in corrupt data being silently propagated by the node.

> If this node requires initialization after Cold reset to prevent signaling false errors, then Arm recommends this field is set to 0 on Cold reset, meaning errors are not reported from Cold reset. This allows boot software to initialize a node without signaling errors. Software can enable error reporting after the node is initialized. Otherwise, the Cold reset value is **IMPLEMENTATION DEFINED**. If the Cold reset value is 1, the reset values of other controls in this register are also **IMPLEMENTATION DEFINED** and should not be **UNKNOWN**.

The reset behavior of this field is:

- On an Error recovery reset, when FEAT_RASSA_SRV is implemented, this field resets to `'0'`.
- On a Cold reset:
  - When FEAT_RASSA_SRV is implemented, this field resets to `'0'`.
  - Otherwise, this field resets to an **IMPLEMENTATION DEFINED** value.

#### Otherwise

Reserved, **RES0**.

## Accessing ERR<n>CTLR

#### ERR<n>CTLR can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| RAS | `0x008` + (64 * n) | ERR\<n\>CTLR |

Accesses to this register are **RW**.
