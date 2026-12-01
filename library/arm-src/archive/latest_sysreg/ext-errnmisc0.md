# ERR<n>MISC0, n = 0 - 65534 — Error Record <n> Miscellaneous Register 0

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-errnmisc0.html)

**IMPLEMENTATION DEFINED** error syndrome register. The miscellaneous syndrome registers might contain:

- Information to locate where the error was detected.
- If the error was detected within a FRU, the identity of the FRU.
- A Corrected error counter or counters.
- Other state information not present in the corresponding status and address registers.

If the node that owns error record \<n\> implements a standard format Corrected error counter or counters ([ERRFR[FirstRecordOfNode(n)]](ext-errnfr.md).CEC != `0b000`), then it is **IMPLEMENTATION DEFINED** whether error record \<n\> can record countable errors, and:

- If error record \<n\> records countable errors, then ERR\<n\>MISC0 implements the standard format Corrected error counter or counters for error record \<n\>.
- If error record \<n\> does not record countable errors, then it is recommended that the fields in ERR\<n\>MISC0 defined for the standard format counter or counters are **RES0**. That is, the fields behave like counters that never count.

### Configuration

This register is present only when error record n is implemented. Otherwise, direct accesses to ERR\<n\>MISC0 are **RES0**.

[ERRFR[FirstRecordOfNode(n)]](ext-errnfr.md) describes the features implemented by the node that owns error record \<n\>. FirstRecordOfNode(n) is the index of the first error record owned by the same node as error record \<n\>. If the node owns a single record then FirstRecordOfNode(n) = n.

For **IMPLEMENTATION DEFINED** fields in ERR\<n\>MISC0, writing zero returns the error record to an initial quiescent state.

In particular, if any **IMPLEMENTATION DEFINED** syndrome fields might generate a Fault Handling or Error Recovery Interrupt request, writing zero is sufficient to deactivate the Interrupt request.

Fields that are read-only, nonzero, and ignore writes are compliant with this requirement.

> Arm recommends that any **IMPLEMENTATION DEFINED** syndrome field that can generate a Fault Handling, Error Recovery, Critical, or **IMPLEMENTATION DEFINED**, interrupt request is disabled at Cold reset and is enabled by software writing an **IMPLEMENTATION DEFINED** nonzero value to an **IMPLEMENTATION DEFINED** field in [ERRCTLR[FirstRecordOfNode(n)]](ext-errnctlr.md).

### Attributes

ERR\<n\>MISC0 is a 64-bit register.

## Field descriptions

### When FEAT_RASSA_CEC is not implemented or error record n does not record countable errors:

| Bits | Field |
| --- | --- |
| `[63:0]` | IMPLEMENTATION DEFINED |

#### IMPLEMENTATION DEFINED, bits [63:0]

**IMPLEMENTATION DEFINED** syndrome.

### When FEAT_RASSA_CEC16 is implemented and FEAT_RASSA_CECRP is not implemented:

| Bits | Field |
| --- | --- |
| `[63:48]` | IMPLEMENTATION DEFINED |
| `[47]` | OF |
| `[46:32]` | CEC |
| `[31:0]` | IMPLEMENTATION DEFINED |

#### IMPLEMENTATION DEFINED, bits [63:48]

**IMPLEMENTATION DEFINED** syndrome.

#### OF, bit [47]

Sticky overflow bit. Set to 1 when ERR\<n\>MISC0.CEC is incremented and wraps through zero.

| OF | Meaning |
| --- | --- |
| 0b0 | Counter has not overflowed. |
| 0b1 | Counter has overflowed. |

A direct write that modifies this field might indirectly set [ERR\<n\>STATUS](ext-errnstatus.md).OF to an **UNKNOWN** value and a direct write to [ERR\<n\>STATUS](ext-errnstatus.md).OF that clears it to zero might indirectly set this field to an **UNKNOWN** value.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### CEC, bits [46:32]

Corrected error count. Incremented for each Corrected error. It is **IMPLEMENTATION DEFINED** and might be **UNPREDICTABLE** whether Deferred and Uncorrected errors are counted.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### IMPLEMENTATION DEFINED, bits [31:0]

