# ERR<n>PFGCTL, n = 0 - 65534 — Error Record <n> Pseudo-fault Generation Control Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-errnpfgctl.html)

Enables controlled fault generation.

### Configuration

This register is present only when error record n is implemented, the node that owns error record n implements the Common Fault Injection Model Extension, and error record n is the first error record in the node. Otherwise, direct accesses to ERR\<n\>PFGCTL are **RES0**.

[ERR\<n\>PFGF](ext-errnpfgf.md) describes the Common Fault Injection features implemented by the node.

[ERR\<n\>FR](ext-errnfr.md) describes the features implemented by the node.

### Attributes

ERR\<n\>PFGCTL is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31]` | CDNEN |
| `[30]` | R |
| `[29:13]` | RES0 |
| `[12]` | MV |
| `[11]` | AV |
| `[10]` | PN |
| `[9]` | ER |
| `[8]` | CI |
| `[7:6]` | CE |
| `[5]` | DE |
| `[4]` | UEO |
| `[3]` | UER |
| `[2]` | UEU |
| `[1]` | UC |
| `[0]` | OF |

#### Bits [63:32]

Reserved, **RES0**.

#### CDNEN, bit [31]

Countdown Enable. Controls transfers of the value held in [ERR\<n\>PFGCDN](ext-errnpfgcdn.md) to the Error Generation Counter and enables this counter.

| CDNEN | Meaning |
| --- | --- |
| 0b0 | The Error Generation Counter is disabled. |
| 0b1 | The Error Generation Counter is enabled. On a write of 1 to this field, the Error Generation Counter is set to [ERR\<n\>PFGCDN](ext-errnpfgcdn.md).CDN. |

The reset behavior of this field is:

- On a Cold reset, this field resets to `'0'`.

#### R, bit [30] when ERR<n>PFGF.R == '1'

Restart. Controls whether the Error Generation Counter restarts or stops counting on reaching zero.

| R | Meaning |
| --- | --- |
| 0b0 | On reaching zero, the Error Generation Counter will stop counting. |
| 0b1 | On reaching zero, the Error Generation Counter is set to [ERR\<n\>PFGCDN](ext-errnpfgcdn.md).CDN. |

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [29:13]

Reserved, **RES0**.

#### MV, bit [12] when ERR<n>PFGF.MV == '1'

Miscellaneous syndrome. The value written to [ERR\<n\>STATUS](ext-errnstatus.md).MV when an injected error is recorded.

| MV | Meaning |
| --- | --- |
| 0b0 | [ERR\<n\>STATUS](ext-errnstatus.md).MV is set to 0 when an injected error is recorded. |
| 0b1 | [ERR\<n\>STATUS](ext-errnstatus.md).MV is set to 1 when an injected error is recorded. |

The reset behavior of this field is:

- On an Error recovery reset, this field resets to an architecturally **UNKNOWN** value.

When the node always sets ERR\<n\>STATUS.MV to 1 when an injected error is recorded, access to this field is **RAO/WI**.

#### when the node always sets ERR<n>STATUS.MV to 1 when an injected error is recorded and this field is RAO/WI

Reserved, RAO/WI.

#### Otherwise

Reserved, **RES0**.

#### AV, bit [11] when ERR<n>PFGF.AV == '1'

Address syndrome. The value written to [ERR\<n\>STATUS](ext-errnstatus.md).AV when an injected error is recorded.

| AV | Meaning |
| --- | --- |
| 0b0 | [ERR\<n\>STATUS](ext-errnstatus.md).AV is set to 0 when an injected error is recorded. |
| 0b1 | [ERR\<n\>STATUS](ext-errnstatus.md).AV is set to 1 when an injected error is recorded. |

The reset behavior of this field is:

- On an Error recovery reset, this field resets to an architecturally **UNKNOWN** value.

When the node always sets ERR\<n\>STATUS.AV to 1 when an injected error is recorded, access to this field is **RAO/WI**.

#### when the node always sets ERR<n>STATUS.AV to 1 when an injected error is recorded and this field is RAO/WI

Reserved, RAO/WI.

#### Otherwise

Reserved, **RES0**.

#### PN, bit [10] when ERR<n>PFGF.PN == '1'

Poison flag. The value written to [ERR\<n\>STATUS](ext-errnstatus.md).PN when an injected error is recorded.

| PN | Meaning |
| --- | --- |
| 0b0 | [ERR\<n\>STATUS](ext-errnstatus.md).PN is set to 0 when an injected error is recorded. |
| 0b1 | [ERR\<n\>STATUS](ext-errnstatus.md).PN is set to 1 when an injected error is recorded. |

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### ER, bit [9] when ERR<n>PFGF.ER == '1'

Error Reported flag. The value written to [ERR\<n\>STATUS](ext-errnstatus.md).ER when an injected error is recorded.

| ER | Meaning |
| --- | --- |
| 0b0 | [ERR\<n\>STATUS](ext-errnstatus.md).ER is set to 0 when an injected error is recorded. |
| 0b1 | [ERR\<n\>STATUS](ext-errnstatus.md).ER is set to 1 when an injected error is recorded. |

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### CI, bit [8] when ERR<n>PFGF.CI == '1'

Critical Error flag. The value written to [ERR\<n\>STATUS](ext-errnstatus.md).CI when an injected error is recorded.

| CI | Meaning |
| --- | --- |
| 0b0 | [ERR\<n\>STATUS](ext-errnstatus.md).CI is set to 0 when an injected error is recorded. |
| 0b1 | [ERR\<n\>STATUS](ext-errnstatus.md).CI is set to 1 when an injected error is recorded. |

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### CE, bits [7:6] when ERR<n>PFGF.CE != '00'

Corrected Error generation enable. Controls the type of injected Corrected error generated by the fault injection feature of the node.

| CE | Meaning | Applies when |
| --- | --- | --- |
| 0b00 | An injected Corrected error will not be generated by the fault injection feature of the node. |  |
| 0b01 | An injected non-specific Corrected error is generated in the fault injection state. [ERR\<n\>STATUS](ext-errnstatus.md).CE is set to `0b10` when the injected error is recorded. | When ERR\<n\>PFGF.CE == '01' |
| 0b10 | An injected transient Corrected error is generated in the fault injection state. [ERR\<n\>STATUS](ext-errnstatus.md).CE is set to `0b01` when the injected error is recorded. | When ERR\<n\>PFGF.CE == '11' |
| 0b11 | An injected persistent Corrected error is generated in the fault injection state. [ERR\<n\>STATUS](ext-errnstatus.md).CE is set to `0b11` when the injected error is recorded. | When ERR\<n\>PFGF.CE == '11' |

The set of permitted values for this field is defined by [ERR\<n\>PFGF](ext-errnpfgf.md).CE.

The node enters the fault injection state when the Error Generation Counter decrements to zero. It is **IMPLEMENTATION DEFINED** whether the injected error is generated when the error is generated on an access to the component in the fault injection state and the data is not consumed.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### DE, bit [5] when ERR<n>PFGF.DE == '1'

Deferred Error generation enable. Controls whether an injected Deferred error is generated by the fault injection feature of the node.

| DE | Meaning |
| --- | --- |
| 0b0 | An injected Deferred error will not be generated by the fault generation feature of the node. |
| 0b1 | An injected Deferred error is generated in the fault injection state. |

The node enters the fault injection state when the Error Generation Counter decrements to zero. It is **IMPLEMENTATION DEFINED** whether the injected error is generated when the error is generated on an access to the component in the fault injection state and the data is not consumed.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### UEO, bit [4] when ERR<n>PFGF.UEO == '1'

Latent or Restartable Error generation enable. Controls whether an injected Latent or Restartable error is generated by the fault injection feature of the node.

| UEO | Meaning |
| --- | --- |
| 0b0 | An injected Latent or Restartable error will not be generated by the fault generation feature of the node. |
| 0b1 | An injected Latent or Restartable error is generated in the fault injection state. |

The node enters the fault injection state when the Error Generation Counter decrements to zero. It is **IMPLEMENTATION DEFINED** whether the injected error is generated when the error is generated on an access to the component in the fault injection state and the data is not consumed.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### UER, bit [3] when ERR<n>PFGF.UER == '1'

Signaled or Recoverable Error generation enable. Controls whether an injected Signaled or Recoverable error is generated by the fault injection feature of the node.

| UER | Meaning |
| --- | --- |
| 0b0 | An injected Signaled or Recoverable error will not be generated by the fault generation feature of the node. |
| 0b1 | An injected Signaled or Recoverable error is generated in the fault injection state. |

The node enters the fault injection state when the Error Generation Counter decrements to zero. It is **IMPLEMENTATION DEFINED** whether the injected error is generated when the error is generated on an access to the component in the fault injection state and the data is not consumed.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### UEU, bit [2] when ERR<n>PFGF.UEU == '1'

Unrecoverable Error generation enable. Controls whether an injected Unrecoverable error is generated by the fault injection feature of the node.

| UEU | Meaning |
| --- | --- |
| 0b0 | An injected Unrecoverable error will not be generated by the fault generation feature of the node. |
| 0b1 | An injected Unrecoverable error is generated in the fault injection state. |

The node enters the fault injection state when the Error Generation Counter decrements to zero. It is **IMPLEMENTATION DEFINED** whether the injected error is generated when the error is generated on an access to the component in the fault injection state and the data is not consumed.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### UC, bit [1] when ERR<n>PFGF.UC == '1'

Uncontainable Error generation enable. Controls whether an injected Uncontainable error is generated by the fault injection feature of the node.

| UC | Meaning |
| --- | --- |
| 0b0 | An injected Uncontainable error will not be generated by the fault generation feature of the node. |
| 0b1 | An injected Uncontainable error is generated in the fault injection state. |

The node enters the fault injection state when the Error Generation Counter decrements to zero. It is **IMPLEMENTATION DEFINED** whether the injected error is generated when the error is generated on an access to the component in the fault injection state and the data is not consumed.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### OF, bit [0] when ERR<n>PFGF.OF == '1'

Overflow flag. The value written to [ERR\<n\>STATUS](ext-errnstatus.md).OF when an injected error is recorded.

| OF | Meaning |
| --- | --- |
| 0b0 | [ERR\<n\>STATUS](ext-errnstatus.md).OF is set to 0 when an injected error is recorded. |
| 0b1 | [ERR\<n\>STATUS](ext-errnstatus.md).OF is set to 1 when an injected error is recorded. |

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

## Accessing ERR<n>PFGCTL

This section shows the offset of ERR\<n\>PFGCTL in an error record group when FEAT_RASSA_4KB_GRP is implemented. If FEAT_RASSA_16KB_GRP or FEAT_RASSA_64KB_GRP is implemented, or ERR\<n\>PFGCTL is accessed in a fault injection group, see RAS memory-mapped error record groups for the offset of ERR\<n\>PFGCTL.

#### ERR<n>PFGCTL can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| RAS | `0x808` + (64 * n) | ERR\<n\>PFGCTL |

Accesses to this register are **RW**.
