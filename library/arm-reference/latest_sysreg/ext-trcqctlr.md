# TRCQCTLR — Trace Q Element Control Register

[Archive index](../README.md) · [External registers](ext_alpha_index.md) · [Source](https://arm.jonpalmisc.com/latest_sysreg/ext-trcqctlr.html)

Controls when Q elements are enabled.

### Configuration

External register TRCQCTLR bits [31:0] are architecturally mapped to AArch64 System register [TRCQCTLR[31:0]](AArch64-trcqctlr.md).

This register is present only when FEAT_ETE is implemented, FEAT_TRC_EXT is implemented, and TRCIDR0.QFILT == '1'. Otherwise, direct accesses to TRCQCTLR are **RES0**.

### Attributes

TRCQCTLR is a 32-bit register.

## Field descriptions

| Bits | Field |
| --- | --- |
| `[31:9]` | RES0 |
| `[8]` | MODE |
| `[7]` | RANGE[7] |
| `[6]` | RANGE[6] |
| `[5]` | RANGE[5] |
| `[4]` | RANGE[4] |
| `[3]` | RANGE[3] |
| `[2]` | RANGE[2] |
| `[1]` | RANGE[1] |
| `[0]` | RANGE[0] |

#### Bits [31:9]

Reserved, **RES0**.

#### MODE, bit [8]

Selects whether the Address Range Comparators selected by TRCQCTLR.RANGE indicate address ranges where the trace unit is permitted to generate Q elements or address ranges where the trace unit is not permitted to generate Q elements:

| MODE | Meaning |
| --- | --- |
| 0b0 | Exclude mode.<br>The Address Range Comparators selected by TRCQCTLR.RANGE indicate address ranges where the trace unit must not generate Q elements. If no ranges are selected, Q elements are permitted across the entire memory map. |
| 0b1 | Include Mode.<br>The Address Range Comparators selected by TRCQCTLR.RANGE indicate address ranges where the trace unit can generate Q elements. If all the implemented bits in RANGE are set to 0 then Q elements are disabled. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

#### RANGE[<m>], bit [m], for m = 7 to 0

Specifies whether Address Range Comparator \<m\> controls Q elements.

| RANGE[\<m\>] | Meaning |
| --- | --- |
| 0b0 | The address range that Address Range Comparator \<m\> defines is not selected. |
| 0b1 | The address range that Address Range Comparator \<m\> defines is selected. |

The reset behavior of this field is:

- On a Trace unit reset, this field resets to an architecturally **UNKNOWN** value.

Accessing this field has the following behavior:

- When m >= UInt(TRCIDR4.NUMACPAIRS), access to this field is ****RES0****.
- Otherwise, access to this field is **RW**.

## Accessing TRCQCTLR

Must be programmed if [TRCCONFIGR](ext-trcconfigr.md).QE != `0b00`.

If the trace unit is not in the Idle state it is **CONSTRAINED UNPREDICTABLE** whether writes to this register are ignored.

#### TRCQCTLR can be accessed through the external debug interface

| Component | Offset | Instance |
| --- | --- | --- |
| ETE | `0x044` | TRCQCTLR |

Accessible as follows:

- When OSLockStatus(), or !AllowExternalTraceAccess(addrdesc), or !IsTraceCorePowered(), accesses to this register generate an error response.
- Otherwise, accesses to this register are **RW**.
