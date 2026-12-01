# ERR<n>FR, n = 0 - 65534 — Error Record <n> Feature Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-errnfr.html)

Defines whether error record \<n\> is the first record owned by a node:

- If error record \<n\> is the first error record owned by a node, then ERR\<n\>FR.ED is not `0b00`.
- If error record \<n\> is not the first error record owned by a node, then ERR\<n\>FR.ED is `0b00`.

If error record \<n\> is the first record owned by the node, defines which of the common architecturally-defined features are implemented by the node and, of the implemented features, which are software programmable.

### Configuration

There are no configuration notes.

### Attributes

ERR\<n\>FR is a 64-bit register.

## Field descriptions

### When error record n is not implemented or error record n is not the first error record in the node:

| Bits | Field |
| --- | --- |
| `[63:56]` | RES0 |
| `[55]` | NCE |
| `[54:53]` | CE |
| `[52]` | DE |
| `[51]` | UEO |
| `[50]` | UER |
| `[49]` | UEU |
| `[48]` | UC |
| `[47:32]` | RES0 |
| `[31]` | FRX |
| `[30:4]` | RES0 |
| `[3:2]` | ERT |
| `[1:0]` | ED |

#### Bits [63:56]

Reserved, **RES0**.

#### NCE, bit [55] when ERR<n>FR.FRX == '1' and FEAT_RASSA_CEC is implemented

No countable errors. Describes whether this error record supports recording countable errors.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| NCE | Meaning |
| --- | --- |
| 0b0 | Records countable errors. |
| 0b1 | Does not record countable errors. |

When FEAT_RASSA_CEC is implemented, at least one error record owned by the node records countable errors.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### CE, bits [54:53] when ERR<n>FR.FRX == '1'

Corrected Error recording. Describes the types of Corrected errors the error record can record, if any.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CE | Meaning |
| --- | --- |
| 0b00 | Does not record Corrected errors. |
| 0b01 | Records only transient or persistent Corrected errors. That is, Corrected errors recorded by setting [ERR\<n\>STATUS](ext-errnstatus.md).CE to either `0b01` or `0b11`. |
| 0b10 | Records only non-specific Corrected errors. That is, Corrected errors recorded by setting [ERR\<n\>STATUS](ext-errnstatus.md).CE to `0b10`. |
| 0b11 | Records all types of Corrected error. |

FEAT_RASSA_CE implements the functionality identified by the values `0b01`, `0b10` and `0b11`.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### DE, bit [52] when ERR<n>FR.FRX == '1'

Deferred Error recording. Describes whether the error record supports recording Deferred errors.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| DE | Meaning |
| --- | --- |
| 0b0 | Does not record Deferred errors. |
| 0b1 | Records Deferred errors. |

FEAT_RASSA_DE implements the functionality identified by the value `0b1`.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### UEO, bit [51] when ERR<n>FR.FRX == '1'

Latent or Restartable Error recording. Describes whether the error record supports recording Latent or Restartable errors.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| UEO | Meaning |
| --- | --- |
| 0b0 | Does not record Latent or Restartable errors. |
| 0b1 | Records Latent or Restartable errors. |

FEAT_RASSA_UEO implements the functionality identified by the value `0b1`.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### UER, bit [50] when ERR<n>FR.FRX == '1'

Signaled or Recoverable Error recording. Describes whether the error record supports recording Signaled or Recoverable errors.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| UER | Meaning |
| --- | --- |
| 0b0 | Does not record Signaled or Recoverable errors. |
| 0b1 | Records Signaled or Recoverable errors. |

FEAT_RASSA_UER implements the functionality identified by the value `0b1`.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### UEU, bit [49] when ERR<n>FR.FRX == '1'

Unrecoverable Error recording. Describes whether the error record supports recording Unrecoverable errors.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| UEU | Meaning |
| --- | --- |
| 0b0 | Does not record Unrecoverable errors. |
| 0b1 | Records Unrecoverable errors. |

FEAT_RASSA_UEU implements the functionality identified by the value `0b1`.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### UC, bit [48] when ERR<n>FR.FRX == '1'

