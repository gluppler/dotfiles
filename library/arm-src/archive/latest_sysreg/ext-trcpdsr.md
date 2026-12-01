# TRCPDSR — Trace PowerDown Status Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trcpdsr.html)

Indicates the power status of the trace unit.

### Configuration

This register is present only when FEAT_ETE is implemented and FEAT_TRC_EXT is implemented. Otherwise, direct accesses to TRCPDSR are **RES0**.

### Attributes

TRCPDSR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:6]` | RES0 |
| `[5]` | OSLK |
| `[4:2]` | RES0 |
| `[1]` | STICKYPD |
| `[0]` | POWER |

#### Bits [31:6]

Reserved, **RES0**.

#### OSLK, bit [5]

OS Lock Status.

| OSLK | Meaning |
| --- | --- |
| 0b0 | The OS Lock is unlocked. |
| 0b1 | The OS Lock is locked. |

> This field indicates the state of the PE OS Lock.

#### Bits [4:2]

Reserved, **RES0**.

#### STICKYPD, bit [1]

Sticky powerdown status. Indicates whether the trace register state is valid.

| STICKYPD | Meaning |
| --- | --- |
| 0b0 | The state of [TRCOSLSR](ext-trcoslsr.md) and the trace registers are valid. |
| 0b1 | The state of [TRCOSLSR](ext-trcoslsr.md) and the trace registers might not be valid. |

This field is set to 1 if the power to the trace unit core power domain is removed and the trace unit register state is not valid.

The STICKYPD field is read-sensitive. On a read of the TRCPDSR, this field is cleared to 0 after the register has been read.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

Access to this field is **RC/WI**.

#### POWER, bit [0]

Power Status.

| POWER | Meaning |
| --- | --- |
| 0b0 | The trace unit core power domain is not powered. All trace unit registers are not accessible and they all return an error response. |
| 0b1 | The trace unit core power domain is powered. Trace unit registers are accessible. |

Access to this field is **RAO/WI**.

## Accessing TRCPDSR

External debugger accesses to this register are unaffected by the OS Lock.

#### TRCPDSR can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0x314` | TRCPDSR |

Accessible as follows:

- When !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RO**.
