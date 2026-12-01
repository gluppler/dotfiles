# TRCSTATR — Trace Status Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trcstatr.html)

Returns the trace unit status.

### Configuration

External register TRCSTATR bits [31:0] are architecturally mapped to AArch64 System register [TRCSTATR[31:0]](AArch64-trcstatr.md).

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCSTATR are **RES0**.

### Attributes

TRCSTATR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:2]` | RES0 |
| `[1]` | PMSTABLE |
| `[0]` | IDLE |

#### Bits [31:2]

Reserved, **RES0**.

#### PMSTABLE, bit [1]

Programmers' model stable.

| PMSTABLE | Meaning |
| --- | --- |
| 0b0 | The programmers' model is not stable. |
| 0b1 | The programmers' model is stable. |

Accessing this field has the following behavior:

- Access to this field is **UNKNOWN/WI** if all the following are true:
  - TRCPRGCTLR.EN == '1'.
  - !OSLockStatus().
- Otherwise, access to this field is **RO**.

#### IDLE, bit [0]

Idle status.

| IDLE | Meaning |
| --- | --- |
| 0b0 | The trace unit is not idle. |
| 0b1 | The trace unit is idle. |

## Accessing TRCSTATR

#### TRCSTATR can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0x00C` | TRCSTATR |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
