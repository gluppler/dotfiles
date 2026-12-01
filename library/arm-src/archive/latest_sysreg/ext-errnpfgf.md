# ERR<n>PFGF, n = 0 - 65534 — Error Record <n> Pseudo-fault Generation Feature Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-errnpfgf.html)

Defines which common architecturally-defined fault generation features are implemented.

### Configuration

This register is present only when error record n is implemented, the node that owns error record n implements the Common Fault Injection Model Extension, and error record n is the first error record in the node. Otherwise, direct accesses to ERR\<n\>PFGF are **RES0**.

[ERR\<n\>FR](ext-errnfr.md) describes the features implemented by the node.

### Attributes

ERR\<n\>PFGF is a 64-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[63:32]` | RES0 |
| `[31]` | RES0 |
| `[30]` | R |
| `[29]` | SYN |
| `[28]` | NA |
| `[27:13]` | RES0 |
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

#### Bits [63:31]

Reserved, **RES0**.

#### R, bit [30]

Restartable. Support for Error Generation Counter restart mode.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| R | Meaning |
| --- | --- |
| 0b0 | The node does not support this feature. [ERR\<n\>PFGCTL](ext-errnpfgctl.md).R is **RES0**. |
| 0b1 | Error Generation Counter restart mode is implemented and is controlled by [ERR\<n\>PFGCTL](ext-errnpfgctl.md).R. [ERR\<n\>PFGCTL](ext-errnpfgctl.md).R is a read/write field. |

Access to this field is **RO**.

#### SYN, bit [29]

Syndrome. Fault syndrome injection.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SYN | Meaning |
| --- | --- |
| 0b0 | When an injected error is recorded, the node sets [ERR\<n\>STATUS](ext-errnstatus.md).{IERR, SERR} to **IMPLEMENTATION DEFINED** values. [ERR\<n\>STATUS](ext-errnstatus.md).{IERR, SERR} are **UNKNOWN** when [ERR\<n\>STATUS](ext-errnstatus.md).V is 0. |
| 0b1 | When an injected error is recorded, the node does not update the [ERR\<n\>STATUS](ext-errnstatus.md).{IERR, SERR} fields. [ERR\<n\>STATUS](ext-errnstatus.md).{IERR, SERR} are writable when [ERR\<n\>STATUS](ext-errnstatus.md).V is 0. |

> If ERR\<n\>PFGF.SYN is 1 then software can write specific values into the [ERR\<n\>STATUS](ext-errnstatus.md).{IERR, SERR} fields when setting up a fault injection event. The sets of values that can be written to these fields is **IMPLEMENTATION DEFINED**.

Access to this field is **RO**.

#### NA, bit [28]

No access required. Defines whether this component fakes detection of the error on an access to the component or spontaneously in the fault injection state.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| NA | Meaning |
| --- | --- |
| 0b0 | The component fakes detection of the error on an access to the component. |
| 0b1 | The component fakes detection of the error spontaneously in the fault injection state. |

Access to this field is **RO**.

#### Bits [27:13]

Reserved, **RES0**.

#### MV, bit [12]

Miscellaneous syndrome.

Defines whether software can control all or part of the syndrome recorded in the ERR\<n\>MISC\<m\> registers when an injected error is recorded.

It is **IMPLEMENTATION DEFINED** which ERR\<n\>MISC\<m\> syndrome fields, if any, are updated by the node when an injected error is recorded. Some syndrome fields might always be updated by the node when an error, including an injected error, is recorded. For example, a corrected error counter might always be updated when any countable error, including a injected countable error, is recorded.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| MV | Meaning |
| --- | --- |
| 0b0 | When an injected error is recorded, the node might update the ERR\<n\>MISC\<m\> registers:<br>• If any syndrome is recorded by the node in the ERR\<n\>MISC\<m\> registers, then [ERR\<n\>STATUS](ext-errnstatus.md).MV is set to 1.<br>• Otherwise, [ERR\<n\>STATUS](ext-errnstatus.md).MV is unchanged.<br>If the node always sets [ERR\<n\>STATUS](ext-errnstatus.md).MV to 1 when recording an injected error then [ERR\<n\>PFGCTL](ext-errnpfgctl.md).MV might be RAO/WI. Otherwise [ERR\<n\>PFGCTL](ext-errnpfgctl.md).MV is **RES0**. |
| 0b1 | When an injected error is recorded, the node might update some, but not all ERR\<n\>MISC\<m\> syndrome fields:<br>• If any syndrome is recorded by the node in the ERR\<n\>MISC\<m\> registers, then [ERR\<n\>STATUS](ext-errnstatus.md).MV is set to 1.<br>• Otherwise, [ERR\<n\>STATUS](ext-errnstatus.md).MV is set to [ERR\<n\>PFGCTL](ext-errnpfgctl.md).MV.<br>ERR\<n\>MISC\<m\> syndrome fields that are not updated by the node are writable when [ERR\<n\>STATUS](ext-errnstatus.md).MV is 0.<br>If the node always sets [ERR\<n\>STATUS](ext-errnstatus.md).MV to 1 when recording an injected error then [ERR\<n\>PFGCTL](ext-errnpfgctl.md).MV is RAO/WI. Otherwise [ERR\<n\>PFGCTL](ext-errnpfgctl.md).MV is a read/write field. |

If ERR\<n\>PFGF.MV is 1, software can write specific additional syndrome values into the ERR\<n\>MISC\<m\> registers when setting up a fault injection event. The permitted values that can be written to these registers are **IMPLEMENTATION DEFINED**.

Access to this field is **RO**.

#### AV, bit [11]

Address syndrome. Defines whether software can control the address recorded in [ERR\<n\>ADDR](ext-errnaddr.md) when an injected error is recorded.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| AV | Meaning |
| --- | --- |
| 0b0 | When an injected error is recorded, the node might record an address in [ERR\<n\>ADDR](ext-errnaddr.md). If an address is recorded in [ERR\<n\>ADDR](ext-errnaddr.md), then [ERR\<n\>STATUS](ext-errnstatus.md).AV is set to 1. Otherwise, [ERR\<n\>ADDR](ext-errnaddr.md) and [ERR\<n\>STATUS](ext-errnstatus.md).AV are unchanged.<br>If the node always records an address and sets [ERR\<n\>STATUS](ext-errnstatus.md).AV to 1 when recording an injected error then [ERR\<n\>PFGCTL](ext-errnpfgctl.md).AV might be RAO/WI. Otherwise [ERR\<n\>PFGCTL](ext-errnpfgctl.md).AV is **RES0**. |
| 0b1 | When an injected error is recorded, the node does not update [ERR\<n\>ADDR](ext-errnaddr.md) and does one of:<br>• Sets [ERR\<n\>STATUS](ext-errnstatus.md).AV to [ERR\<n\>PFGCTL](ext-errnpfgctl.md).AV. [ERR\<n\>PFGCTL](ext-errnpfgctl.md).AV is a read/write field.<br>• Sets [ERR\<n\>STATUS](ext-errnstatus.md).AV to 1. [ERR\<n\>PFGCTL](ext-errnpfgctl.md).AV is RAO/WI.<br>[ERR\<n\>ADDR](ext-errnaddr.md) is writable when [ERR\<n\>STATUS](ext-errnstatus.md).AV is 0. |

If ERR\<n\>PFGF.AV is 1 then software can write a specific address value into [ERR\<n\>ADDR](ext-errnaddr.md) when setting up a fault injection event.

Access to this field is **RO**.

#### PN, bit [10] when the node supports this flag

Poison flag. Describes how the fault generation feature of the node sets the [ERR\<n\>STATUS](ext-errnstatus.md).PN status flag.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| PN | Meaning |
| --- | --- |
| 0b0 | When an injected error is recorded, it is **IMPLEMENTATION DEFINED** whether the node sets [ERR\<n\>STATUS](ext-errnstatus.md).PN to 1. [ERR\<n\>PFGCTL](ext-errnpfgctl.md).PN is **RES0**. |
| 0b1 | When an injected error is recorded, [ERR\<n\>STATUS](ext-errnstatus.md).PN is set to [ERR\<n\>PFGCTL](ext-errnpfgctl.md).PN. [ERR\<n\>PFGCTL](ext-errnpfgctl.md).PN is a read/write field. |

This behavior replaces the architecture-defined rules for setting the [ERR\<n\>STATUS](ext-errnstatus.md).PN bit.

Access to this field is **RO**.

#### Otherwise

Reserved, RAZ.

#### ER, bit [9] when the node supports this flag

Error Reported flag. Describes how the fault generation feature of the node sets the [ERR\<n\>STATUS](ext-errnstatus.md).ER status flag.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| ER | Meaning |
| --- | --- |
| 0b0 | When an injected error is recorded, the node sets [ERR\<n\>STATUS](ext-errnstatus.md).ER according to the architecture-defined rules for setting the ER field. [ERR\<n\>PFGCTL](ext-errnpfgctl.md).ER is **RES0**. |
| 0b1 | When an injected error is recorded, [ERR\<n\>STATUS](ext-errnstatus.md).ER is set to [ERR\<n\>PFGCTL](ext-errnpfgctl.md).ER. This behavior replaces the architecture-defined rules for setting the ER bit. [ERR\<n\>PFGCTL](ext-errnpfgctl.md).ER is a read/write field. |

Access to this field is **RO**.

#### Otherwise

Reserved, RAZ.

#### CI, bit [8] when the node supports this flag

Critical Error flag. Describes how the fault generation feature of the node sets the [ERR\<n\>STATUS](ext-errnstatus.md).CI status flag.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CI | Meaning |
| --- | --- |
| 0b0 | When an injected error is recorded, it is **IMPLEMENTATION DEFINED** whether the node sets [ERR\<n\>STATUS](ext-errnstatus.md).CI to 1. [ERR\<n\>PFGCTL](ext-errnpfgctl.md).CI is **RES0**. |
| 0b1 | When an injected error is recorded, [ERR\<n\>STATUS](ext-errnstatus.md).CI is set to [ERR\<n\>PFGCTL](ext-errnpfgctl.md).CI. [ERR\<n\>PFGCTL](ext-errnpfgctl.md).CI is a read/write field. |

This behavior replaces the architecture-defined rules for setting the [ERR\<n\>STATUS](ext-errnstatus.md).CI bit.

Access to this field is **RO**.

#### Otherwise

Reserved, RAZ.

#### CE, bits [7:6] when the node supports this type of error

Corrected Error generation. Describes the types of Corrected error that the fault generation feature of the node can generate.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CE | Meaning |
| --- | --- |
| 0b00 | The fault generation feature of the node does not generate Corrected errors. [ERR\<n\>PFGCTL](ext-errnpfgctl.md).CE is **RES0**. |
| 0b01 | The fault generation feature of the node allows generation of a non-specific Corrected error, that is, a Corrected error that is recorded by setting [ERR\<n\>STATUS](ext-errnstatus.md).CE to `0b10`. [ERR\<n\>PFGCTL](ext-errnpfgctl.md).CE is a read/write field. The values `0b10` and `0b11` in [ERR\<n\>PFGCTL](ext-errnpfgctl.md).CE are reserved. |
| 0b11 | The fault generation feature of the node allows generation of transient or persistent Corrected errors, that is, Corrected errors that are recorded by setting [ERR\<n\>STATUS](ext-errnstatus.md).CE to `0b01` or `0b11` respectively. [ERR\<n\>PFGCTL](ext-errnpfgctl.md).CE is a read/write field. The value `0b01` in [ERR\<n\>PFGCTL](ext-errnpfgctl.md).CE is reserved. |

All other values are reserved.

If [ERR\<n\>FR](ext-errnfr.md).FRX is 1 then [ERR\<n\>FR](ext-errnfr.md).CE indicates whether the node supports this type of error.

Access to this field is **RO**.

#### Otherwise

Reserved, RAZ.

#### DE, bit [5] when the node supports this type of error

Deferred Error generation. Describes whether the fault generation feature of the node can generate Deferred errors.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| DE | Meaning |
| --- | --- |
| 0b0 | The fault generation feature of the node does not generate Deferred errors. [ERR\<n\>PFGCTL](ext-errnpfgctl.md).DE is **RES0**. |
| 0b1 | The fault generation feature of the node allows generation of Deferred errors. [ERR\<n\>PFGCTL](ext-errnpfgctl.md).DE is a read/write field. |

If [ERR\<n\>FR](ext-errnfr.md).FRX is 1 then [ERR\<n\>FR](ext-errnfr.md).DE indicates whether the node supports this type of error.

Access to this field is **RO**.

#### Otherwise

Reserved, RAZ.

#### UEO, bit [4] when the node supports this type of error

Latent or Restartable Error generation. Describes whether the fault generation feature of the node can generate Latent or Restartable errors.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| UEO | Meaning |
| --- | --- |
| 0b0 | The fault generation feature of the node does not generate Latent or Restartable errors. [ERR\<n\>PFGCTL](ext-errnpfgctl.md).UEO is **RES0**. |
| 0b1 | The fault generation feature of the node allows generation of Latent or Restartable errors. [ERR\<n\>PFGCTL](ext-errnpfgctl.md).UEO is a read/write field. |

If [ERR\<n\>FR](ext-errnfr.md).FRX is 1 then [ERR\<n\>FR](ext-errnfr.md).UEO indicates whether the node supports this type of error.

Access to this field is **RO**.

#### Otherwise

Reserved, RAZ.

#### UER, bit [3] when the node supports this type of error

Signaled or Recoverable Error generation. Describes whether the fault generation feature of the node can generate Signaled or Recoverable errors.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| UER | Meaning |
| --- | --- |
| 0b0 | The fault generation feature of the node does not generate Signaled or Recoverable errors. [ERR\<n\>PFGCTL](ext-errnpfgctl.md).UER is **RES0**. |
| 0b1 | The fault generation feature of the node allows generation of Signaled or Recoverable errors. [ERR\<n\>PFGCTL](ext-errnpfgctl.md).UER is a read/write field. |

If [ERR\<n\>FR](ext-errnfr.md).FRX is 1 then [ERR\<n\>FR](ext-errnfr.md).UER indicates whether the node supports this type of error.

Access to this field is **RO**.

#### Otherwise

Reserved, RAZ.

#### UEU, bit [2] when the node supports this type of error

Unrecoverable Error generation. Describes whether the fault generation feature of the node can generate Unrecoverable errors.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| UEU | Meaning |
| --- | --- |
| 0b0 | The fault generation feature of the node does not generate Unrecoverable errors. [ERR\<n\>PFGCTL](ext-errnpfgctl.md).UEU is **RES0**. |
| 0b1 | The fault generation feature of the node allows generation of Unrecoverable errors. [ERR\<n\>PFGCTL](ext-errnpfgctl.md).UEU is a read/write field. |

If [ERR\<n\>FR](ext-errnfr.md).FRX is 1 then [ERR\<n\>FR](ext-errnfr.md).UEU indicates whether the node supports this type of error.

Access to this field is **RO**.

#### Otherwise

Reserved, RAZ.

#### UC, bit [1] when the node supports this type of error

Uncontainable Error generation. Describes whether the fault generation feature of the node can generate Uncontainable errors.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| UC | Meaning |
| --- | --- |
| 0b0 | The fault generation feature of the node does not generate Uncontainable errors. [ERR\<n\>PFGCTL](ext-errnpfgctl.md).UC is **RES0**. |
| 0b1 | The fault generation feature of the node allows generation of Uncontainable errors. [ERR\<n\>PFGCTL](ext-errnpfgctl.md).UC is a read/write field. |

If [ERR\<n\>FR](ext-errnfr.md).FRX is 1 then [ERR\<n\>FR](ext-errnfr.md).UC indicates whether the node supports this type of error.

Access to this field is **RO**.

#### Otherwise

Reserved, RAZ.

#### OF, bit [0] when the node supports this flag

Overflow flag. Describes how the fault generation feature of the node sets the [ERR\<n\>STATUS](ext-errnstatus.md).OF status flag.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| OF | Meaning |
| --- | --- |
| 0b0 | When an injected error is recorded, the node sets [ERR\<n\>STATUS](ext-errnstatus.md).OF according to the architecture-defined rules for setting the OF field. [ERR\<n\>PFGCTL](ext-errnpfgctl.md).OF is **RES0**. |
| 0b1 | When an injected error is recorded, [ERR\<n\>STATUS](ext-errnstatus.md).OF is set to [ERR\<n\>PFGCTL](ext-errnpfgctl.md).OF. This behavior replaces the architecture-defined rules for setting the OF bit. [ERR\<n\>PFGCTL](ext-errnpfgctl.md).OF is a read/write field. |

Access to this field is **RO**.

#### Otherwise

Reserved, RAZ.

## Accessing ERR<n>PFGF

This section shows the offset of ERR\<n\>PFGF in an error record group when FEAT_RASSA_4KB_GRP is implemented. If FEAT_RASSA_16KB_GRP or FEAT_RASSA_64KB_GRP is implemented, or ERR\<n\>PFGF is accessed in a fault injection group, see RAS memory-mapped error record groups for the offset of ERR\<n\>PFGF.

#### ERR<n>PFGF can be accessed through the memory-mapped interfaces

| Component | Offset | Instance |
| --- | --- | --- |
| RAS | `0x800` + (64 * n) | ERR\<n\>PFGF |

Accesses to this register are **RO**.
