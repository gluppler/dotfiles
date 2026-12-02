# TRCIDR6 — Trace ID Register 6

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trcidr6.html)

Returns the tracing capabilities of the trace unit.

### Configuration

External register TRCIDR6 bits [31:0] are architecturally mapped to AArch64 System register [TRCIDR6[31:0]](AArch64-trcidr6.md).

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCIDR6 are **RES0**.

### Attributes

TRCIDR6 is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:3]` | RES0 |
| `[2]` | EXLEVEL_RL_EL2 |
| `[1]` | EXLEVEL_RL_EL1 |
| `[0]` | EXLEVEL_RL_EL0 |

#### Bits [31:3]

Reserved, **RES0**.

#### EXLEVEL_RL_EL2, bit [2]

Indicates if Realm EL2 is implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| EXLEVEL_RL_EL2 | Meaning |
| --- | --- |
| 0b0 | Realm EL2 is not implemented. |
| 0b1 | Realm EL2 is implemented. |

Access to this field is **RO**.

#### EXLEVEL_RL_EL1, bit [1]

Indicates if Realm EL1 is implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| EXLEVEL_RL_EL1 | Meaning |
| --- | --- |
| 0b0 | Realm EL1 is not implemented. |
| 0b1 | Realm EL1 is implemented. |

Access to this field is **RO**.

#### EXLEVEL_RL_EL0, bit [0]

Indicates if Realm EL0 is implemented.

The value of this field is an **IMPLEMENTATION DEFINED** choice of:

| EXLEVEL_RL_EL0 | Meaning |
| --- | --- |
| 0b0 | Realm EL0 is not implemented. |
| 0b1 | Realm EL0 is implemented. |

Access to this field is **RO**.

## Accessing TRCIDR6

#### TRCIDR6 can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0x1F8` | TRCIDR6 |

Accessible as follows:

- When OSLockStatus() or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
