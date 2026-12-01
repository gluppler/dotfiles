# TRCSTALLCTLR — Trace Stall Control Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trcstallctlr.html)

Enables trace unit functionality that prevents trace unit buffer overflows.

### Configuration

External register TRCSTALLCTLR bits [31:0] are architecturally mapped to AArch64 System register [TRCSTALLCTLR[31:0]](AArch64-trcstallctlr.md).

This register is present only when FEAT_ETE is implemented, FEAT_TRC_EXT is implemented, and TRCIDR3.STALLCTL == '1'. Otherwise, direct accesses to TRCSTALLCTLR are **RES0**.

### Attributes

TRCSTALLCTLR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:14]` | RES0 |
| `[13]` | NOOVERFLOW |
| `[12:9]` | RES0 |
| `[8]` | ISTALL |
| `[7:4]` | RES0 |
| `[3:0]` | LEVEL |

#### Bits [31:14]

Reserved, **RES0**.

#### NOOVERFLOW, bit [13] when TRCIDR3.NOOVERFLOW == '1'

Trace overflow prevention.

| NOOVERFLOW | Meaning |
| --- | --- |
| 0b0 | Trace unit buffer overflow prevention is disabled. |
| 0b1 | Trace unit buffer overflow prevention is enabled. |

> Enabling this feature might cause a significant performance impact.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### Otherwise

Reserved, **RES0**.

#### Bits [12:9]

Reserved, **RES0**.

#### ISTALL, bit [8]

Instruction stall control. Controls if a trace unit can stall the PE when the trace buffer space is less than LEVEL.

| ISTALL | Meaning |
| --- | --- |
| 0b0 | The trace unit must not stall the PE. |
| 0b1 | The trace unit can stall the PE. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### Bits [7:4]

Reserved, **RES0**.

#### LEVEL, bits [3:0]

Threshold level field. The field can support 16 monotonic levels from `0b0000` to `0b1111`.

The value `0b0000` defines the Minimal invasion level. This setting has a greater risk of a trace unit buffer overflow.

The value `0b1111` defines the Maximum invasion level. This setting has a reduced risk of a trace unit buffer overflow.

> For some implementations, invasion might occur at the minimal invasion level.

One or more of the least significant bits of LEVEL are permitted to be **RES0**. Arm recommends that LEVEL[3:2] are fully implemented. Arm strongly recommends that LEVEL[3] is always implemented. If one or more bits are **RES0** and are written with a nonzero value, the effective value of LEVEL is rounded down to the nearest power of 2 value which has the **RES0** bits as zero. For example, if LEVEL[1:0] are **RES0** and a value of `0b1110` is written to LEVEL, the effective value of LEVEL is `0b1100`.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

## Accessing TRCSTALLCTLR

Must be programmed if implemented.

If the trace unit is not in the Idle state it is **CONSTRAINED UNPREDICTABLE** whether writes to this register are ignored.

#### TRCSTALLCTLR can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0x02C` | TRCSTALLCTLR |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RW**.