Uncontainable Error recording. Describes whether the error record supports recording Uncontainable errors.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| UC | Meaning |
| --- | --- |
| 0b0 | Does not record Uncontainable errors. |
| 0b1 | Records Uncontainable errors. |

FEAT_RASSA_UC implements the functionality identified by the value `0b1`.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### Bits [47:32]

Reserved, **RES0**.

#### FRX, bit [31] when RAS System Architecture v2 is implemented, error record n is implemented, and ERR<n>FR.ERT == '00'

Feature Register extension. Defines whether ERR\<n\>FR[63:48] describe architecturally-defined properties of this error record, including the supported error types.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| FRX | Meaning |
| --- | --- |
| 0b0 | ERR\<n\>FR[63:48] are **RES0**. |
| 0b1 | ERR\<n\>FR[63:48] are defined by the architecture. |

If ERR\<n\>FR.FRX is 0, error record \<n\> is implemented, and ERRFR[FirstRecordOfNode(n)].FRX is 1, then ERRFR[FirstRecordOfNode(n)][63:48] describe the architecturally-defined properties of all error records owned by the node.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### Bits [30:4]

Reserved, **RES0**.

#### ERT, bits [3:2] when RAS System Architecture v2 is implemented

Error Record Type. Defines the type of error record.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| ERT | Meaning |
| --- | --- |
| 0b00 | Error record \<n\> not implemented or is a normal record that is not the first error record of the node. |
| 0b01 | Error record \<n\> is a continuation record of the previous error record, \<n-1\>. |

All other values are reserved.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### ED, bits [1:0]

Error reporting and logging. Indicates error record \<n\> is not the first error record owned the node.

| ED | Meaning |
| --- | --- |
| 0b00 | Error record \<n\> is not implemented or is not the first error record owned by the node. |

Access to this field is **RO**.

### When error record n is the first error record in the node:

| Bits | Field |
| --- | --- |
| `[63:56]` | RES0 |
| `[55]` | NCE |
| `[54:53]` | CE |
| `[52]` | DE |
| `[51]` | UEO |
| `[50]` | UER |
| `[49]` | UEU |
| `[48]` | UC |
| `[47:32]` | IMPLEMENTATION DEFINED |
| `[31]` | FRX |
| `[30]` | CED |
| `[29]` | SRV |
| `[28]` | RV |
| `[27:26]` | DFI |
| `[25:24]` | TS |
| `[23:22]` | CI |
| `[21:20]` | INJ |
| `[19:18]` | CEO |
| `[17:16]` | DUI |
| `[15]` | RP |
| `[14:12]` | CEC |
| `[11:10]` | CFI |
| `[9:8]` | UE |
| `[7:6]` | FI |
| `[5:4]` | UI |
| `[3:2]` | IMPLEMENTATION DEFINED |
| `[1:0]` | ED |

#### Bits [63:56] when ERR<n>FR.FRX == '1'

Reserved, **RES0**.

#### Otherwise

Reserved for identifying **IMPLEMENTATION DEFINED** controls.

#### NCE, bit [55] when RAS System Architecture v2 is implemented, ERR<n>FR.FRX == '1', and FEAT_RASSA_CEC is implemented

No countable errors. Describes whether this error record supports recording countable errors.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| NCE | Meaning |
| --- | --- |
| 0b0 | Records countable errors. |
| 0b1 | Does not record countable errors. |

When FEAT_RASSA_CEC is implemented, at least one error record owned by the node records countable errors.

Access to this field is **RO**.

#### when ERR<n>FR.FRX == '1'

Reserved, **RES0**.

#### Otherwise

Reserved for identifying **IMPLEMENTATION DEFINED** controls.

#### CE, bits [54:53] when ERR<n>FR.FRX == '1'

Corrected Error recording. Describes the types of Corrected errors the node can record, if any.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CE | Meaning |
| --- | --- |
| 0b00 | Does not record Corrected errors. |
| 0b01 | Records only transient or persistent Corrected errors. That is, Corrected errors recorded by setting [ERR\<n\>STATUS](ext-errnstatus.md).CE to either `0b01` or `0b11`. |
| 0b10 | Records only non-specific Corrected errors. That is, Corrected errors recorded by setting [ERR\<n\>STATUS](ext-errnstatus.md).CE to `0b10`. |
| 0b11 | Records all types of Corrected error. |

