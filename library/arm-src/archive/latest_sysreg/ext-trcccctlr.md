# TRCCCCTLR — Trace Cycle Count Control Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trcccctlr.html)

Set the threshold value for cycle counting.

### Configuration

External register TRCCCCTLR bits [31:0] are architecturally mapped to AArch64 System register [TRCCCCTLR[31:0]](AArch64-trcccctlr.md).

This register is present only when FEAT_ETE is implemented, FEAT_TRC_EXT is implemented, and TRCIDR0.TRCCCI == '1'. Otherwise, direct accesses to TRCCCCTLR are **RES0**.

### Attributes

TRCCCCTLR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:12]` | RES0 |
| `[11:0]` | THRESHOLD |

#### Bits [31:12]

Reserved, **RES0**.

#### THRESHOLD, bits [11:0]

Sets the threshold value for instruction trace cycle counting.

The minimum threshold value that can be programmed into THRESHOLD is given in [TRCIDR3](ext-trcidr3.md).CCITMIN. If the THRESHOLD value is smaller than the value in [TRCIDR3](ext-trcidr3.md).CCITMIN then the behavior is **CONSTRAINED UNPREDICTABLE**. That is, cycle counts might or might not be included in the trace and the cycle count threshold is not known.

Writing a value of zero when [TRCCONFIGR](ext-trcconfigr.md).CCI enables instruction trace cycle counting results in **CONSTRAINED UNPREDICTABLE** behavior. That is, cycle counts might or might not be included in the trace and the cycle count threshold is not known.

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

## Accessing TRCCCCTLR

Must be programmed if [TRCCONFIGR](ext-trcconfigr.md).CCI == 1.

If the trace unit is not in the Idle state it is **CONSTRAINED UNPREDICTABLE** whether writes to this register are ignored.

#### TRCCCCTLR can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0x038` | TRCCCCTLR |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RW**.