**IMPLEMENTATION DEFINED** syndrome.

### When FEAT_RASSA_CEC8 is implemented and FEAT_RASSA_CECRP is not implemented:

| Bits | Field |
| --- | --- |
| `[63:40]` | IMPLEMENTATION DEFINED |
| `[39]` | OF |
| `[38:32]` | CEC |
| `[31:0]` | IMPLEMENTATION DEFINED |

#### IMPLEMENTATION DEFINED, bits [63:40]

**IMPLEMENTATION DEFINED** syndrome.

#### OF, bit [39]

Sticky overflow bit. Set to 1 when ERR\<n\>MISC0.CEC is incremented and wraps through zero.

| OF | Meaning |
| --- | --- |
| 0b0 | Counter has not overflowed. |
| 0b1 | Counter has overflowed. |

A direct write that modifies this field might indirectly set [ERR\<n\>STATUS](ext-errnstatus.md).OF to an **UNKNOWN** value and a direct write to [ERR\<n\>STATUS](ext-errnstatus.md).OF that clears it to zero might indirectly set this field to an **UNKNOWN** value.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### CEC, bits [38:32]

Corrected error count. Incremented for each Corrected error. It is **IMPLEMENTATION DEFINED** and might be **UNPREDICTABLE** whether Deferred and Uncorrected errors are counted.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### IMPLEMENTATION DEFINED, bits [31:0]

**IMPLEMENTATION DEFINED** syndrome.

### When FEAT_RASSA_CEC16 is implemented and FEAT_RASSA_CECRP is implemented:

| Bits | Field |
| --- | --- |
| `[63]` | OFO |
| `[62:48]` | CECO |
| `[47]` | OFR |
| `[46:32]` | CECR |
| `[31:0]` | IMPLEMENTATION DEFINED |

#### OFO, bit [63]

Sticky overflow bit, other. Set to 1 when ERR\<n\>MISC0.CECO is incremented and wraps through zero.

| OFO | Meaning |
| --- | --- |
| 0b0 | Other counter has not overflowed. |
| 0b1 | Other counter has overflowed. |

A direct write that modifies this field might indirectly set [ERR\<n\>STATUS](ext-errnstatus.md).OF to an **UNKNOWN** value and a direct write to [ERR\<n\>STATUS](ext-errnstatus.md).OF that clears it to zero might indirectly set this field to an **UNKNOWN** value.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### CECO, bits [62:48]

Corrected error count, other. Incremented for each countable error that is not accounted for by incrementing ERR\<n\>MISC0.CECR.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### OFR, bit [47]

Sticky overflow bit, repeat. Set to 1 when ERR\<n\>MISC0.CECR is incremented and wraps through zero.

| OFR | Meaning |
| --- | --- |
| 0b0 | Repeat counter has not overflowed. |
| 0b1 | Repeat counter has overflowed. |

A direct write that modifies this field might indirectly set [ERR\<n\>STATUS](ext-errnstatus.md).OF to an **UNKNOWN** value and a direct write to [ERR\<n\>STATUS](ext-errnstatus.md).OF that clears it to zero might indirectly set this field to an **UNKNOWN** value.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### CECR, bits [46:32]

Corrected error count, repeat. Incremented for the first countable error, which also records other syndrome for the error, and subsequently for each countable error that matches the recorded other syndrome. Corrected errors are countable errors. It is **IMPLEMENTATION DEFINED** and might be **UNPREDICTABLE** whether Deferred and Uncorrected errors are countable errors.

> For example, the other syndrome might include the set and way information for an error detected in a cache. This might be recorded in the **IMPLEMENTATION DEFINED** ERR\<n\>MISC\<m\> fields on a first Corrected error. ERR\<n\>MISC0.CECR is then incremented for each subsequent Corrected Error in the same set and way.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### IMPLEMENTATION DEFINED, bits [31:0]

**IMPLEMENTATION DEFINED** syndrome.