FEAT_RASSA_CE implements the functionality identified by the values `0b01`, `0b10`, and `0b11`.

Access to this field is **RO**.

#### Otherwise

Reserved for identifying **IMPLEMENTATION DEFINED** controls.

#### DE, bit [52] when ERR<n>FR.FRX == '1'

Deferred Error recording. Describes whether the node supports recording Deferred errors.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| DE | Meaning |
| --- | --- |
| 0b0 | Does not record Deferred errors. |
| 0b1 | Records Deferred errors. |

FEAT_RASSA_DE implements the functionality identified by the value `0b1`.

Access to this field is **RO**.

#### Otherwise

Reserved for identifying **IMPLEMENTATION DEFINED** controls.

#### UEO, bit [51] when ERR<n>FR.FRX == '1'

Latent or Restartable Error recording. Describes whether the node supports recording Latent or Restartable errors.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| UEO | Meaning |
| --- | --- |
| 0b0 | Does not record Latent or Restartable errors. |
| 0b1 | Records Latent or Restartable errors. |

FEAT_RASSA_UEO implements the functionality identified by the value `0b1`.

Access to this field is **RO**.

#### Otherwise

Reserved for identifying **IMPLEMENTATION DEFINED** controls.

#### UER, bit [50] when ERR<n>FR.FRX == '1'

Signaled or Recoverable Error recording. Describes whether the node supports recording Signaled or Recoverable errors.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| UER | Meaning |
| --- | --- |
| 0b0 | Does not record Signaled or Recoverable errors. |
| 0b1 | Records Signaled or Recoverable errors. |

FEAT_RASSA_UER implements the functionality identified by the value `0b1`.

Access to this field is **RO**.

#### Otherwise

Reserved for identifying **IMPLEMENTATION DEFINED** controls.

#### UEU, bit [49] when ERR<n>FR.FRX == '1'

Unrecoverable Error recording. Describes whether the node supports recording Unrecoverable errors.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| UEU | Meaning |
| --- | --- |
| 0b0 | Does not record Unrecoverable errors. |
| 0b1 | Records Unrecoverable errors. |

FEAT_RASSA_UEU implements the functionality identified by the value `0b1`.

Access to this field is **RO**.

#### Otherwise

Reserved for identifying **IMPLEMENTATION DEFINED** controls.

#### UC, bit [48] when ERR<n>FR.FRX == '1'

Uncontainable Error recording. Describes whether the node supports recording Uncontainable errors.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| UC | Meaning |
| --- | --- |
| 0b0 | Does not record Uncontainable errors. |
| 0b1 | Records Uncontainable errors. |

FEAT_RASSA_UC implements the functionality identified by the value `0b1`.

Access to this field is **RO**.

#### Otherwise

Reserved for identifying **IMPLEMENTATION DEFINED** controls.

#### IMPLEMENTATION DEFINED, bits [47:32]

Reserved for identifying **IMPLEMENTATION DEFINED** controls.

#### FRX, bit [31]

Feature Register extension.

Defines whether ERR\<n\>FR[63:48] describe architecturally-defined properties of this error record or node, including the supported error types, or describe **IMPLEMENTATION DEFINED** properties.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| FRX | Meaning |
| --- | --- |
| 0b0 | ERR\<n\>FR[63:48] are **IMPLEMENTATION DEFINED**. |
| 0b1 | ERR\<n\>FR[63:48] are defined by the architecture. |

When ERR\<n\>FR.FRX is 1:

- If RAS System Architecture v2 is implemented and ERR\<m\>FR.FRX is 1 for other error records \<m\> owned by the same node, then ERR\<n\>FR[63:48] describe the architecturally-defined properties of error record \<n\> only, and ERR\<m\>FR[63:48] describe the properties for error record \<m\>.
- Otherwise, ERR\<n\>FR[63:48] describe the architecturally-defined properties of all error records owned by the node.

