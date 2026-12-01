# TRCIDR3 — Trace ID Register 3

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trcidr3.html)

Returns the base architecture of the trace unit.

### Configuration

External register TRCIDR3 bits [31:0] are architecturally mapped to AArch64 System register [TRCIDR3[31:0]](AArch64-trcidr3.md).

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCIDR3 are **RES0**.

### Attributes

TRCIDR3 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31]` | NOOVERFLOW |
| `[30:28]` | NUMPROC[2:0] |
| `[27]` | SYSSTALL |
| `[26]` | STALLCTL |
| `[25]` | SYNCPR |
| `[24]` | TRCERR |
| `[23]` | RES0 |
| `[22]` | EXLEVEL_NS_EL2 |
| `[21]` | EXLEVEL_NS_EL1 |
| `[20]` | EXLEVEL_NS_EL0 |
| `[19]` | EXLEVEL_S_EL3 |
| `[18]` | EXLEVEL_S_EL2 |
| `[17]` | EXLEVEL_S_EL1 |
| `[16]` | EXLEVEL_S_EL0 |
| `[15:14]` | RES0 |
| `[13:12]` | NUMPROC[4:3] |
| `[11:0]` | CCITMIN |

#### NOOVERFLOW, bit [31]

Indicates if overflow prevention is implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| NOOVERFLOW | Meaning |
| --- | --- |
| 0b0 | Overflow prevention is not implemented. |
| 0b1 | Overflow prevention is implemented. |

If TRCIDR3.STALLCTL == 0 then this field is 0.

Access to this field is **RO**.

#### NUMPROC, bits [13:12, 30:28]

Indicates the number of PEs available for tracing.

| NUMPROC | Meaning |
| --- | --- |
| 0b00000 | The trace unit can trace one PE. |

When FEAT_ETE is implemented, the only permitted value is `0b00000`.

The NUMPROC field is split as follows:

- NUMPROC[2:0] is TRCIDR3[30:28].
- NUMPROC[4:3] is TRCIDR3[13:12].

Access to this field is **RO**.

#### SYSSTALL, bit [27]

Indicates if stalling of the PE is permitted.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SYSSTALL | Meaning |
| --- | --- |
| 0b0 | Stalling of the PE is not permitted. |
| 0b1 | Stalling of the PE is permitted. |

The value of this field might be dynamic and change based on system conditions.

If TRCIDR3.STALLCTL == 0 then this field is 0.

Access to this field is **RO**.

#### STALLCTL, bit [26]

Indicates if trace unit implements stalling of the PE.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| STALLCTL | Meaning |
| --- | --- |
| 0b0 | Stalling of the PE is not implemented. |
| 0b1 | Stalling of the PE is implemented. |

Access to this field is **RO**.

#### SYNCPR, bit [25]

Indicates if an implementation has a fixed synchronization period.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| SYNCPR | Meaning |
| --- | --- |
| 0b0 | [TRCSYNCPR](ext-trcsyncpr.md) is read/write so software can change the synchronization period. |
| 0b1 | [TRCSYNCPR](ext-trcsyncpr.md) is read-only so the synchronization period is fixed. |

When FEAT_ETE is implemented, the only permitted value is 0.

Access to this field is **RO**.

#### TRCERR, bit [24]

Indicates forced tracing of System Error exceptions is implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| TRCERR | Meaning |
| --- | --- |
| 0b0 | Forced tracing of System Error exceptions is not implemented. |
| 0b1 | Forced tracing of System Error exceptions is implemented. |

When FEAT_ETE is implemented, the only permitted value is 1.

Access to this field is **RO**.

#### Bit [23]

Reserved, **RES0**.

#### EXLEVEL_NS_EL2, bit [22]

Indicates if Non-secure EL2 is implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| EXLEVEL_NS_EL2 | Meaning |
| --- | --- |
| 0b0 | Non-secure EL2 is not implemented. |
| 0b1 | Non-secure EL2 is implemented. |

Access to this field is **RO**.

#### EXLEVEL_NS_EL1, bit [21]

Indicates if Non-secure EL1 is implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| EXLEVEL_NS_EL1 | Meaning |
| --- | --- |
| 0b0 | Non-secure EL1 is not implemented. |
| 0b1 | Non-secure EL1 is implemented. |

Access to this field is **RO**.

#### EXLEVEL_NS_EL0, bit [20]

Indicates if Non-secure EL0 is implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| EXLEVEL_NS_EL0 | Meaning |
| --- | --- |
| 0b0 | Non-secure EL0 is not implemented. |
| 0b1 | Non-secure EL0 is implemented. |

Access to this field is **RO**.

#### EXLEVEL_S_EL3, bit [19]

Indicates if EL3 is implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| EXLEVEL_S_EL3 | Meaning |
| --- | --- |
| 0b0 | EL3 is not implemented. |
| 0b1 | EL3 is implemented. |

Access to this field is **RO**.

#### EXLEVEL_S_EL2, bit [18]

Indicates if Secure EL2 is implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| EXLEVEL_S_EL2 | Meaning |
| --- | --- |
| 0b0 | Secure EL2 is not implemented. |
| 0b1 | Secure EL2 is implemented. |

Access to this field is **RO**.

#### EXLEVEL_S_EL1, bit [17]

Indicates if Secure EL1 is implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| EXLEVEL_S_EL1 | Meaning |
| --- | --- |
| 0b0 | Secure EL1 is not implemented. |
| 0b1 | Secure EL1 is implemented. |

Access to this field is **RO**.

#### EXLEVEL_S_EL0, bit [16]

Indicates if Secure EL0 is implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| EXLEVEL_S_EL0 | Meaning |
| --- | --- |
| 0b0 | Secure EL0 is not implemented. |
| 0b1 | Secure EL0 is implemented. |

Access to this field is **RO**.

#### Bits [15:14]

Reserved, **RES0**.

#### CCITMIN, bits [11:0] when TRCIDR0.TRCCCI == '0'

Indicates the minimum value that can be programmed in [TRCCCCTLR](ext-trcccctlr.md).THRESHOLD.

Reads as `0x000`.

Access to this field is **RO**.

#### when TRCIDR0.TRCCCI == '1'

Indicates the minimum value that can be programmed in [TRCCCCTLR](ext-trcccctlr.md).THRESHOLD.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| CCITMIN | Meaning |
| --- | --- |
| 0x001..0xFFF | The minimum value that can be programmed in [TRCCCCTLR](ext-trcccctlr.md).THRESHOLD. |

The minimum value of this field is `0x001`.

Access to this field is **RO**.

#### Otherwise

Reserved, **RES0**.

## Accessing TRCIDR3

#### TRCIDR3 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0x1EC` | TRCIDR3 |

Accessible as follows:

- When OSLockStatus() or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