### When FEAT_RASSA_CEC8 is implemented and FEAT_RASSA_CECRP is implemented:

| Bits | Field |
| --- | --- |
| `[63:48]` | IMPLEMENTATION DEFINED |
| `[47]` | OFO |
| `[46:40]` | CECO |
| `[39]` | OFR |
| `[38:32]` | CECR |
| `[31:0]` | IMPLEMENTATION DEFINED |

#### IMPLEMENTATION DEFINED, bits [63:48]

**IMPLEMENTATION DEFINED** syndrome.

#### OFO, bit [47]

Sticky overflow bit, other. Set to 1 when ERR\<n\>MISC0.CECO is incremented and wraps through zero.

| OFO | Meaning |
| --- | --- |
| 0b0 | Other counter has not overflowed. |
| 0b1 | Other counter has overflowed. |

A direct write that modifies this field might indirectly set [ERR\<n\>STATUS](ext-errnstatus.md).OF to an **UNKNOWN** value and a direct write to [ERR\<n\>STATUS](ext-errnstatus.md).OF that clears it to zero might indirectly set this field to an **UNKNOWN** value.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### CECO, bits [46:40]

Corrected error count, other. Incremented for each countable error that is not accounted for by incrementing ERR\<n\>MISC0.CECR.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### OFR, bit [39]

Sticky overflow bit, repeat. Set to 1 when ERR\<n\>MISC0.CECR is incremented and wraps through zero.

| OFR | Meaning |
| --- | --- |
| 0b0 | Repeat counter has not overflowed. |
| 0b1 | Repeat counter has overflowed. |

A direct write that modifies this field might indirectly set [ERR\<n\>STATUS](ext-errnstatus.md).OF to an **UNKNOWN** value and a direct write to [ERR\<n\>STATUS](ext-errnstatus.md).OF that clears it to zero might indirectly set this field to an **UNKNOWN** value.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### CECR, bits [38:32]

Corrected error count, repeat. Incremented for the first countable error, which also records other syndrome for the error, and subsequently for each countable error that matches the recorded other syndrome. Corrected errors are countable errors. It is **IMPLEMENTATION DEFINED** and might be **UNPREDICTABLE** whether Deferred and Uncorrected errors are countable errors.

> For example, the other syndrome might include the set and way information for an error detected in a cache. This might be recorded in the **IMPLEMENTATION DEFINED** ERR\<n\>MISC\<m\> fields on a first Corrected error. ERR\<n\>MISC0.CECR is then incremented for each subsequent Corrected Error in the same set and way.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### IMPLEMENTATION DEFINED, bits [31:0]

**IMPLEMENTATION DEFINED** syndrome.

## Accessing ERR<n>MISC0

Reads from ERR\<n\>MISC0 return an **IMPLEMENTATION DEFINED** value and writes have **IMPLEMENTATION DEFINED** behavior.

When the node that owns error record n implements FEAT_RASSA_PFG, [ERRPFGF[FirstRecordOfNode(n)]](ext-errnpfgf.md).MV is 1, and [ERR\<n\>STATUS](ext-errnstatus.md).MV is 0, then syndrome fields in this register that are not updated by the node when an injected error is reported are RW. See [ERR\<n\>PFGF](ext-errnpfgf.md).MV for more information.

Otherwise, and for other fields in this register, Arm recommends that:

- Syndrome fields for multiple errors, such as a corrected error counter, are RW.
- Other syndrome fields specific to the most recently recorded error are accessible as follows:
  - If [ERR\<n\>STATUS](ext-errnstatus.md).MV == 0, accesses to these fields are **UNKNOWN**/WI.
  - If [ERR\<n\>STATUS](ext-errnstatus.md).MV == 1, accesses to these fields are RO.

> These recommendations allow a counter to be reset in the presence of a persistent error, while preventing specific information, such as that identifying a FRU, from being lost if an error is detected while the previous error is being logged.

#### ERR<n>MISC0 can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| RAS | `0x020` + (64 * n) | ERR\<n\>MISC0 |

Accesses to this register are **RW**.