Access to this field is **RO**.

#### CED, bit [30] when FEAT_RASSA_CEC is implemented

Error counter disable. Indicates whether the node implements a control to disable any implemented Corrected error counters.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CED | Meaning |
| --- | --- |
| 0b0 | Error counter disable control is not implemented and the error counter(s) are always enabled. [ERR\<n\>CTLR](ext-errnctlr.md).CED is **RES0**. |
| 0b1 | Enabling and disabling of error counter(s) is supported and controlled by [ERR\<n\>CTLR](ext-errnctlr.md).CED. |

FEAT_RASSA_CED implements the functionality identified by the value `0b1`.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### SRV, bit [29]

Status Reset Value. Indicates how node \<n\> and each error record \<m\> owned by node \<n\> is reset.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SRV | Meaning |
| --- | --- |
| 0b0 | Node \<n\> and each error record \<m\> owned by node \<n\> are reset as follows:<br>• [ERR\<m\>STATUS](ext-errnstatus.md).{AV, V, MV} are set to {0, 0, 0} on a Cold reset and preserved on Error Recovery reset.<br>• [ERR\<n\>CTLR](ext-errnctlr.md).ED is set to an **IMPLEMENTATION DEFINED** value on a Cold reset and preserved on Error Recovery reset. |
| 0b1 | Node \<n\> and each error record \<m\> owned by node \<n\> are reset as follows:<br>• [ERR\<m\>STATUS](ext-errnstatus.md).{AV, V, MV} are set to architecturally **UNKNOWN** values on a Cold reset and preserved on Error Recovery reset.<br>• [ERR\<n\>CTLR](ext-errnctlr.md).ED is set to 0 on both Cold reset and Error Recovery reset. |

All other values are reserved.

FEAT_RASSA_SRV implements the functionality identified by the value `0b1`.

Access to this field is **RO**.

#### RV, bit [28]

Reset Valid. Indicates whether each error record \<m\> implemented by the node includes the Reset Valid flags, [ERR\<m\>STATUS](ext-errnstatus.md).{RV, RV2}.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| RV | Meaning |
| --- | --- |
| 0b0 | [ERR\<m\>STATUS](ext-errnstatus.md).{RV, RV2} are **RES0**. |
| 0b1 | [ERR\<m\>STATUS](ext-errnstatus.md).{RV, RV2} are R/W1C bits. See [ERR\<m\>STATUS](ext-errnstatus.md).{RV, RV2} for more information. |

All other values are reserved.

FEAT_RASSA_RV implements the functionality identified by the value `0b1`.

Access to this field is **RO**.

#### DFI, bits [27:26] when FEAT_RASSA_FHI is implemented

Fault handling interrupt for deferred errors control. Indicates whether the enabling and disabling of fault handling interrupts on deferred errors is supported by the node.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| DFI | Meaning |
| --- | --- |
| 0b00 | Does not support the enabling and disabling of fault handling interrupts on deferred errors. [ERR\<n\>CTLR](ext-errnctlr.md).DFI is **RES0**. |
| 0b10 | Enabling and disabling of fault handling interrupts on deferred errors is supported and controllable using [ERR\<n\>CTLR](ext-errnctlr.md).DFI. |
| 0b11 | Enabling and disabling of fault handling interrupts on deferred errors is supported, and controllable using [ERR\<n\>CTLR](ext-errnctlr.md).WDFI for writes and [ERR\<n\>CTLR](ext-errnctlr.md).RDFI for reads. |

All other values are reserved.

FEAT_RASSA_DFI implements the functionality identified by the values `0b10` and `0b11`.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### TS, bits [25:24]

