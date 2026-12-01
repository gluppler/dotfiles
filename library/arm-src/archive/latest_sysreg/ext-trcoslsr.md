# TRCOSLSR — Trace OS Lock Status Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trcoslsr.html)

Returns the status of the Trace OS Lock.

### Configuration

External register TRCOSLSR bits [31:0] are architecturally mapped to AArch64 System register [TRCOSLSR[31:0]](AArch64-trcoslsr.md).

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCOSLSR are **RES0**.

### Attributes

TRCOSLSR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:5]` | RES0 |
| `[4:3]` | OSLM[2:1] |
| `[2]` | RES0 |
| `[1]` | OSLK |
| `[0]` | OSLM[0] |

#### Bits [31:5]

Reserved, **RES0**.

#### OSLM, bits [4:3, 0]

OS Lock model.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| OSLM | Meaning |
| --- | --- |
| 0b000 | Trace OS Lock is not implemented. |
| 0b010 | Trace OS Lock is implemented. |
| 0b100 | Trace OS Lock is not implemented, and the trace unit is controlled by the PE OS Lock. |

All other values are reserved.

When FEAT_ETE is implemented, the values `0b000` and `0b010` are not permitted.

The OSLM field is split as follows:

- OSLM[2:1] is TRCOSLSR[4:3].
- OSLM[0] is TRCOSLSR[0].

Access to this field is **RO**.

#### Bit [2]

Reserved, **RES0**.

#### OSLK, bit [1]

OS Lock status.

| OSLK | Meaning |
| --- | --- |
| 0b0 | The OS Lock is unlocked. |
| 0b1 | The OS Lock is locked. |

When FEAT_ETE is implemented, this field indicates the state of the PE OS Lock.

When FEAT_ETMv4 is implemented, this field indicates the state of the Trace OS Lock.

## Accessing TRCOSLSR

External debugger accesses to this register are unaffected by the OS Lock.

#### TRCOSLSR can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0x304` | TRCOSLSR |

Accessible as follows:

- When !AllowExternalTraceAccess(addrdesc) or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
