# ERR<n>MISC1, n = 0 - 65534 — Error Record <n> Miscellaneous Register 1

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-errnmisc1.html)

**IMPLEMENTATION DEFINED** error syndrome register. The miscellaneous syndrome registers might contain:

- Information to locate where the error was detected.
- If the error was detected within a FRU, the identity of the FRU.
- A Corrected error counter or counters.
- Other state information not present in the corresponding status and address registers.

### Configuration

This register is present only when error record n is implemented. Otherwise, direct accesses to ERR\<n\>MISC1 are **RES0**.

[ERRFR[FirstRecordOfNode(n)]](ext-errnfr.md) describes the features implemented by the node that owns error record \<n\>. FirstRecordOfNode(n) is the index of the first error record owned by the same node as error record \<n\>. If the node owns a single record then FirstRecordOfNode(n) = n.

For **IMPLEMENTATION DEFINED** fields in ERR\<n\>MISC1, writing zero returns the error record to an initial quiescent state.

In particular, if any **IMPLEMENTATION DEFINED** syndrome fields might generate a Fault Handling or Error Recovery Interrupt request, writing zero is sufficient to deactivate the Interrupt request.

Fields that are read-only, nonzero, and ignore writes are compliant with this requirement.

> Arm recommends that any **IMPLEMENTATION DEFINED** syndrome field that can generate a Fault Handling, Error Recovery, Critical, or **IMPLEMENTATION DEFINED**, interrupt request is disabled at Cold reset and is enabled by software writing an **IMPLEMENTATION DEFINED** nonzero value to an **IMPLEMENTATION DEFINED** field in [ERRCTLR[FirstRecordOfNode(n)]](ext-errnctlr.md).

### Attributes

ERR\<n\>MISC1 is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:0]` | IMPLEMENTATION DEFINED |

#### IMPLEMENTATION DEFINED, bits [63:0]

**IMPLEMENTATION DEFINED** syndrome.

## Accessing ERR<n>MISC1

Reads from ERR\<n\>MISC1 return an **IMPLEMENTATION DEFINED** value and writes have **IMPLEMENTATION DEFINED** behavior.

When the node that owns error record n implements FEAT_RASSA_PFG, [ERRPFGF[FirstRecordOfNode(n)]](ext-errnpfgf.md).MV is 1, and [ERR\<n\>STATUS](ext-errnstatus.md).MV is 0, then syndrome fields in this register that are not updated by the node when an injected error is reported are RW. See [ERR\<n\>PFGF](ext-errnpfgf.md).MV for more information.

Otherwise, and for other fields in this register, Arm recommends that:

- Syndrome fields for multiple errors, such as a corrected error counter, are RW.
- Other syndrome fields specific to the most recently recorded error are accessible as follows:
  - If [ERR\<n\>STATUS](ext-errnstatus.md).MV == 0, accesses to these fields are **UNKNOWN**/WI.
  - If [ERR\<n\>STATUS](ext-errnstatus.md).MV == 1, accesses to these fields are RO.

> These recommendations allow a counter to be reset in the presence of a persistent error, while preventing specific information, such as that identifying a FRU, from being lost if an error is detected while the previous error is being logged.

#### ERR<n>MISC1 can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| RAS | `0x028` + (64 * n) | ERR\<n\>MISC1 |

Accesses to this register are **RW**.