Timestamp Extension. Indicates whether, for each error record \<m\> owned by this node, [ERR\<m\>MISC3](ext-errnmisc3.md) is used as the timestamp register, and, if it is, the timebase used by the timestamp.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| TS | Meaning |
| --- | --- |
| 0b00 | Does not support a timestamp register. |
| 0b01 | Implements a timestamp register in [ERR\<n\>MISC3](ext-errnmisc3.md) for each error record \<m\> owned by the node. The timestamp uses the same timebase as the system Generic Timer.<br>For an error record that has an affinity to a PE, this is the same timer that is visible through [CNTPCT_EL0](AArch64-cntpct_el0.md) at the highest Exception level on that PE. |
| 0b10 | Implements a timestamp register in [ERR\<m\>MISC3](ext-errnmisc3.md) for each error record \<m\> owned by the node. The timestamp uses an **IMPLEMENTATION DEFINED** timebase. |

All other values are reserved.

FEAT_RASSA_TS implements the functionality identified by the values `0b10` and `0b11`.

Access to this field is **RO**.

#### CI, bits [23:22]

Critical error interrupt. Indicates whether the critical error interrupt and associated controls are implemented by the node.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CI | Meaning |
| --- | --- |
| 0b00 | Does not support the critical error interrupt. [ERR\<n\>CTLR](ext-errnctlr.md).CI is **RES0**. |
| 0b01 | Critical error interrupt is supported and always enabled. [ERR\<n\>CTLR](ext-errnctlr.md).CI is **RES0**. |
| 0b10 | Critical error interrupt is supported and controllable using [ERR\<n\>CTLR](ext-errnctlr.md).CI. |

All other values are reserved.

FEAT_RASSA_CRI implements the functionality identified by the values `0b01` and `0b10`.

FEAT_RASSA_CI implements the functionality identified by the value `0b10`.

Access to this field is **RO**.

#### INJ, bits [21:20]

Fault Injection Extension. Indicates whether the Common Fault Injection Model Extension is implemented by the node.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| INJ | Meaning |
| --- | --- |
| 0b00 | Does not support the Common Fault Injection Model Extension. |
| 0b01 | Supports the Common Fault Injection Model Extension. See [ERR\<n\>PFGF](ext-errnpfgf.md) for more information. |

All other values are reserved.

FEAT_RASSA_PFG implements the functionality identified by the value `0b01`.

Access to this field is **RO**.

#### CEO, bits [19:18] when FEAT_RASSA_CEC is implemented

Corrected Error overwrite. Indicates the behavior of the node when a second or subsequent Corrected error is recorded and a first Corrected error has previously been recorded by an error record \<m\> owned by the node.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CEO | Meaning |
| --- | --- |
| 0b00 | Keeps the previous error syndrome. |
| 0b01 | If [ERR\<m\>STATUS](ext-errnstatus.md).OF is 1 before the Corrected error is counted, then the error record keeps the previous syndrome. Otherwise the previous syndrome is overwritten. |

All other values are reserved.

FEAT_RASSA_CEO implements the functionality identified by the value `0b01`

The second or subsequent Corrected error is counted by the Corrected error counter, regardless of the value of this field. If counting the error causes unsigned overflow of the counter, then [ERR\<m\>STATUS](ext-errnstatus.md).OF is set to 1.

This means that, if no other error is subsequently recorded that overwrites the syndrome:

- If ERR\<n\>FR.CEO is `0b00`, the error record holds the syndrome for the first recorded Corrected error.
- If ERR\<n\>FR.CEO is `0b01`, the error record holds the syndrome for the most recently recorded Corrected error before the counter overflows.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### DUI, bits [17:16] when FEAT_RASSA_ERI is implemented

Error recovery interrupt for deferred errors control. Indicates whether the enabling and disabling of error recovery interrupts on deferred errors is supported by the node.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| DUI | Meaning |
| --- | --- |
| 0b00 | Does not support the enabling and disabling of error recovery interrupts on deferred errors. [ERR\<n\>CTLR](ext-errnctlr.md).DUI is **RES0**. |
| 0b10 | Enabling and disabling of error recovery interrupts on deferred errors is supported and controllable using [ERR\<n\>CTLR](ext-errnctlr.md).DUI. |
| 0b11 | Enabling and disabling of error recovery interrupts on deferred errors is supported, and controllable using [ERR\<n\>CTLR](ext-errnctlr.md).WDUI for writes and [ERR\<n\>CTLR](ext-errnctlr.md).RDUI for reads. |

