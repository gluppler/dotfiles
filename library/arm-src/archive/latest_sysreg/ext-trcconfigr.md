# TRCCONFIGR — Trace Configuration Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trcconfigr.html)

Controls the tracing options.

### Configuration

External register TRCCONFIGR bits [31:0] are architecturally mapped to AArch64 System register [TRCCONFIGR[31:0]](AArch64-trcconfigr.md).

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCCONFIGR are **RES0**.

### Attributes

TRCCONFIGR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:19]` | RES0 |
| `[18]` | ITO |
| `[17:16]` | RES0 |
| `[15]` | VMIDOPT |
| `[14:13]` | QE |
| `[12]` | RS |
| `[11]` | TS |
| `[10:8]` | RES0 |
| `[7]` | VMID |
| `[6]` | CID |
| `[5]` | RES0 |
| `[4]` | CCI |
| `[3]` | BB |
| `[2:1]` | RES0 |
| `[0]` | RES1 |

#### Bits [31:19]

Reserved, **RES0**.

#### ITO, bit [18] when TRCIDR0.ITE == '1'

Instrumentation Trace Override.

| ITO | Meaning |
| --- | --- |
| 0b0 | Instrumentation Trace Override disabled. |
| 0b1 | Instrumentation Trace Override enabled. |

This field is ignored when `SelfHostedTraceEnabled()` returns TRUE.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [17:16]

Reserved, **RES0**.

#### VMIDOPT, bit [15] when TRCIDR2.VMIDOPT == '01'

Virtual context identifier selection control.

| VMIDOPT | Meaning |
| --- | --- |
| 0b0 | [VTTBR_EL2](AArch64-vttbr_el2.md).VMID is used as the Virtual context identifier. |
| 0b1 | [CONTEXTIDR_EL2](AArch64-contextidr_el2.md).PROCID is used as the Virtual context identifier. |

#### when TRCIDR2.VMIDOPT == '00'

Reserved, **RES0**.

Virtual context identifier selection control.

[VTTBR_EL2](AArch64-vttbr_el2.md).VMID is used as the Virtual context identifier.

#### when TRCIDR2.VMIDOPT == '10'

Reserved, **RES1**.

Virtual context identifier selection control.

[CONTEXTIDR_EL2](AArch64-contextidr_el2.md).PROCID is used as the Virtual context identifier.

#### Otherwise

Reserved, **RES0**.

#### QE, bits [14:13] when TRCIDR0.QSUPP == '01'

Q element generation control.

| QE | Meaning |
| --- | --- |
| 0b00 | Q elements are disabled. |
| 0b01 | Q elements with instruction counts are enabled.<br>Q elements without instruction counts are disabled. |

All other values are reserved.

#### when TRCIDR0.QSUPP == '10'

Q element generation control.

| QE | Meaning |
| --- | --- |
| 0b00 | Q elements are disabled. |
| 0b11 | Q elements with instruction counts are enabled.<br>Q elements without instruction counts are enabled. |

All other values are reserved.

#### when TRCIDR0.QSUPP == '11'

Q element generation control.

| QE | Meaning |
| --- | --- |
| 0b00 | Q elements are disabled. |
| 0b01 | Q elements with instruction counts are enabled.<br>Q elements without instruction counts are disabled. |
| 0b11 | Q elements with instruction counts are enabled.<br>Q elements without instruction counts are enabled. |

All other values are reserved.

#### Otherwise

Reserved, **RES0**.

#### RS, bit [12] when TRCIDR0.RETSTACK == '1'

Return stack control.

| RS | Meaning |
| --- | --- |
| 0b0 | Return stack is disabled. |
| 0b1 | Return stack is enabled. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### TS, bit [11] when TRCIDR0.TSSIZE != '00000'

Global timestamp tracing control.

| TS | Meaning |
| --- | --- |
| 0b0 | Global timestamp tracing is disabled. |
| 0b1 | Global timestamp tracing is enabled. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [10:8]

Reserved, **RES0**.

#### VMID, bit [7] when TRCIDR2.VMIDSIZE != '00000'

Virtual context identifier tracing control.

| VMID | Meaning |
| --- | --- |
| 0b0 | Virtual context identifier tracing is disabled. |
| 0b1 | Virtual context identifier tracing is enabled. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### CID, bit [6] when TRCIDR2.CIDSIZE != '00000'

Context identifier tracing control.

| CID | Meaning |
| --- | --- |
| 0b0 | Context identifier tracing is disabled. |
| 0b1 | Context identifier tracing is enabled. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bit [5]

Reserved, **RES0**.

#### CCI, bit [4] when TRCIDR0.TRCCCI == '1'

Cycle counting instruction tracing control.

| CCI | Meaning |
| --- | --- |
| 0b0 | Cycle counting instruction tracing is disabled. |
| 0b1 | Cycle counting instruction tracing is enabled. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### BB, bit [3] when TRCIDR0.TRCBB == '1'

Branch broadcasting control.

| BB | Meaning |
| --- | --- |
| 0b0 | Branch broadcasting is disabled. |
| 0b1 | Branch broadcasting is enabled. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [2:1]

Reserved, **RES0**.

#### Bit [0]

Reserved, **RES1**.

## Accessing TRCCONFIGR

Must always be programmed.

TRCCONFIGR.QE must be set to `0b00` if TRCCONFIGR.BB is not 0.

If the trace unit is not in the Idle state it is **CONSTRAINED UNPREDICTABLE** whether writes to this register are ignored.

#### TRCCONFIGR can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0x010` | TRCCONFIGR |

Accessible as follows:

- When OSLockStatus(), or !IsTraceCorePowered(), or !AllowExternalTraceAccess(addrdesc), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RW**.