All other values are reserved.

FEAT_RASSA_DUI implements the functionality identified by the values `0b10` and `0b11`.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### RP, bit [15] when FEAT_RASSA_CEC is implemented

Repeat counter. Indicates whether the node implements a second Corrected error counter in [ERR\<m\>MISC0](ext-errnmisc0.md) for each error record \<m\> owned by the node that can record countable errors.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| RP | Meaning |
| --- | --- |
| 0b0 | Implements a single Corrected error counter in [ERR\<m\>MISC0](ext-errnmisc0.md) for each error record \<m\> owned by the node that can record countable errors. |
| 0b1 | Implements a first (repeat) counter and a second (other) counter in [ERR\<m\>MISC0](ext-errnmisc0.md) for each error record \<m\> owned by the node that can record countable errors. The repeat counter is the same size as the primary error counter. |

All other values are reserved.

FEAT_RASSA_CECRP implements the functionality identified by the value `0b1`.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### CEC, bits [14:12]

Corrected Error Counter. Indicates whether the node implements the standard format Corrected error counter mechanisms in [ERR\<m\>MISC0](ext-errnmisc0.md) for each error record \<m\> owned by the node that can record countable errors.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CEC | Meaning |
| --- | --- |
| 0b000 | Does not implement the standard format Corrected error counter model. |
| 0b010 | Implements an 8-bit Corrected error counter in [ERR\<m\>MISC0](ext-errnmisc0.md)[39:32] for each error record \<m\> owned by the node that can record countable errors. |
| 0b100 | Implements a 16-bit Corrected error counter in [ERR\<m\>MISC0](ext-errnmisc0.md)[47:32] for each error record \<m\> owned by the node that can record countable errors. |

All other values are reserved.

FEAT_RASSA_CEC implements the functionality identified by the values `0b010` and `0b100`.

FEAT_RASSA_CEC8 implements the functionality identified by the value `0b010`.

FEAT_RASSA_CEC16 implements the functionality identified by the value `0b100`.

> Implementations might include other error counter models, or might include the standard format model and not indicate this in ERR\<n\>FR.

Access to this field is **RO**.

#### CFI, bits [11:10] when FEAT_RASSA_FHI is implemented

Fault handling interrupt for corrected errors control. Indicates whether the enabling and disabling of fault handling interrupts on corrected errors is supported by the node.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CFI | Meaning |
| --- | --- |
| 0b00 | Does not support the enabling and disabling of fault handling interrupts on corrected errors. [ERR\<n\>CTLR](ext-errnctlr.md).CFI is **RES0**. |
| 0b10 | Enabling and disabling of fault handling interrupts on corrected errors is supported and controllable using [ERR\<n\>CTLR](ext-errnctlr.md).CFI. |
| 0b11 | Enabling and disabling of fault handling interrupts on corrected errors is supported, and controllable using [ERR\<n\>CTLR](ext-errnctlr.md).WCFI for writes and [ERR\<n\>CTLR](ext-errnctlr.md).RCFI for reads. |

All other values are reserved.

FEAT_RASSA_CFI implements the functionality identified by the values `0b10` and `0b11`.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

#### UE, bits [9:8]

In-band error response (External abort). Indicates whether the in-band error response and associated controls are implemented by the node.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| UE | Meaning |
| --- | --- |
| 0b00 | Does not support the in-band error response. [ERR\<n\>CTLR](ext-errnctlr.md).UE is **RES0**. |
| 0b01 | In-band error response is supported and always enabled. [ERR\<n\>CTLR](ext-errnctlr.md).UE is **RES0**. |
| 0b10 | In-band error response is supported and controllable using [ERR\<n\>CTLR](ext-errnctlr.md).UE. |
| 0b11 | In-band error response is supported, and controllable using [ERR\<n\>CTLR](ext-errnctlr.md).WUE for writes and [ERR\<n\>CTLR](ext-errnctlr.md).RUE for reads. |

FEAT_RASSA_EA implements the functionality identified by the values `0b01`, `0b10`, and `0b11`.

FEAT_RASSA_UE_CTRL implements the functionality identified by the values `0b10` and `0b11`.

It is **IMPLEMENTATION DEFINED** whether an uncorrected error that is deferred and recorded as Deferred error, but is not deferred to the Requester, will signal an in-band error response to the Requester.

Access to this field is **RO**.

#### FI, bits [7:6]

Fault handling interrupt. Indicates whether the fault handling interrupt and associated controls are implemented by the node.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| FI | Meaning |
| --- | --- |
| 0b00 | Does not support the fault handling interrupt. [ERR\<n\>CTLR](ext-errnctlr.md).FI is **RES0**. |
| 0b01 | Fault handling interrupt is supported and always enabled. [ERR\<n\>CTLR](ext-errnctlr.md).FI is **RES0**. |
| 0b10 | Fault handling interrupt is supported and controllable using [ERR\<n\>CTLR](ext-errnctlr.md).FI. |
| 0b11 | Fault handling interrupt is supported, and controllable using [ERR\<n\>CTLR](ext-errnctlr.md).WFI for writes and [ERR\<n\>CTLR](ext-errnctlr.md).RFI for reads. |

FEAT_RASSA_FHI implements the functionality identified by the values `0b01`, `0b10`, and `0b11`.

FEAT_RASSA_FI implements the functionality identified by the values `0b10` and `0b11`.

Access to this field is **RO**.

#### UI, bits [5:4]

Error recovery interrupt for uncorrected errors. Indicates whether the error handling interrupt and associated controls are implemented by the node.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| UI | Meaning |
| --- | --- |
| 0b00 | Does not support the error handling interrupt. [ERR\<n\>CTLR](ext-errnctlr.md).UI is **RES0**. |
| 0b01 | Error handling interrupt is supported and always enabled. [ERR\<n\>CTLR](ext-errnctlr.md).UI is **RES0**. |
| 0b10 | Error handling interrupt is supported and controllable using [ERR\<n\>CTLR](ext-errnctlr.md).UI. |
| 0b11 | Error handling interrupt is supported, and controllable using [ERR\<n\>CTLR](ext-errnctlr.md).WUI for writes and [ERR\<n\>CTLR](ext-errnctlr.md).RUI for reads. |

FEAT_RASSA_ERI implements the functionality identified by the values `0b01`, `0b10`, and `0b11`.

FEAT_RASSA_UI implements the functionality identified by the values `0b10` and `0b11`.

Access to this field is **RO**.

#### IMPLEMENTATION DEFINED, bits [3:2]

**IMPLEMENTATION DEFINED**.

#### ED, bits [1:0]

Error reporting and logging. Indicates error record \<n\> is a normal record and the first record owned the node, and whether the node implements the controls for enabling and disabling error reporting and logging.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| ED | Meaning |
| --- | --- |
| 0b01 | Error reporting and logging always enabled. [ERR\<n\>CTLR](ext-errnctlr.md).ED is **RES0**. |
| 0b10 | Error reporting and logging is controllable using [ERR\<n\>CTLR](ext-errnctlr.md).ED. |

All other values are reserved.

FEAT_RASSA_ED implements the functionality identified by the value `0b10`

Access to this field is **RO**.

### When error record <n> is a proxy for a RAS agent:

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31:4]` | RES0 |
| `[3:2]` | ERT |
| `[1:0]` | ED |

#### Bits [63:4]

Reserved, **RES0**.

#### ERT, bits [3:2]

Error Record Type. Defines the type of error record.

| ERT | Meaning |
| --- | --- |
| 0b01 | Error record is a proxy for a RAS agent. |

All other values are reserved.

Access to this field is **RO**.

#### ED, bits [1:0]

Error reporting and logging. Indicates error record \<n\> is not a true error record.

| ED | Meaning |
| --- | --- |
| 0b11 | Error record \<n\> is not an error record. |

Access to this field is **RO**.

## Accessing ERR<n>FR

#### ERR<n>FR can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| RAS | `0x000` + (64 * n) | ERR\<n\>FR |

Accesses to this register are **RO**.
